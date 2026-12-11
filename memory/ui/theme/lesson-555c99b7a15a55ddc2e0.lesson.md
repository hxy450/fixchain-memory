# Compose 阴影和内容模糊迁到 ArkUI 像素参数时，统一按窗口密度换算

ID：`lesson-555c99b7a15a55ddc2e0` · 版本：2

[本主题](index.md)

## 何时使用

源 Modifier.shadow、Surface elevation 或 Modifier.blur 给出 dp。目标 ShadowOptions 或 blur 照抄逻辑数值，或共享投影与卡片、提示层各用手填参数及固有预设。

## 适用情境

适用于源有明确长度的投影与内容模糊。Android 平台投影可用单层近似，透明度、轮廓和偏移由实际源外观校准。

## 例外与边界

- 源已给物理 px 时按该坐标系解释，跨密度先恢复逻辑尺寸。源 elevation 为零则关闭对应投影。
- 源允许模糊边缘扩散时保留对应边缘处理。源确实使用主题影级时，可选择等效影级或校准自定义阴影。

## 原因

普通布局常用 vp，效果参数收物理 px。照抄 dp 会在高密度和多级投影下产生细弱阴影或模糊，独立预设无法跟随源 elevation，固定单层投影也无法复现 Android 的位置光照。

## 做法

1. 把源逻辑长度推成 ShadowOptions.radius、offsetX、offsetY 与 blur(value) 所需的 px。API 12 起用当前 this.getUIContext().vp2px(vp)，API 7–11 默认屏幕场景可用全局 vp2px(vp)。普通布局保持逻辑长度。
2. 同一套数值型 elevation 的 Surface、自绘卡和提示宿主都调用一个换算函数，传各自 elevation 与当前 UIContext，替换绕行的数值或预设。匹配源已有实测校准时沿用校准值。单层初值可用 radius = vp2px(elevation)、offsetY = vp2px(elevation / 2)、offsetX = 0。
3. 按不同 elevation 和屏幕位置的源样本校准单层半径、偏移和主题透明度，保留各来源的深浅色分支。底晕、顶部和侧边分别达标时才视为同一外观。
4. 源内容 blur 在矩形内取样且可见边缘无需淡出时，让专用背景模糊层越过视口，换算半径后用外层 clip 裁到可见区。源有图案平移时应覆盖整个采样相位。

## 可选检查

- 查实际用数值 elevation 的调用是否均走换算，并对照两个以上级别和不同位置的投影或模糊边缘。

来源支持：3 张卡 · 2 次迁移 · 1 个应用

## 来源（按需复核）

- [case-6aedeaac4c252c3c5626](../../../store/cases/case-6aedeaac4c252c3c5626/cb859fb4cd4eff0d54a717636ac7b7bcac5b5b0656eb9688d0f19721977a84b9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`cb859fb4cd4eff0d54a717636ac7b7bcac5b5b0656eb9688d0f19721977a84b9`
- [case-75329cae60986f74dc43](../../../store/cases/case-75329cae60986f74dc43/03422478523b463e70feeccf65d3a54f73c2cf4463d4df454e234046c3cc04f1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`03422478523b463e70feeccf65d3a54f73c2cf4463d4df454e234046c3cc04f1`
- [case-f4f67940ef03672d639c](../../../store/cases/case-f4f67940ef03672d639c/0c84d1476bf96ef042d71bcce5b94c7ae01ad2cf21e2004e85cd794b9ed5ca63.json) · 结论：diagnosis, recommendation:3
  卡片版本：`0c84d1476bf96ef042d71bcce5b94c7ae01ad2cf21e2004e85cd794b9ed5ca63`
