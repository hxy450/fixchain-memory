# 输入语言标签交给 CoreSpeechKit 建引擎前按主语言映射成推荐标签（zh-CN、en-US），同语言候选排在回退之前

## 何时使用

功能实现阶段，把语言检测结果、用户强选的语言或系统语言转换成 textToSpeech.createEngine 的 language 候选，并决定候选的尝试顺序时

## 适用情境

输入标签可能是裸主标签（en、zh）、带地区或书写系统（en-GB、zh-Hans）、大小写或下划线变体（EN_gb、ZH_cn）；引擎对同一主语言只有一个推荐的 language（中文 zh-CN、英文 en-US）；目标实现按“原标签 → 平台支持列表的固定顺序”逐个 createEngine、取第一个创建成功的引擎；源端安卓朗读先试首选语言，强选时还回退到同一主语言。

## 例外与边界

- 目标引擎对同一主语言提供多个地区或书写系统的 language（如简体、繁体分开）时，按地区或书写系统逐类映射，不把主标签匹配当作通用规则

## 原因

原标签被引擎拒绝（createEngine 报 1002300002 语言不支持）后按固定列表回退时，排在前面的其他语言先创建成功，英文正文就交给中文引擎朗读，请求无法按原文语言完成；只有用到引擎不接受的变体时才暴露。

## 做法

1. 取输入标签第一个 '-' 或 '_' 之前的主标签并转小写，与引擎支持语言的主标签匹配；命中时把该主语言的推荐标签放在候选首位（zh → zh-CN，en → en-US，这是 SDK 26.0.0 的声明推荐的值；所用 SDK 的声明没有列出推荐值时（API 23 的 CreateEngineParams.language 只写 Indicates language info of the speech），用 textToSpeech.listVoices（API 19 起；compatibleSdkVersion 低于 19 时用已建好引擎上的 TextToSpeechEngine.listVoices）查引擎支持的语言，取返回的 VoiceInfo.language 里同一主语言的那个值），原标签不作首个候选。
2. 其他语言的候选只排在同语言候选之后作回退，不按平台支持列表的固定顺序接在原标签后面。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.speech.tts.TextToSpeech）；不涉及平台资源和依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕textToSpeech.createEngine(createEngineParams: CreateEngineParams): Promise<TextToSpeechEngine>，另有回调版 createEngine(createEngineParams, callback: AsyncCallback<TextToSpeechEngine>): void（从 '@kit.CoreSpeechKit' 导入 textToSpeech，API 11 起）：语言不支持时报 BusinessError 1002300002（The language is not supported），发音人不支持报 1002300003，创建失败报 1002300005，参数缺失、类型错或校验失败报 401
- 〔适用情境 / 做法第 1 步〕CreateEngineParams（API 11 起）四个字段：language: string、person: number、online: number（0 为在线、1 为离线）、extraParams?: Record<string, Object>；API 23 声明里 language 的注释只有 Indicates language info of the speech，没有列推荐的取值和写法
- 〔做法第 1 步〕查引擎支持的语言和发音人：已建好的引擎上有 TextToSpeechEngine.listVoices(params: VoiceQuery): Promise<Array<VoiceInfo>> 和回调版（API 11 起，要先有引擎实例）；不建引擎时用模块级 textToSpeech.listVoices(queryParams: VoiceQuery): Promise<VoiceInfo[]>（API 19 起）；VoiceQuery 的 requestId: string 要唯一，online: number 为 0 在线、1 离线，extraParams 可选；返回的 VoiceInfo 有 language: string、person: number、style: string、gender: string、description: string，以及 status?: string（API 19 起）
- 〔适用情境〕Android 源码（android-36.1）里，TextToSpeech.setLanguage(Locale) 由引擎按最近匹配选语言、不保证用到完全相同的 Locale：框架把 Locale 的 ISO3 语言码、ISO3 国家码和 variant 交给引擎的 isLanguageAvailable 判定，结果不小于 LANG_AVAILABLE（0）时，经 getDefaultVoiceNameFor 取引擎为这个 Locale 指定的音色名、用 loadVoice 加载，再返回结果（取不到音色名、加载失败或取不到 Voice 时返回 LANG_NOT_SUPPORTED）——2 为 LANG_COUNTRY_VAR_AVAILABLE（完全匹配）、1 为 LANG_COUNTRY_AVAILABLE（语言和国家匹配）、0 为 LANG_AVAILABLE（只有语言匹配）；结果为 LANG_MISSING_DATA（-1）或 LANG_NOT_SUPPORTED（-2）时不换音色、原样返回；Locale 为 null 或取不到 ISO3 语言码、国家码时返回 LANG_NOT_SUPPORTED；TextToSpeech 还没连上引擎（OnInitListener 回调之前，或没绑定到引擎）或调用引擎服务出错时，也返回 LANG_NOT_SUPPORTED
