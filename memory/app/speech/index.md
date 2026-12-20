# app/speech

语音合成：安卓 TextToSpeech 迁到 CoreSpeechKit textToSpeech 时引擎的语言与音色（person）配对、音色查询与下载、每次朗读的 requestId 与回调归属；合成音频流写文件时 onComplete 按 type 区分合成完成与播放完成、onData 按 sequence 排序，输入语言标签按主语言映射成引擎推荐标签与候选顺序

[上一级](../index.md)

## 本级经验

- [CoreSpeechKit 合成音频流写文件时，onComplete 只按 type 0（合成完成）结算，onData 按 sequence 排序再写](lesson-191d3c70fb1b0e867b3d.lesson.md)
  - 时机：功能实现阶段，把安卓 synthesizeToFile 一类分段合成与逐块音频回调迁到 CoreSpeechKit 的 setListener（onData、onComplete），决定何时结算一段合成、按什么顺序把 PCM 写进文件时；升级到新监听接口、改写回调签名时
  - 情境：源端按 utterance ID 等待 onDone（只表示合成完成）后封存这段 WAV，音频字节按到达追加；目标 SpeakListener.onComplete 同时报告合成完成与播放完成（CompleteResponse.type 为 0 是合成完成、1 是播放完成），onData 的第三个参数 SynthesisResponse 带块序号 sequence；应用自己把 PCM 写进 WAV 再播放。
- [安卓 TTS 按正文语言朗读迁到 CoreSpeechKit 时按语言选 person 音色、未安装先下载，不沿用 zh-CN 示例的 person 0](lesson-2df4a2f0f69ade9d35d8.lesson.md)
  - 时机：功能实现阶段，把安卓 TextToSpeech 的按语言朗读迁到 CoreSpeechKit textToSpeech、确定 createEngine 的 language 与 person 参数时
  - 情境：安卓源端按正文检测语言后调用 setLanguage(Locale)，由系统挑该语言的语音；目标改用 textToSpeech.createEngine，CreateEngineParams 的 language、person、online 都必填，手头参考示例只给了 zh-CN 搭配 person 0 一组取值；要朗读的正文可能不是中文。
  - 例外：应用只朗读一种语言，且所用 language 与 person 组合已在目标设备上创建引擎并发声时，固定这一组即可
- [安卓分段朗读迁到 CoreSpeechKit 时 requestId 每次 speak 现生成、不重复，不照搬按段序号复用的 utteranceId](lesson-30ccf036ef6a30c052b5.lesson.md)
  - 时机：功能实现阶段，把安卓 TextToSpeech 的分段朗读接到 CoreSpeechKit textToSpeech 引擎、为每次 engine.speak 生成 requestId 并处理朗读回调时
  - 情境：安卓源端按换行切段，以段序号（如 (index + 1).toString()）作 utteranceId 逐段 QUEUE_ADD 朗读，每次朗读都从同一组编号开始，进度随 UtteranceProgressListener 推进，可停止后再读；目标复用同一个 CoreSpeechKit 引擎实例（单例或按语言缓存），SpeakParams.requestId 为必填字符串，SpeakListener 各回调都带 requestId。
- [输入语言标签交给 CoreSpeechKit 建引擎前按主语言映射成推荐标签（zh-CN、en-US），同语言候选排在回退之前](lesson-8ec08046b56c48ba7c1a.lesson.md)
  - 时机：功能实现阶段，把语言检测结果、用户强选的语言或系统语言转换成 textToSpeech.createEngine 的 language 候选，并决定候选的尝试顺序时
  - 情境：输入标签可能是裸主标签（en、zh）、带地区或书写系统（en-GB、zh-Hans）、大小写或下划线变体（EN_gb、ZH_cn）；引擎对同一主语言只有一个推荐的 language（中文 zh-CN、英文 en-US）；目标实现按“原标签 → 平台支持列表的固定顺序”逐个 createEngine、取第一个创建成功的引擎；源端安卓朗读先试首选语言，强选时还回退到同一主语言。
  - 例外：目标引擎对同一主语言提供多个地区或书写系统的 language（如简体、繁体分开）时，按地区或书写系统逐类映射，不把主标签匹配当作通用规则
