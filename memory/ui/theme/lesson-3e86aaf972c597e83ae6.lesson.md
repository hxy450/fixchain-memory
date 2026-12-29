# Material 主题把面层色覆盖成与 colorSurface 同一底色时，带高度的面层按叠加主色后的合成色写

ID：`lesson-3e86aaf972c597e83ae6` · 版本：2

[本主题](index.md)

## 何时使用

规格提取阶段从源主题解析各面层实际底色、写色板时；界面实现阶段给底栏、底部面板、对话框、浮起按钮、下拉层上色时

## 适用情境

源端用 Material Components 或 Material3 主题，某套主题变体（常见于纯黑 AMOLED）把 colorSurface 与各面层容器色覆盖成同一底色；底栏、底部面板、对话框、浮起按钮等带 elevation。

## 例外与边界

- 主题 elevationOverlayEnabled 为 false，或面层底色取值与 colorSurface 不同，按声明值写；面层背景不是 MaterialShapeDrawable 时不按高度公式叠加，按该背景实际的图层写（material 1.14.0-alpha05 的 Material3 标准 PopupMenu 是单层 shape，取声明值；MaterialComponents 深色主题的弹出菜单和 material 1.10.0 及更早的 Material3 弹出菜单，API 23 起在底色上固定盖一层叠加色（分别 11%、8%），不看 elevationOverlayEnabled，要合成进去）

## 原因

主题里声明的覆盖色不是带高度面层的画面颜色，组件绘制时会按高度再叠一层叠加色；照抄声明值会让面层与页面融成一片。

## 做法

1. 主题 elevationOverlayEnabled 为 true（Material3 主题浅色、深色都默认开启，叠加色 elevationOverlayColor 默认 colorPrimary；MaterialComponents 深色主题默认开启、叠加色默认 colorOnSurface，MaterialComponents.Light 系默认关闭；DayNight 主题按当前深浅模式取对应一支；应用主题另设时以应用的为准）时，底色等于 colorSurface 且带高度的面层，按 (4.5·ln(高度dp+1)+2)% 的不透明度把叠加色合成到底色上，高度 0 的面不叠加；规格按组件实际高度写合成后的色值，随强调色变化的写成公式。
2. 色板按面层高度分别留键（底栏、底部面板、对话框、浮起按钮、下拉层），换强调色时重算，不与页面背景共用一个底色值。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-07ce02989a2c845c391d](../../../store/cases/case-07ce02989a2c845c391d/b9b7e84f7b1e2a9c3176530faf7a40e4ca13c0757414434f1f3ea6ddb8dc68d0.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b9b7e84f7b1e2a9c3176530faf7a40e4ca13c0757414434f1f3ea6ddb8dc68d0`
