# 源 drawable 或 Compose 具名图标有原路径时，按实际样式和状态交付原媒体

## 何时使用

源菜单行、标题或操作栏的 src、复合 drawable、背景或运行时换图已可定位。目标只剩文字，改用近名图片、系统符号、字形或统一着色，或只查 base/media 就判缺、编译报缺基础资源。 源依赖 Icons.Rounded 或 AutoMirrored.Rounded 而 SVG 放了 Filled 路径，或者 Text 中的字面 emoji 被映射成 SymbolGlyph 时也适用。 只看到 setDisplayHomeAsUpEnabled 或主题默认复合图，目标给通用 chevron 或符号时，也从实际依赖取图。 Compose Material 组件引用实际依赖中的命名图标、工程没有 drawable，转换器需重建 SVG，或 SVG 缺弧、留有空轮廓及未识别的路径调用时也适用。 资源收尾拿到同名 Material Symbols 或用 sys.symbol 近似 Compose Material Icons 字形时也适用。

## 适用情境

用于确定目标每个可见槽和状态绑定哪份源媒体。覆盖同模块转换、已用图片被替换、层叠装饰和同一按钮随选中、模式或主题切换的分支。 库矢量用路径源码或实际字节码恢复绘制槽。

## 例外与边界

- 产品批准替换资产时按批准范围实施。源运行时本就选择占位、动态图标或有意在透明图下铺独立色层时保留相应分支。
- 源为矩形 shape 或特殊拉伸背景时沿实际 Drawable 绘制规则，原资源与各配置的显示效果已经等效时沿用。

## 原因

资源名、配置、运行时状态和绘制层共同决定图形。邻页同用途图片、占位字形与强制着色会改变图标和反馈。限定目录已有原图时，缺基础条目仍可能导致构建失败。 PathBuilder 的绘图调用决定每一段轮廓，漏掉一段弧即可让内部图案消失，外框和包围盒仍可能吻合。

## 做法

1. 沿实际 src、drawableStart、background 和运行时换图列状态、媒体和所在节点，含嵌套图、背景、前后置图与邻接文字。目标只找到近名资产、纯文字、通用符号或错误着色时，按源引用和当前配置恢复整组。 源 Text("⭐") 等字面文本列入对应文本槽原样输出，图标资源映射只接受实际 drawable、Icon 或其他媒体引用。 发现库内只有 PathBuilder 指令、目标 SVG 漏弧线或转换器静默跳过未知调用时，执行第 5、6 步。 规格把 Icons.Filled、Outlined、Rounded、Sharp、TwoTone 及 AutoMirrored 下的实际组名与图标名记入槽表，锁定与源构建一致的制品。
2. 先在资源映射及目标模块所有限定 media 目录找同源图。缺图时从源构建变体匹配的 drawable 目录导入并保持密度及其他配置语义，重名可加模块前缀。只有正确限定图且编译要求基础资源时，把源默认图或同一原图的等效基础图置于 base/media，保留同名限定图。源文件确实不可用时把缺口登记到其槽和状态。 Compose 命名图标缺源 drawable 时执行第 5 步。 AppCompat 的 Up 或复合图由库主题提供时，从锁定版 AAR 实际 drawable 解析 viewport、尺寸、pathData、tint 与 autoMirrored。默认 abc_ic_ab_back_material 用 24×24、原路径和有效 colorControlNormal 转 SVG，Image.matchTextDirection(true) 跟随实际方向，应用覆写导航图时则取该资源。
3. 用 Image($r('app.media.…')) 或等效绑定保留有效绘制尺寸、复合图逻辑侧与间距、装饰层和行尾槽。按源运行分支成组切换图、文字字号和文字色，覆盖未选与已选、模式反向动作等实际状态。源图自带颜色且源未设染色时直接保留本色并去掉目标额外的 fillColor 或 colorFilter，源有动态染色时按状态、深浅和主题绑定有效色资源。
4. 透明媒体按源叠放关系绘制。源露出页面背景时用保留 alpha 的媒体叠在对应页面色上，源有独立底色或背景图时把它留在下层。浅深或其他配置有不同媒体时用同名限定资源承载。
5. 按实际锁定的 Core／Extended 版本、完整图标风格和名称取 PathBuilder 源码或从 AAR 的 classes.jar 还原实际执行的路径调用，按参考保留每个 path 的指令顺序、绝对和相对坐标、画布与绘制属性。AutoMirrored 在使用点保留随布局方向镜像，取不到该变体时给相应槽登记缺口或已确认的替代。 只有与锁定 ImageVector 的实际几何和画布等效时，才可取同风格的 Google Material Icons 原 SVG，如 materialicons 或 materialiconsoutlined 的 24px.svg，核实图标轮廓、path 与 viewBox，另有纯透明包围路径时可剔除。媒体尚未就绪时按原名登记待补槽位和资源交接。
6. 脚本遇到未映射的绘图调用或参数个数不符时停止并报图名、路径及调用，把路径构建辅助调用与实际绘图指令分开计数。逐图按解析后的指令段对账并列出只移动而未绘制的子路径，按源确认有意留空的轮廓，抽检覆盖实际出现的各类指令，有几何差异先校验双方的解析与参数切分。 批量区分 Material Icons 与 Material Symbols，24×24 画布只作初筛，再和原 ImageVector 校对路径，不能凭同名或同用途消项。

## 可选检查

- 自己写脚本对照本次源槽和状态表、目标资源引用与限定目录，只看漏图、近名替代、意外滤镜或缺 base 的项。核嵌套背景和前景、透明边缘及选中与未选中画面。
- 自己写脚本比对输入矢量路径的版本、变体与目标 SVG 几何，只看不一致或来源缺失的项。

## 参考

- PathBuilder 到 SVG（绝对／相对及每段参数数）：moveTo M/m（2）、lineTo L/l（2）、horizontalLineTo H/h（1）、verticalLineTo V/v（1）、curveTo C/c（6）、reflectiveCurveTo S/s（4）、quadTo Q/q（4）、reflectiveQuadTo T/t（2）、arcTo A/a（7，横半径、纵半径、旋转角、大弧标志、正向扫掠标志、终点 x/y；两个布尔依次用 0/1）、close Z（0）。相对方法名带 Relative，终点等坐标保存为偏移。
