# 输入框的光标来自字段 drawable 或实际主题时，按当前字段取色量宽再写 caretStyle

ID：`lesson-671c8075fb0c0dbc91b1` · 版本：1

[本主题](index.md)

## 何时使用

Android 输入控件只在某些字段上声明 textCursorDrawable，或当前页没有显式光标样式而另页颜色不同。目标复制邻页的 caretColor、写 caretWidth，或根据其他 Activity 的光标采样补当前页。

## 适用情境

用于实现和对齐 TextInput 的光标宽、色及垂直位置。TextArea 或 Search 采用同一源值判定，但使用各自支持的目标接口。

## 例外与边界

- 源字段无显式覆盖且目标已有同配置下等效光标时沿用。当前源页面无法到达且有效主题链和控件着色无法核实时，先保留现值并把该基准标为待确认。

## 原因

光标按当前字段的 Drawable、主题和文本行布局求得。同组另一字段或另一个 Activity 的像素会给出错误的颜色和宽度，目标另写不存在的属性还会阻断编译。

## 做法

1. 逐字段判定 textCursorDrawable 和运行时覆盖。显式 solid/size 的 shape 解析实际配置下的颜色和宽度，分别落实到对应字段，旁边无覆盖的字段走自己的主题默认。当前源页出现同主题假设与可见差异冲突时，在该 Activity 的实际字段用第 2 步取样。
2. 需要像素证据时在同配置的实际源输入框捕获光标闪烁前后两帧，靠帧差定位，再量宽高和取色。用其他页推导时先证实两个字段的主题、样式及着色相同，并在记录写明实测页。
3. Stage 的 TextInput 自 API 10、Search 自 API 10、TextArea 自 API 12 用 caretStyle({ width, color })，宽度使用等效 vp，颜色随源深浅配置引用资源。API 12 起该颜色同时用于文本手柄。更早的 TextInput 或 TextArea 只覆写颜色时用 caretColor，宽度需求保留为待实现的控件能力。TextInput 已有 caretColor 与 caretStyle.color 的同时写入时，保留同一有效颜色设置，避免后写覆盖。
4. TextInput 自 API 12 支持 lineHeight 的输入模式中，光标高度或基线有明确差异时按源文本行高和字段内位置调整该行及对齐。密码模式的 lineHeight 不生效，按现有密码框实际行布局单独保留差异，避免把同组其他字段的位移直接套入。

## 可选检查

- 核显式指定、未指定和深浅切换各字段的光标。宽、色引用与当前字段对应，文本手柄一并检查。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-84754321501fb68838ca](../../../store/cases/case-84754321501fb68838ca/3f3463ed3d961b5111a1ac32e6c7a95587c06d7746f3ab9a54fe09afe015fd8a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3f3463ed3d961b5111a1ac32e6c7a95587c06d7746f3ab9a54fe09afe015fd8a`
- [case-f6c7146888f4d05c7874](../../../store/cases/case-f6c7146888f4d05c7874/974d16c9dd13c77964bc658d99a6e48a27f07088183ffdb0af6294470f9977c3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`974d16c9dd13c77964bc658d99a6e48a27f07088183ffdb0af6294470f9977c3`
