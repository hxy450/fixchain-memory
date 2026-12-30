# Material 圆形进度指示器被布局拉大时线宽随尺寸放大：strokeWidth 按比例换算，不照抄 trackThickness

## 何时使用

界面实现与规格提取阶段，把 Material CircularProgressIndicator 换成 ArkUI 环形 Progress、确定直径与线宽时

## 适用情境

源布局的 CircularProgressIndicator 在 ConstraintLayout 里用 0dp 约束（可加比例）或 match_parent（ConstraintLayout 自身该方向不是 wrap_content 时）、或在 RelativeLayout 里用两侧对齐规则撑到远大于默认 indicatorSize（40dp），布局里常只写很小的 trackThickness、没写 indicatorSize；目标用 Progress 的 ProgressType.Ring。

## 例外与边界

- 控件该方向没有被 RelativeLayout 两侧对齐规则定长，且是 wrap_content，或在 FrameLayout、LinearLayout、RelativeLayout 里写 match_parent、固定 dp、layout_weight，或在 ConstraintLayout 里写固定 dp 时，实际边长仍是 indicatorSize + 2×indicatorInset（另加 padding），比例为 1，各尺寸按原值使用，不按布局里写的边长放大

## 原因

Material 圆形指示器以 indicatorSize + 2×indicatorInset 为基准尺寸绘制，再把画布缩放到实际边长，线宽和内缩一起放大（material 1.12.0 的 CircularDrawingDelegate.adjustCanvas）；把 trackThickness 原值写成 strokeWidth，大环只剩一圈细线。

## 做法

1. 从布局和生效样式取 trackThickness、indicatorSize、indicatorInset（布局没写就取样式；MaterialComponents 与 Material3 的默认圆形样式 indicatorSize 40dp、indicatorInset 4dp，material 1.12.0、1.14.0 的 res/values），按 k = 实际边长 / (indicatorSize + 2×indicatorInset) 换算：strokeWidth = trackThickness × k，环外径 = indicatorSize × k，四周各留 indicatorInset × k 空白。
2. 边长由 ConstraintLayout 的约束（0dp、含链内权重，或 match_parent）或 RelativeLayout 两侧对齐规则决定时用目标实际布局出的边长代入同一式子（LinearLayout 的 layout_weight 不放大圆环），不按某台设备的截图值写死线宽。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；平台资源未用；material 1.12.0/1.13.0/1.14.0、constraintlayout 2.1.4/2.2.1、constraintlayout-core 1.0.4/1.1.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 例外与边界〕CircularProgressIndicator 的 onMeasure 报出的尺寸恒为 indicatorSize + 2×indicatorInset + padding，不看父布局给的 MeasureSpec（material 1.12.0、1.13.0、1.14.0）；FrameLayout、LinearLayout（含 layout_weight）按子 View 的测量值定位置，在其中写 match_parent 或大的固定 dp 都撑不大圆环。
- 〔适用情境〕ConstraintLayout 按约束解出的宽高给子 View 布局：0dp（约束决定）的边等于约束算出的长度（带 1:1 比例时另一边同值）；写 match_parent 的边在 ConstraintLayout 自身该方向不是 wrap_content（自身 match_parent 或固定尺寸）时，等于父布局扣掉 padding 和 margin 后的长度；这两种边上圆环都随之放大。写固定 dp 的边按子 View 报的测量值取、不放大（constraintlayout 2.1.4、2.2.1）。RelativeLayout 里某方向两侧都有对齐规则（如 alignParentStart 加 alignParentEnd）时该方向也按两侧距离定长。
- 〔原因〕绘制时 CircularDrawingDelegate.adjustCanvas 用 bounds 宽、高分别除以 (indicatorSize + 2×indicatorInset) 缩放整幅画布，bounds 是视图宽高减 padding：环直径、trackThickness、trackCornerRadius、轨道间隙和 inset 一起按比例放大；只有一个方向被撑大时两个比例不同，环画成椭圆（material 1.12.0、1.13.0、1.14.0）。
- 〔原因〕安卓设备上，宽高 0dp、1:1 约束拉到三百多 dp、trackThickness 1dp、indicatorInset 0dp、没写 indicatorSize 的 CircularProgressIndicator（material 1.12.0）画出来是明显的粗环，不是 1dp 细线。
- 〔做法第 1 步〕缩放前环以视图扣掉 padding 后的区域中心画，描边中线直径为 indicatorSize − trackThickness、描边宽 trackThickness，外径即 indicatorSize；缩放系数 k = (边长 − padding) / (indicatorSize + 2×indicatorInset)，屏上外径 indicatorSize×k、线宽 trackThickness×k、四周空白 indicatorInset×k。
- 〔做法第 1 步〕布局、style 和主题都没另设时的默认尺寸（material 1.12.0、1.14.0）：MaterialComponents、Material3 主题的默认圆形样式和 .Medium 为 indicatorSize 40dp、indicatorInset 4dp、trackThickness 4dp；.Small 为 28dp / 4dp / 3dp；.ExtraSmall 为 20dp / 2dp / 2.5dp；1.14.0 的 Widget.Material3Expressive.CircularProgressIndicator.Wavy 为 48dp / 0dp（各屏幕配置同值）。
- 〔做法第 1 步〕indicatorSize 小于 2×trackThickness 时按 2×trackThickness 取；这些尺寸读成整数像素（四舍五入，非零值至少 1px），例如 1dp 在 2.625 密度上是 3px，缩放的是取整后的像素值。
- 〔做法第 1 步〕应用没另设时轨道色：Widget.MaterialComponents.CircularProgressIndicator 的 trackColor 是透明（不画轨道）；Material3 默认圆形样式的轨道是 ?attr/colorSecondaryContainer（基线浅色 #E8DEF8、深色 #4A4458），指示段是 ?attr/colorPrimary；应用主题或布局另设时以应用的为准，目标侧用 base 与 dark 两份颜色资源。
- 〔做法第 1 步〕Progress 环形（ProgressType.Ring）的线宽由 style({ strokeWidth }) 设（RingStyleOptions / ProgressStyleOptions）：Length，默认 4.0vp，须大于 0、不支持百分比；大于等于半径时改按半径的二分之一。
- 〔做法第 1 步〕Progress(Ring) 不设 color 时前景色在 API 10 起是 '#ff86c1ff' 到 '#ff254ff7' 的蓝色渐变；Progress 重写了通用属性 backgroundColor，直接设在 Progress 上的是轨道底色；两者都接收 $r 颜色资源（跟深浅色走）。
- 〔做法第 2 步〕目标端实际边长可在运行时取到：onSizeChange（API 12 起）在布局使组件尺寸变化时回调 (oldValue, newValue)，给出组件绘制出来的宽高；只设 width 和 aspectRatio(1) 时 height 等于 width。
