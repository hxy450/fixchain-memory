# 本应用 Activity 声明了某 MIME 的 VIEW intent-filter 时，点该类型文件先路由到应用内页面，其余再交系统打开

ID：`lesson-19fcea3969a580d2a3ca` · 版本：2

[本主题](index.md)

## 何时使用

功能实现阶段，实现文件列表条目点击和“打开方式/按类型打开”的分类型路由时；规格提取阶段写文件打开映射时

## 适用情境

安卓文件管理器点击文件或在打开方式里选类型时发 ACTION_VIEW（或经选择器），本应用自己的 Activity（如文本编辑器）在 AndroidManifest 声明了 text/* 等 MIME 的 VIEW intent-filter，所以这些类型在安卓上回到应用内页面；目标里对应的页面是 Navigation 下的 NavDestination。

## 原因

隐式 Want 只匹配在 module.json5 skills 里声明了受理能力的 Ability，NavDestination 页面不参与匹配；把所有文件一律交给系统打开，本应用自己处理的类型就落到系统预览或“没有可用应用”，应用内页面没有任何入口。

## 做法

1. 从 AndroidManifest 列出本应用 Activity 的 VIEW intent-filter（mimeType、扩展名），打开逻辑先按 MIME 或扩展名把这些类型 pushPathByName 到对应的应用内页面，其余类型再用隐式 Want 交给系统；“打开方式”里按类型打开（如选 Text）同样进应用内页面。
2. 规格写文件打开映射时，把本应用自己处理的 MIME 和进入的页面写进验收与对接点，不只写“交给系统打开”；外部应用拉起本应用页面的入口另按 intent-filter 映射 skills。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-29bc73a90377fe223aa9](../../../../store/cases/case-29bc73a90377fe223aa9/1287dc3f1e686db916e143b36b2fbf7d8b5c8bdf2f78420cf67875b5930f29f0.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`1287dc3f1e686db916e143b36b2fbf7d8b5c8bdf2f78420cf67875b5930f29f0`
