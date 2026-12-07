# 安卓分段朗读迁到 CoreSpeechKit 时 requestId 每次 speak 现生成、不重复，不照搬按段序号复用的 utteranceId

ID：`lesson-30ccf036ef6a30c052b5` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-564ca6e07cddd12a5a55](../../../store/cases/case-564ca6e07cddd12a5a55/17cd31397c8e515aa69fd62b574fdecb616d48c8a7e739701d9dc09b46aaa216.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`17cd31397c8e515aa69fd62b574fdecb616d48c8a7e739701d9dc09b46aaa216`
