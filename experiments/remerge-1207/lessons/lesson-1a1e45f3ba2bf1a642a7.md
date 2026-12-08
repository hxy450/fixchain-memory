<!-- lesson-1a1e45f3ba2bf1a642a7 · 由 lesson-74d535afb21b2270119e 那组卡重新归并 · 新建 -->

# Compose Material Icons 具名矢量按库版本和变体迁为 SVG，重建时逐指令保真并拒绝漏译

## 何时使用

规格提取、资源补齐或页面实现时，源端通过 androidx.compose.material.icons 的 Icons.* 或 Icons.AutoMirrored.* 引用具名 ImageVector，目标写了近似系统符号、异族 SVG，或需要从类包重建该矢量。

## 适用情境

源端图标由 material-icons-core 或 material-icons-extended 提供，应用 drawable 里可以没有对应文件。目标的规格、页面图标槽或媒体资源可能按语义选了别的字形、混用了变体，或从 AAR 导出时漏掉了部分路径指令。

## 例外与边界

- 源端显式引用自有 drawable、另一个图标库或字面字符时，按实际来源迁移。已保真落地的同一字形和变体沿用。
- 精确资源暂缺且验收允许占位时，保留同名 media 接线并登记 resource-pending-asset 或 MISSING；批准使用近似图的，单列替代并保留原图名和变体。

## 原因

具名矢量的外形由依赖版本、变体和有序路径决定。按语义挑图会换掉字形，按已识别指令过滤字节码会遗漏绘制段，图标仍可加载且外轮廓仍可能完整。

## 做法

