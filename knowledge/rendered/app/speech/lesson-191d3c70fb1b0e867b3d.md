# CoreSpeechKit 合成音频流写文件时，onComplete 只按 type 0（合成完成）结算，onData 按 sequence 排序再写

## 何时使用

功能实现阶段，把安卓 synthesizeToFile 一类分段合成与逐块音频回调迁到 CoreSpeechKit 的 setListener（onData、onComplete），决定何时结算一段合成、按什么顺序把 PCM 写进文件时；升级到新监听接口、改写回调签名时

## 适用情境

源端按 utterance ID 等待 onDone（只表示合成完成）后封存这段 WAV，音频字节按到达追加；目标 SpeakListener.onComplete 同时报告合成完成与播放完成（CompleteResponse.type 为 0 是合成完成、1 是播放完成），onData 的第三个参数 SynthesisResponse 带块序号 sequence；应用自己把 PCM 写进 WAV 再播放。

## 原因

只按 requestId 结算时，同一请求的播放完成通知也能兑现尚待结算的合成 Promise，提前封存文件、停止收块；onData 的块可能不按 sequence 顺序到达（SDK 26.0.0 的声明写明调用方要按 sequence 排序，API 23 的声明没有这句），按到达顺序追加会把乱序的块原样写进 WAV，播放时片段错乱。只适配签名、把 response 记作未用参数，编译不报错。

## 做法

1. onComplete 同时校验 requestId 与 response.type === 0 才结算这段合成，结算前先把缓冲里剩下的块按 sequence 升序写出；type 为 1 的播放完成不用来结算合成。
2. onData 按 response.sequence 恢复顺序：每次合成记下期望序号，起点取 SDK 对 sequence 的定义（API 23 的声明为从 1 开始、每次加 1）；到达的块等于期望序号就写出，并接着写出缓冲里随后连续的块，提前到达的块先暂存。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.speech.tts）；API 级别取自安卓官方参考文档（与 Android SDK android-37.0 的 api-versions.xml 一致）；不涉及平台资源和依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Android 的 UtteranceProgressListener.onDone(utteranceId) 在 utterance 处理成功完成时调用：speak 请求此时音频已经播完，synthesizeToFile 请求此时输出已经全部写到文件；它保证在 onStart 之后调用，同一个 utterance 不会既回 onDone 又回 onError；utterance 被 stop() 中途停下或被 QUEUE_FLUSH 清出队列时回的是 onStop(utteranceId, interrupted)（API 级别 23 起），synthesizeToFile 的请求被停下后不再回 onDone
- 〔适用情境〕Android 源码（android-36.1）里，synthesizeToFile 的文件由 FileSynthesisCallback 写：引擎调 start() 时先分发 onBeginSynthesis、onStart，再写 44 字节的占位文件头；每次 audioAvailable 先把这一块的副本分发给 onAudioAvailable、再按引擎交付的次序追加进文件；done() 时回到文件开头写入带数据长度的 WAV 头，然后分发 onDone（文件流由语音服务在这次合成返回之后关闭）；请求先前已出错时 done() 分发 onError、不写 WAV 头；请求被 stop() 停下时当即分发 onStop，之后的 audioAvailable 不再写入，done() 不写 WAV 头、也不分发 onDone
- 〔适用情境〕Android 的 UtteranceProgressListener.onAudioAvailable(utteranceId, byte[] audio)（API 级别 24 起）给的是将要播出（speak）或写进文件（synthesizeToFile）的音频副本，分一块或多块交付，没有块序号参数；回了 onDone 或 onError 时全部块都已收到；块的格式（采样率、编码、声道数）由 onBeginSynthesis(utteranceId, sampleRateInHz, audioFormat, channelCount)（API 级别 24 起）给出
- 〔适用情境 / 做法第 1 步〕TextToSpeechEngine.setListener(listener: SpeakListener): void 要在 speak 之前调用，否则收不到这次朗读的回调；speak(text: string, speakParams: SpeakParams): void 在文本为空或长度超范围时报 BusinessError 1002300001，参数错报 401；SpeakParams.requestId: string 必须唯一，另有 extraParams?: Record<string, Object>（均 API 11 起，从 '@kit.CoreSpeechKit' 导入 textToSpeech）
- 〔适用情境 / 做法第 1 步〕SpeakListener.onComplete(requestId: string, response: CompleteResponse): void（API 11 起）的注释是 completing speech or completing synthesis：合成完成和播报完成都走这一个回调；CompleteResponse.type: number 为 0 表示合成完成、1 表示播报完成，另有 message: string
- 〔原因 / 做法第 2 步〕SpeakListener.onData?: OnDataCallback，type OnDataCallback = (requestId: string, audio: ArrayBuffer, response: SynthesisResponse) => void（OnDataCallback 类型 API 19 起；onData 的首段声明 API 11 起，同为这三个参数）；注释写要接收合成的音频流就要设 onData；API 23 声明里 onData、OnDataCallback、SynthesisResponse 的注释都没有讲块的到达顺序
- 〔做法第 2 步〕API 23 的声明里 SynthesisResponse.sequence: number 是这块音频数据的序号，注释为 The value starts from 1 and increases by 1 each time（从 1 开始、每次加 1）；同一接口另有 audioType: string（均 API 11 起）
- 〔适用情境〕SpeakListener.onStart(requestId: string, response: StartResponse): void（API 11 起）带回 StartResponse（注释为 Return the relevant playback parameters）：audioType: string、sampleRate: number、sampleBit: number、audioChannel: number、compressRate: number
- 〔做法第 1 步〕同一 SpeakListener 里另有 onStop(requestId: string, response: StopResponse): void 和 onError(requestId: string, errorCode: number, errorMessage: string): void（API 11 起）；TextToSpeechEngine.stop() 的停止回调要先 setListener 才收得到，StopResponse.type 为 0 表示合成和播报同时停止、1 表示只停了播报
