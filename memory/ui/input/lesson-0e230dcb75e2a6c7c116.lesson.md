# 带图标且子 EditText 写 padding=0dp 的描边 TextInputLayout，框高按图标槽定，不照搬 56dp

ID：`lesson-0e230dcb75e2a6c7c116` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把带起始或末端图标的 TextInputLayout OutlinedBox 写成 ArkUI TextInput 组合时

## 适用情境

源布局是 Material 的描边 TextInputLayout，带 startIcon 或 endIcon，子 TextInputEditText 写 android:padding="0dp"。

## 例外与边界

- 子 EditText 保留默认内距时按库默认最小框高处理

## 原因

常见的 56dp 框高来自子 EditText 的默认上下内距；内距被 padding=0dp 抵掉后，框高实际由首尾图标按钮决定。

## 做法

1. 单行框高写 48vp（首尾图标按钮默认最小 48dp 撑高，应用另设 startIconMinSize、endIconMinSize 时按应用值；hintEnabled 未关时，控件总高在框上方另加约半个上缩标签的高度，没写 hint 文字也照加）；有起始图标时文字起点距框左缘 52vp（48dp 图标槽加 4dp 间距，系统字体缩放 ≥ 1.3 时库把这 4dp 置 0；24vp 图标左距 12vp 时 TextInput 左内距给 16），不写 0（material 1.14.0-alpha05）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f8097d670cdff7293d0e](../../../store/cases/case-f8097d670cdff7293d0e/b52f5cc50ebb563be6b724f6c81b98b504deca1db3fee4bb7a4391a1358e2131.json) · 结论：diagnosis, recommendation:2
  卡片版本：`b52f5cc50ebb563be6b724f6c81b98b504deca1db3fee4bb7a4391a1358e2131`
