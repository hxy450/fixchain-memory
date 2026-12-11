# SeekBar 的主题位图、双粗细轨道或触摸取值未迁出时，按生效滑条样式和触摸规则还原

ID：`lesson-39c12df52b31e01a8cf0` · 版本：2

[本主题](index.md)

## 何时使用

源 Android SeekBar 只给尺寸和值域，thumb、progressDrawable 由主题提供，或已从显式 drawable 取到滑块几何。规格只写 Slider 和回调，目标只换颜色、给 blockSize 传单个数字，或同一轨道比例点按得到不同值。

## 适用情境

用于页面和弹窗里的水平框架 SeekBar，也适用于显式滑块的 ArkUI Slider。规格记录轨道、滑块状态图、内距、值域和点拖取值。

## 例外与边界

- 源 style、布局属性或代码覆盖 drawable、内距和尺寸时使用有效值。源无拇指或当前几何、状态和点拖取值已等效时沿用。目标 Slider 使用 NONE 时 blockSize 不生效。

## 原因

主题可分别绘制轨底、次进度、主进度与状态拇指。Slider 的单一轨厚会改变分层几何，未按源内距或按下偏移映射位置会让同一次点击得到不同值。

## 做法

1. 从 SeekBar 的显式属性与有效 seekBarStyle 展开轨道和拇指，分别记录外盒、start/end 内距、thumbOffset、各层形状与点拖语义。框架 Holo 按参考绑定匹配密度与深浅的资源，双粗细轨道或取值规则超出 Slider 表达时用自绘控件。
2. 内置 Slider 可完整表达时，API 10 起用 blockSize({ width, height }) 给实际正尺寸，源方形框两边取同值。图片用 blockStyle({ type: SliderBlockType.IMAGE, image })，非圆形用 blockStyle({ type: SliderBlockType.SHAPE, shape })，完整图形使用与显示框比例相同的资产或形状以免 Cover 裁切。
3. 自绘时从各自 drawable 绘制轨底、主进度和源会显示的次进度，沿原轨道缩放进度层。以当前值定位拇指并按 disabled、pressed、selected、normal 顺序显示源 selector 的状态图，保留源外盒及轨道两端的内距。
4. 有效轨宽和 min/max 跨度均大于零且有拇指时，Down 用 (progress−min)/(max−min) 减去 (原始 x−左 padding)/轨宽保存比例差，其像素幅度超过 thumbOffset 则置零。取值时在源像素域 round(x)，用内距之间的位置算轨道比例，启用 RTL 镜像时反转比例，轨道内叠加拇指比例差与源进度偏移后按 min/max 换算、round 并限幅，轨道外取对应端值。
5. 按源时序更新进度和按压图。非滚动容器中 Down 开始拖动并取值，滚动容器内横向位移超过源 touchSlop 才开始拖，未超过且收到 Up 时按点按取值，Cancel 结束已开始的拖动并清按压。

## 可选检查

- 在内距之间的有效轨道点按 30% 和 50% 并拖到末端，核同一源配置下的取值、主轨粗细及按下和抬起图。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-de8de9ff9274ca3ce884](../../../store/cases/case-de8de9ff9274ca3ce884/d059c48a9b93c30e4e67d4f95f146b58539dcd29ad987d6d6a4b1dcdd3f6e3f8.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d059c48a9b93c30e4e67d4f95f146b58539dcd29ad987d6d6a4b1dcdd3f6e3f8`
- [case-f7cfc36e8dc61295fe43](../../../store/cases/case-f7cfc36e8dc61295fe43/7d63aa785b53f35366f4612abdaa1069efab993b30c7275bb3167aeb5df45fce.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`7d63aa785b53f35366f4612abdaa1069efab993b30c7275bb3167aeb5df45fce`
