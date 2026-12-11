# 线性进度条引用 progressDrawable 时，按图层还原轨道、圆角和进度填充

ID：`lesson-c146e8f8d3a9f5c8f858` · 版本：1

[本主题](index.md)

## 何时使用

Android ProgressBar 的有效 progressDrawable 是带轨道和进度层的 drawable，但规格只记录布局外距和初值，或目标 Linear Progress 沿用细轨、套用了其他语义的底色或漏掉渐变。

## 适用情境

迁移有明确层、裁切或尺寸约束的确定性线性进度条，包含启动页，也包含普通进度提示。

## 例外与边界

- 源由 indeterminateDrawable 绘制时保留源的循环和未知进度样式。源另设 tint、运行时换图或有 secondaryProgress 时按实际生效的图层分别保留，已有等效表达时沿用。

## 原因

布局控制进度控件的外盒，drawable 控制轨道和进度层，两个层还可受到 level 或 tint 的不同作用。套默认轨道会同时改变粗细、圆角和填充图形。

## 做法

1. 读生效的 progressDrawable 并递归展开状态、轨道、进度和裁切层。规格与实现分别落实控件外盒、有效轨道粗细、真实圆角、各层颜色、渐变端点和方向，以及进度初值、上限和增长方向。颜色和尺寸随主题变化时给深浅两套同名资源，源同值时共用。
2. 用可表达源轨道的 ProgressType.Linear 时，先用外盒控制方向，再明确设置源对应 strokeWidth、有效 strokeRadius、轨道 backgroundColor 与前景 color。Stage API 10 起 LinearStyleOptions 可以设置圆角，允许范围是 0 至 strokeWidth 的一半。仅当 API 23 起的线性渐变及其实际方向和起止映射等效时用 Progress 的 LinearGradient。
3. 源需要保留不同轨道和进度半径、明确的裁切锚点或渐变坐标，而当前 API 的 Progress 无法给出同样效果时，自绘轨道与前景。源是按 level 裁切固定渐变时，按源 bounds、端点和停点先确定渐变，用当前进度和源锚点决定裁切区域。源明确按 level 缩放渐变时，再以当前 level 改变端点。

## 可选检查

- 核本次进度的初值、部分值和终值，分别比较外盒、有效轨道高度、底色、圆角及渐变是否按源裁切或缩放。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-9a108f83b6eca279b883](../../../store/cases/case-9a108f83b6eca279b883/4cd9ef552cba32de12e390c179ab864682536aef67fe4ec3da1364d479ef26dc.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4cd9ef552cba32de12e390c179ab864682536aef67fe4ec3da1364d479ef26dc`
