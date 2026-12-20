# 输入语言标签交给 CoreSpeechKit 建引擎前按主语言映射成推荐标签（zh-CN、en-US），同语言候选排在回退之前

ID：`lesson-8ec08046b56c48ba7c1a` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-857413102b377c03596c](../../../store/cases/case-857413102b377c03596c/59d50b1739a6bc26077909ce8d2e1c007cb49a4b86d3fe4b2241402e6623a65f.json) · 结论：diagnosis, recommendation:1
  卡片版本：`59d50b1739a6bc26077909ce8d2e1c007cb49a4b86d3fe4b2241402e6623a65f`
