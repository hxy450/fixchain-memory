# OutlinedTextField 转 TextInput 时显式写透明底与四角圆角描边，不沿用 filled 底色或默认灰底

ID：`lesson-4f5cd89fdbfff16fab49` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把 Compose Material3 OutlinedTextField 转成 ArkUI TextInput，确定容器底色、圆角与描边时

## 适用情境

源端用 androidx.compose.material3.OutlinedTextField，源码没有另传 colors、shape，可带 label 与 placeholder；目标 TextInput 不设 backgroundColor、borderRadius 时显示为胶囊形灰色底框，写者可能沿用 filled TextField 的容器底色（material3 1.3.0 起 surfaceContainerHighest，基线浅色 #E6E0E9、深色 #36343B；1.2.1 及以前 surfaceVariant，基线 #E7E0EC、#49454F），或只留目标默认外观、不写描边。

## 例外与边界

- 源码给 OutlinedTextField 传了 colors 或 shape 时按传入值写；源码类名是 TextField（filled）时不套本条，按 Compose M3 TextField 一条的 filled 外观实现

## 原因

OutlinedTextField 和 TextField 的区别在容器变体：前者透明底、四周描边，后者有底色和底部指示线。TextInput 自带灰色底框，不显式覆盖或套上 filled 的底色时，输入框成了实色填充框，和源端的细线描边框不同。

## 做法

1. 按源码类名定形态：OutlinedTextField 在 TextInput 上写 backgroundColor(Color.Transparent)，四角同半径圆角取 shapes.extraSmall（应用没改时 4dp）；描边未聚焦 1dp 取 colorScheme.outline、聚焦 2dp 取 colorScheme.primary（material3 1.0.0 至 1.5.0 的默认值相同；基线配色 outline 浅色 #79747E、深色 #938F99，primary 浅色 #6750A4、深色 #D0BCFF，应用传了自己的 colorScheme 时以应用的为准），颜色用随深浅色切换的资源承载。源端没用 Modifier 定高时，描边框最小高 56dp（OutlinedTextFieldDefaults.MinHeight，1.0.0、1.0.1 为 TextFieldDefaults.MinHeight），内容加上下各 16dp 内边距超过 56dp 时（如字体放大）随内容长高，TextInput 用 constraintSize({ minHeight: 56 }) 给 56vp 的最小高；源端定了高度时按源端的高度。圆角写进 border 的 radius，或让 borderRadius 写在 border() 之后，避免被不带 radius 的 border 重置成直角。
2. 聚焦与否用 TextInput 的 onFocus、onBlur 记录状态，按状态切换描边粗细与颜色；不用 stateStyles 的 focused 来切（多态样式的焦点态只在焦点激活态下生效，触屏点击会退出焦点激活态）。源端传了 isError = true 且 enabled 不为 false 时，描边不论聚焦与否都取 colorScheme.error（基线配色浅色 #B3261E、深色 #F2B8B5，应用传了自己的 colorScheme 时以应用的为准，同样用随深浅色切换的颜色资源承载），label 文字也取 error。不论是否出错，可用时描边粗细都按聚焦与否取 2dp、1dp。源端 enabled = false 时不论是否出错、是否聚焦，描边固定 1dp、颜色取 onSurface 的 12% 透明度，label 取 onSurface 的 38% 透明度。
3. 带 label 时按 label 与 placeholder 一条用常显 Text 承载字段名（源端缩小态的 label 位于描边上沿），源端 placeholder 仍放 TextInput 的 placeholder。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-935b601c019280512930](../../../store/cases/case-935b601c019280512930/cdb4ef59998dde104b86963289c2309d711fa204917634a0568259e8cc15ae12.json) · 结论：diagnosis, recommendation:1
  卡片版本：`cdb4ef59998dde104b86963289c2309d711fa204917634a0568259e8cc15ae12`
- [case-e30ebf0211aeaca4fc7c](../../../store/cases/case-e30ebf0211aeaca4fc7c/93f70693da0878a892d75d01c8157941c15850120ef6d8e5be6e239f76c19af6.json) · 结论：diagnosis, recommendation:1
  卡片版本：`93f70693da0878a892d75d01c8157941c15850120ef6d8e5be6e239f76c19af6`
