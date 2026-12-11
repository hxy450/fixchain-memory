# 固定像素画布旁仍有随系统字号的对话框或 sp 控件时，启用应用字号跟随

ID：`lesson-d2a67cf45ada7eaa4172` · 版本：1

[本主题](index.md)

## 何时使用

源主体在 Canvas 里用 px 写死字号，但有效 AlertDialog 主题、布局 sp 或 TypedValue.COMPLEX_UNIT_SP 还有可缩放文本。规格把大字体写成不适用，或 Stage 应用缺 configuration 且系统调字号后文字不变。

## 适用情境

用于裁定和实现混合界面的字号能力。普通 sp 与平台主题文字随配置更新，实际固定 px 的画布照源保留。

## 例外与边界

- 全部可见文本确实用固定 px、dp 或应用自身倍率，且没有任何随系统字号的控件时，不启用这项迁移。已有等效跟随策略时沿用。
- 源自行覆盖字体策略时保留其优先级。Android 14 及以后 200% 是系统选项上限，Android 的非线性曲线按字号变化，目标统一倍率上限只约束最大倍率。

## 原因

源端有无显式 fontScale 代码与文本是否跟随系统是两件事。Stage 应用缺省不跟随，因而会漏掉本应跟随的弹窗或控件。

## 做法

1. 从实际显示的控件和主题取字号单位。源有系统对话框的有效 sp 文字或者明确 sp 文本时，把系统字号跟随写入规格。Activity 未在 configChanges 声明 fontScale 时按源重建后的有效字号还原，声明了就保留其配置更新规则。
2. 在 AppScope/app.json5 的 app.configuration 引用 "$profile:configuration"，在 AppScope/resources/base/profile/configuration.json 写 "fontSizeScale": "followSystem"。源行为以 Android 14 及以后系统 200% 为上限时写 "fontSizeMaxScale": "2"，其余上限按源策略从 1、1.15、1.3、1.45、1.75、2、3.2 选可表达的值。
3. 随系统字号的 ArkUI 文本使用 fp。已有自绘或布局缓存参与 sp 等效文字时，在 UIAbility.onConfigurationUpdate 读有效字体配置并更新该部分，API 12 起可读 newConfig.fontSizeScale。固定 px 的画布文字和几何仍使用源固定值。

## 可选检查

- 检查 app.configuration 能解析到 profile。改变系统字号后核随系统的弹窗及普通控件放大，固定画布字号保持原尺寸。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a824609ada4969e6d96c](../../../store/cases/case-a824609ada4969e6d96c/908019d8b78ca79b9ac18fb80f8f376c83afecb1b39477e21fbda7dc145035f5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`908019d8b78ca79b9ac18fb80f8f376c83afecb1b39477e21fbda7dc145035f5`
