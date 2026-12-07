# 安卓 TTS 按正文语言朗读迁到 CoreSpeechKit 时按语言选 person 音色、未安装先下载，不沿用 zh-CN 示例的 person 0

ID：`lesson-2df4a2f0f69ade9d35d8` · 版本：2

[本主题](index.md)

## 何时使用

功能实现阶段，把安卓 TextToSpeech 的按语言朗读迁到 CoreSpeechKit textToSpeech、确定 createEngine 的 language 与 person 参数时

## 适用情境

安卓源端按正文检测语言后调用 setLanguage(Locale)，由系统挑该语言的语音；目标改用 textToSpeech.createEngine，CreateEngineParams 的 language、person、online 都必填，手头参考示例只给了 zh-CN 搭配 person 0 一组取值；要朗读的正文可能不是中文。

## 例外与边界

- 应用只朗读一种语言，且所用 language 与 person 组合已在目标设备上创建引擎并发声时，固定这一组即可

## 原因

安卓只设语言，音色由系统按语言挑选；CoreSpeechKit 的 person 是与 language 并列的独立必填参数，createEngine 对不支持的 person 抛 1002300003（The person is not supported），对不支持的语言抛 1002300002。把示例里 zh-CN 的 person 0 原样用于 en-US，引擎创建失败，英文正文无法朗读，只剩初始化失败提示。设备上的音色还有安装状态，未安装的音色由 downloadVoice 下载。

## 做法

1. 把 language 与 person（连同 style）当作一组决定：用 listVoices 查当前设备支持的音色（API 19 起可直接调 textToSpeech.listVoices，不需先建引擎；更早版本只有已创建引擎上的 engine.listVoices），按检测出的语言取对应的 person 传给 createEngine（CreateEngineParams 只声明了 language、person、online 和可选的 extraParams，没有 style 字段，不能直接写 style；style 是 downloadVoice 参数里的字段），不把示例中 zh-CN 的 person 0 用于其他语言。
2. API 19 起 VoiceInfo 带 status：所需音色的 status 不能确认为已安装时（status 只声明为可选字符串、没有列出取值，不按猜测的常量名判断未安装）先调 textToSpeech.downloadVoice({ requestId, language, person, style }, callback) 触发系统的语音包下载确认，在回调给出的 DownloadResponse 上收到 'complete' 事件后再 createEngine；下载失败抛 1002300008，已下载过抛 1002300010（按已安装继续）。
3. 下载被取消、下载失败或引擎创建失败后，提示并让朗读入口回到可再次点击的状态，不把按语言创建引擎的失败当成一次性的初始化失败锁死。
4. 失败日志打出 BusinessError 的 code 与 message，不只按 error instanceof Error 取消息，否则引擎创建失败被记成未知错误，看不出是音色不支持。

## 可选检查

- 中文、英文正文各点一次朗读，确认两种语言都走到发声或系统下载确认。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-b0d359031654c903974e](../../../store/cases/case-b0d359031654c903974e/8af7af6183a8f31c405dd170a1aeea723be7975c3028ed4b47806e8f85ccf6d4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8af7af6183a8f31c405dd170a1aeea723be7975c3028ed4b47806e8f85ccf6d4`
