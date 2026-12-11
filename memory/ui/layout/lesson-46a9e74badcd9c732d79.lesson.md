# 源 drawable 或 Compose 具名图标有原路径时，按实际样式和状态交付原媒体

ID：`lesson-46a9e74badcd9c732d79` · 版本：8

[本主题](index.md)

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

来源支持：12 张卡 · 已知 7 次迁移（部分未记录） · 已知 7 个应用（部分未记录）

## 来源（按需复核）

- [case-0848ab137044cb92d1bc](../../../store/cases/case-0848ab137044cb92d1bc/1b8dbd30951aec40912fda717800da9383cdc52429f479cbae2d27c1fd708e37.json) · 结论：diagnosis, recommendation:6
  卡片版本：`1b8dbd30951aec40912fda717800da9383cdc52429f479cbae2d27c1fd708e37`
- [case-2dbd641ac7d3e926cda7](../../../store/cases/case-2dbd641ac7d3e926cda7/9f617e179563730555fd922a4b1eccc176fed019e9f14bd83673232fa8e40888.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`9f617e179563730555fd922a4b1eccc176fed019e9f14bd83673232fa8e40888`
- [case-4f4db97a21303734c63e](../../../store/cases/case-4f4db97a21303734c63e/f4733ca13f22a662b77b58e0cad1cf3f074cd4fd2a1438f0f639a5ab7d03e48c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f4733ca13f22a662b77b58e0cad1cf3f074cd4fd2a1438f0f639a5ab7d03e48c`
- [case-4f627840679361f165a3](../../../store/cases/case-4f627840679361f165a3/8b0f7cc40d821777a77dc3bf68c6739f335039023414e9bcb04404d5b4ac02e8.json) · 结论：diagnosis, recommendation:4
  卡片版本：`8b0f7cc40d821777a77dc3bf68c6739f335039023414e9bcb04404d5b4ac02e8`
- [case-4f7163b95249e9ede2ca](../../../store/cases/case-4f7163b95249e9ede2ca/8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f`
- [case-590e7a719e7ced6a558d](../../../store/cases/case-590e7a719e7ced6a558d/a06d50e4608fc813ee38b5709db5b02832a251760aec789ba9ab960201db143a.json) · 结论：diagnosis, recommendation:5
  卡片版本：`a06d50e4608fc813ee38b5709db5b02832a251760aec789ba9ab960201db143a`
- [case-9058ac868b6feb3a04e0](../../../store/cases/case-9058ac868b6feb3a04e0/d8e013afe2706da7f1b19c1a0d603c05f971b4ebc0c4542f6fb5e8a956b3ebc4.json) · 结论：diagnosis, recommendation:3
  卡片版本：`d8e013afe2706da7f1b19c1a0d603c05f971b4ebc0c4542f6fb5e8a956b3ebc4`
- [case-9394dee6fa8ae478e54c](../../../store/cases/case-9394dee6fa8ae478e54c/8f48c8a73faee7c349509f2ad5bba1c58becb664c51aa5d0652abab5e9df4995.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`8f48c8a73faee7c349509f2ad5bba1c58becb664c51aa5d0652abab5e9df4995`
- [case-9cfde635e67a08373fe6](../../../store/cases/case-9cfde635e67a08373fe6/2518eb32a760514e0502b0ebe77fc6cbe0a1431c7916a06f5aaf27ba9bf58985.json) · 结论：diagnosis, recommendation:3
  卡片版本：`2518eb32a760514e0502b0ebe77fc6cbe0a1431c7916a06f5aaf27ba9bf58985`
- [case-c09ad7a54d229f947bf8](../../../store/cases/case-c09ad7a54d229f947bf8/a8d734336776915500b514465835732e9ca3d1333b41bf2e3f9e8854f311726e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a8d734336776915500b514465835732e9ca3d1333b41bf2e3f9e8854f311726e`
- [case-cdc57384e71fa7c70345](../../../store/cases/case-cdc57384e71fa7c70345/037233e15fe0fb44c8cc98e82060508d223a5a4eed01a1c90f1e7f451bdb00c7.json) · 结论：diagnosis, recommendation:1
  卡片版本：`037233e15fe0fb44c8cc98e82060508d223a5a4eed01a1c90f1e7f451bdb00c7`
- [case-d827908975df4e90ae2b](../../../store/cases/case-d827908975df4e90ae2b/3a1473debde2f4a16a58728c1585a9683b0c44be2bd9aaf8fdaf26b2db0fb492.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`3a1473debde2f4a16a58728c1585a9683b0c44be2bd9aaf8fdaf26b2db0fb492`
