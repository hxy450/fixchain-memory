# app/speech

语音合成：安卓 TextToSpeech 迁到 CoreSpeechKit textToSpeech 时引擎的语言与音色（person）配对、音色查询与下载、每次朗读的 requestId 与回调归属

[上一级](../index.md)

## 本级经验

- [安卓 TTS 按正文语言朗读迁到 CoreSpeechKit 时按语言选 person 音色、未安装先下载，不沿用 zh-CN 示例的 person 0](lesson-2df4a2f0f69ade9d35d8.lesson.md)
  - 时机：功能实现阶段，把安卓 TextToSpeech 的按语言朗读迁到 CoreSpeechKit textToSpeech、确定 createEngine 的 language 与 person 参数时
  - 情境：安卓源端按正文检测语言后调用 setLanguage(Locale)，由系统挑该语言的语音；目标改用 textToSpeech.createEngine，CreateEngineParams 的 language、person、online 都必填，手头参考示例只给了 zh-CN 搭配 person 0 一组取值；要朗读的正文可能不是中文。
  - 例外：应用只朗读一种语言，且所用 language 与 person 组合已在目标设备上创建引擎并发声时，固定这一组即可
- [安卓分段朗读迁到 CoreSpeechKit 时 requestId 每次 speak 现生成、不重复，不照搬按段序号复用的 utteranceId](lesson-30ccf036ef6a30c052b5.lesson.md)
  - 时机：功能实现阶段，把安卓 TextToSpeech 的分段朗读接到 CoreSpeechKit textToSpeech 引擎、为每次 engine.speak 生成 requestId 并处理朗读回调时
  - 情境：安卓源端按换行切段，以段序号（如 (index + 1).toString()）作 utteranceId 逐段 QUEUE_ADD 朗读，每次朗读都从同一组编号开始，进度随 UtteranceProgressListener 推进，可停止后再读；目标复用同一个 CoreSpeechKit 引擎实例（单例或按语言缓存），SpeakParams.requestId 为必填字符串，SpeakListener 各回调都带 requestId。
