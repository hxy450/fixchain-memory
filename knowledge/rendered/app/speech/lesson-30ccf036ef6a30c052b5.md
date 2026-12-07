# 安卓分段朗读迁到 CoreSpeechKit 时 requestId 每次 speak 现生成、不重复，不照搬按段序号复用的 utteranceId

## 何时使用

功能实现阶段，把安卓 TextToSpeech 的分段朗读接到 CoreSpeechKit textToSpeech 引擎、为每次 engine.speak 生成 requestId 并处理朗读回调时

## 适用情境

安卓源端按换行切段，以段序号（如 (index + 1).toString()）作 utteranceId 逐段 QUEUE_ADD 朗读，每次朗读都从同一组编号开始，进度随 UtteranceProgressListener 推进，可停止后再读；目标复用同一个 CoreSpeechKit 引擎实例（单例或按语言缓存），SpeakParams.requestId 为必填字符串，SpeakListener 各回调都带 requestId。

## 原因

CoreSpeechKit 的 SpeakParams.requestId 声明为必须唯一（VoiceQuery、VoiceDownload 的 requestId 同样）；照搬段序号后，同一引擎实例上第二次朗读的编号与上一次重复，设备上 speak 以 401（requestId is empty or repeated）拒绝，朗读停在初始图标、不出声。回调不按 requestId 区分请求时，停止或重读之后，先前请求的回调会改写新一轮的进度和状态。

## 做法

1. 段序号单独存在朗读服务状态里；requestId 在每次 speak 时现生成（如时间戳加自增计数），保证在引擎实例存活期间、跨多次朗读都不重复；listVoices、downloadVoice 的 requestId 用同一个生成器。
2. 生成的编号只用字母和数字，不带连字符、下划线等分隔符（SDK 声明只写 requestId 必须唯一，没有写字符集；只由字母和数字组成的编号不含任何分隔符，用它不必判断分隔符合不合法）。
3. 记下当前活动请求的 requestId，onStart、onComplete、onStop、onError 只处理与它相同的回调；按源端在开始新一轮朗读前先 stop()，再用新编号逐段 speak。

## 可选检查

- 同一会话里做“朗读→停止→再朗读”和“读完一篇再读另一篇”，hilog 不出现 401 requestId is empty or repeated，进度重新推进。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（android.speech.tts.TextToSpeech、TextToSpeechService）；不涉及依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1、2 步〕SpeakParams 的字段：requestId: string（必填，注释 Note that the request ID must be unique）和可选的 extraParams?: Record<string, Object>，API 11 起；声明没有写 requestId 的字符集、长度限制，也没有写唯一性按什么范围算
- 〔原因 / 做法第 1 步〕VoiceQuery.requestId（API 11 起，listVoices 用）和 VoiceDownload.requestId（API 19 起，downloadVoice 用）的注释同样写 the request ID must be unique
- 〔原因〕卡里上机实测：同一个引擎实例上一轮朗读 stop() 之后，再次 speak 并沿用上一轮用过的 requestId，请求被拒，日志为 401 speak param is error,requestId is empty or repeated，引擎不出声
- 〔做法第 1、3 步〕TextToSpeechEngine.speak(text: string, speakParams: SpeakParams): void（API 11 起，textToSpeech 从 '@kit.CoreSpeechKit' 导入）：声明的错误码是 401（缺必填参数、参数类型错或参数校验失败）和 1002300001（文本长度超范围或为空）；注释写明要先调 setListener(listener: SpeakListener)，否则收不到这次朗读的回调
- 〔做法第 3 步〕SpeakListener 的回调都以 requestId 为第一个参数：onStart(requestId: string, response: StartResponse)、onComplete(requestId: string, response: CompleteResponse)、onStop(requestId: string, response: StopResponse)、onError(requestId: string, errorCode: number, errorMessage: string)（API 11 起），另有可选的 onData（API 19 起类型为 OnDataCallback，回调同样带 requestId）
- 〔做法第 3 步〕onComplete 既用于合成完成也用于播报完成，用 CompleteResponse.type 区分：0 为合成完成、1 为播报完成；onStop 的 StopResponse.type 为 0 时合成和播报同时停止、为 1 时只停播报
- 〔做法第 3 步〕TextToSpeechEngine.stop(): void 停止播报，注释要求先调 setListener 才能收到停止的回调；isBusy(): boolean 返回引擎是否正忙；shutdown(): void 释放引擎资源（均 API 11 起）
- 〔适用情境 / 原因〕安卓 TextToSpeech.speak(text, queueMode, params, utteranceId) 的 javadoc 把 utteranceId 写作 An unique identifier for this request，但框架的 TextToSpeechService 收到请求时只检查文本不为 null（空串照收）、长度不超过 getMaxSpeechInputLength()（4000 字符），不检查 utteranceId 是否与先前请求重复；进度回调按 utteranceId 原样分发，utteranceId 为 null 时不分发；具体 TTS 引擎自己是否另查不在框架里