1. 源端是 material-icons 的具名引用而目标用了近似 sys.symbol、Material Symbols、别的变体或未经完整比对的重建 SVG 时，按源依赖版本、图标名、变体和 AutoMirrored 标记登记每个不同图标及状态的 media 映射。规格与实现保留该资源名，资源未到按缺口交接。
2. 优先从已解析版本的 core/extended 源码包取 ImageVector，按第 3 步导出 SVG。取官方 Material Icons 矢量时用同名同变体的 materialicons（Filled）、materialiconsoutlined、materialiconsround、materialiconssharp 或 materialiconstwotone，并以对应库图形校准。标准图标保留 viewBox="0 0 24 24" 与路径顺序、填充规则和各路径透明度，只删除已确认无填充、无描边的整画布占位路径；在资源映射中记来源和版本。
3. 从源码重建，或只有 AAR 的 classes.jar 时，按同版本 PathBuilder 把每条相应调用或 PathNode 顺序写成 M/m、L/l、H/h、V/v、C/c、S/s、Q/q、T/t、A/a、Z；A/a 依次写两个半径、旋转角、isMoreThanHalf 与 isPositiveArc（布尔转 0/1）、绝对终点或相对位移。遇到未映射调用、无法还原的参数或路径边界就报出图标和调用并停止发布该批。
4. 自己写脚本逐图逐路径对比输入调用和输出指令的数量、顺序、参数及相对坐标，只看报出的差异；源端有绘制而产物只剩移动的轮廓判失败。用能覆盖本批所有指令类型的样本和独立同变体矢量或原库渲染对照，含弧段和反射曲线；先排除解析和重建误差，再判版本差异。
5. 接入时保留原尺寸、状态、点击与无障碍语义。用 Image($r('app.media.<名>')) 加载 SVG；源端按主题或状态统一 tint 时映射有效颜色及 alpha 到 fillColor，采用随主题切换的颜色资源，源端无 tint 时保留原填充；原图方向和颜色已能由 MenuItem 的 startIcon 或 endIcon 表达时，直接传同一 media 引用。
6. 只有源端会自动镜像的图标才随实际布局方向翻转。布局方向与系统语言方向一致时，SVG Image 用 matchTextDirection(true)；页面显式改了方向时，按该布局方向选择普通或预先水平镜像的 SVG，并关闭系统语言镜像。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 material-icons-core/extended 1.0.0、对应的 -android 1.7.8，ui-graphics 1.0.0、ui-graphics-android 与 ui-android 1.7.8，Compose Material 1.7.8、Material3 1.4.0；未用平台资源。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 做法第 1、2 步〕Compose Material Icons 的同名属性按 Filled、Outlined、Rounded、Sharp、TwoTone 变体返回 ImageVector；库的标准图标构造设定尺寸为 24×24dp、视口为 24×24，同名不同变体或同变体不同版本的轮廓可有差异。
- 〔原因 / 做法第 1、2 步〕官方 Material Icons 的 24px SVG 按 materialicons、materialiconsoutlined、materialiconsround、materialiconssharp、materialiconstwotone 区分风格，viewBox 为 0 0 24 24；Filled Check 用折线，Rounded Check 在转角使用曲线，部分 SVG 另有无填充、无描边的整画布路径。
- 〔例外与边界 / 做法第 1、2 步〕Compose 的 material-icons 库提供 Material Icons 字形；Material Symbols 是新的图标族，两个图标族可以用相同的名称标识各自的字形。
- 〔做法第 2、3 步〕Compose Material Icons 的一个 ImageVector 可以包含多个有序 materialPath，各路径有独立的填充规则和透明度，TwoTone 可以同时使用半透明路径和不透明路径。
- 〔适用情境 / 原因 / 做法第 3 步〕Android 端 material-icons-core 和 material-icons-extended 的对应 AAR 将图标构造编译到 classes.jar 的图标类，样本类的图形由 PathBuilder 调用及其操作数表达，类中没有一条可抄出的完整 SVG 路径字符串。
- 〔做法第 3、4 步〕Compose PathBuilder 的移动、直线、水平线、垂直线、三次曲线、平滑三次曲线、二次曲线、平滑二次曲线、椭圆弧和闭合调用分别加入 PathNode，SVG 对应 M/m、L/l、H/h、V/v、C/c、S/s、Q/q、T/t、A/a 和 Z；S/s 每段为 4 个坐标数，C/c 每段为 6 个。
- 〔做法第 3、4 步〕PathBuilder 的 arcTo 与 arcToRelative 将半径、轴旋转角、isMoreThanHalf、isPositiveArc 和终点写入弧段节点；SVG A/a 用 0/1 表示两旗标，A 的终点为绝对坐标，a 的终点为相对当前点的位移。
- 〔原因 / 做法第 3、4 步〕在矢量图中，M/m 只改变当前点；若原本在移动之后的弧段被省略，显示时该轮廓没有墨迹，其他完整的轮廓仍然显示。
- 〔做法第 4 步〕Compose Outlined.Casino 的五个圆点各以一对相反终点位移的 arcToRelative 绘制；官方 Material Icons 的同变体 SVG 把相同几何写成 circle 元素。
- 〔做法第 5 步〕ArkUI 全局组件 Image 从 API 7 起可用，当前 SDK 声明 Image(src: PixelMap | ResourceStr | DrawableDescriptor): ImageAttribute；静态本地 SVG 可作为 Resource 传入，首次加载失败或图片尺寸为 0 时组件大小为 0。
- 〔做法第 5 步〕Compose Material 1.7.8 的 Icon(imageVector) 未另传 tint 时用 LocalContentColor 并按 LocalContentAlpha 设 alpha，Material3 1.4.0 用 LocalContentColor；两者显式传 Color.Unspecified 时都跳过着色，保留矢量自身颜色。
- 〔做法第 5 步〕静态 SVG 的 ImageAttribute.fillColor(value: ResourceColor): ImageAttribute 从 API 7 起可用，未设置时保留图源填充，设置有效颜色时替换可绘制元素的填充色，传无效色时浅色模式为黑、深色模式为白；API 21 起开启 supportSvg2(true) 时，fill='none' 的元素保持无填充。
- 〔适用情境 / 做法第 5 步〕ArkUI MenuItemOptions 的 startIcon?: ResourceStr 和 endIcon?: ResourceStr 从 API 9 起分别显示首尾图片，未配置时相应位置不显示图标；API 12 起配置同位置的 symbolStartIcon 或 symbolEndIcon 会遮掉对应的图片槽。
- 〔做法第 1、6 步〕Compose Material Icons 1.7.8 的 AutoMirrored 变体将 autoMirror 置 true，VectorPainter 仅在图标启用 autoMirror 且当处 DrawScope 布局方向为 RTL 时水平镜像；普通变体的构造没有开启 autoMirror。
- 〔做法第 6 步〕ArkUI 静态 SVG Image 的 ImageAttribute.matchTextDirection(value: boolean): ImageAttribute 从 API 7 起可用，未设时为 false；传 true 时跟随系统语言方向，在 RTL 语言下水平翻转。
