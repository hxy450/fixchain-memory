# 带参 $r 字符串资源里的字面百分号不照搬 Java 的 %% 转义：组件经 $r 传参显示时写单个 %

ID：`lesson-8fb4a4034f1de049d4ff` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，为动态文本新建或转写带 %d/%s 占位的 string.json 资源，并在 Text 等组件中用 $r('app.string.x', 参数) 显示时

## 适用情境

源端用字符串拼接（如 "$n %"）或 String.format/getString 生成含字面百分号的文本，Android 格式串里字面百分号写作 %%；目标在 base/element/string.json 建带占位符的资源，由组件的 $r(name, args) 格式化显示。

## 例外与边界

- 资源值不带格式参数、按原文直接显示时，百分号不参与格式化，按源文案原样写

## 原因

Java/Android 的 String.format 用 %% 表示字面百分号；照搬进 ArkUI 资源后，在已观察的 HarmonyOS 6.1（API 23）设备上 Text($r('app.string.x', n)) 只替换 %d，%% 原样显示，进度一类文本变成“0 %%”。编译和资源校验都不报错，只确认资源键能解析发现不了。

## 做法

1. 组件经 $r 传参显示的资源值里，字面百分号写单个 %（例：%d %）；资源值改由 resourceManager 的 getStringSync(resId, ...args) 或 getStringByNameSync(resName, ...args) 带参格式化（不经组件 $r）时，这两个接口的文档写 %% 转义为 %，字面百分号按文档写 %%；源端本是字符串拼接时，资源值按源端拼出的字面结果写，不套用 String.format 的转义。
2. 转写完成后检索工程里其余带格式参数且含 %% 的资源值（rg -n "%%" entry/src/main/resources/*/element/string.json），其中经组件 $r 传参显示的同样改写，经 resourceManager 带参接口格式化的按第 1 步保留 %%。

## 可选检查

- 新建带参资源后，用规格样值（如 0、50、100）看一次组件实际渲染的整段文本

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-06f99f6c6cfb81e0c5f0](../../../store/cases/case-06f99f6c6cfb81e0c5f0/0ce2fbee7608b52d462c6dfde2befbf685b9089630152190244687a87c718be2.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0ce2fbee7608b52d462c6dfde2befbf685b9089630152190244687a87c718be2`
