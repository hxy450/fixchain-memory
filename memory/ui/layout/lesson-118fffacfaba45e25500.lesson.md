# 源弹层只传模板配置或条目在运行时构造时，按实际装载的结构、内容和动作重建

ID：`lesson-118fffacfaba45e25500` · 版本：11

[本主题](index.md)

## 何时使用

Android 调用 Helper 或 Builder 时只传标题、条目、图标和回调，页面 XML 或合成快照里没有展开弹层，目标规格或实现却按配置项画固定分区、自拟文案或沿用通用双按钮。源普通项的 XML 只有宿主、Holder 在运行时 addView，目标给各类型套同一背景时也适用。

## 适用情境

用于编写 Activity、Fragment 弹层或动态条目结构的规格和 ArkUI 界面，兼及共享组件、日期格、分页和自绘 View。实际构建变体、生效主题、所选模板和运行绑定决定显示结构，配置里的回调给出操作入口。

## 例外与边界

- 源确为纯文字、结构替换已经批准或目标已等效时沿用。预览和运行条目不同时采用实际运行条目。
- 源确有背景、渐变、遮罩或动态绘制时按实际边界和状态绑定。外部模板或匹配的运行截图仍不足以确定宿主、位置、面板尺寸或文案时，在规格、验收和交付中标清未验证项，继续实现配置已经明确的内容和操作。
- 共享组件清单缺实际布局或对应实现时登记缺的锚点及未完成项。经批准的预览或占位按批准范围交付。

## 原因

页面 XML 只描述它装载的树，弹层模板和条目绑定可以另建子树并决定如何使用配置值。把每个配置字段直接画成一块会多出源首屏没有的分区，也容易丢正文、勾选、链接和主次操作。给动态条目共用其他类型的背景会改变轮廓和点击槽。

## 做法

1. 看到 Helper、Builder、配置回调、动态 addView 或共享布局锚点时，读实际调用和生效定义，记录规格所需的渲染方、配置项、运行结构与状态，动态条目按 viewType 记录根、绑定与热区，已有等效框架组件沿用实际调用，截断补读、缺锚登记。调用方 XML 或占位未展开库弹层时，从构建文件定位当前变体解析到的依赖版本，沿实际模板分支核 AAR 的布局、字符串和绑定，平台模板则沿框架的实际布局分支，也可用同一模板、主题和配置的 Android 运行截图确定可见结构。
2. 沿 `tools:listitem`、RecyclerView 类型注册或 ViewPager 子 Fragment 读实际 Holder 的 inflate、程序建根、创建和绑定，为各类型把运行布局加入 `recycler_item_layouts` 或 `layout_sources`。还原图表与列表的默认项、模板、滚动方向、绘制数据、行图、文本、尾列和事件。
3. 从实际 XML、style、主题、父约束及运行覆盖取固定尺寸、最小宽度、间距、角标、圆角和分隔线。日期格按默认、选中、今天、周末给 @Builder 传各自图文与浅深资源，动态 CardView 取有效 `cardCornerRadius` 和 `setRadius`，底色、描边、圆角和特定形状按实际类型或 Builder 实例落在原绘制层。
4. 自绘层按执行的初始化和绘制保留静态图形、文字锚点及样式，停用的绑定沿静态分支。实际绘线按源数值域、测量、绘制和点击还原首列、总槽、空项与热区。
5. 底图和透明滚动层共存时在 Stack 先声明底图，再声明滚动层，保留卡片本身的底色。源滚动层透明时 API 9 起可用 `backgroundColor(Color.Transparent)`，低于 API 9 时去掉目标给该层设的实色背景。
6. 源 gone 省略节点与槽位，invisible 保持原测量和边距，可用 `visibility(Visibility.Hidden)`。按源保留可点盒宽高、内距、事件和图的大小、位置与缩放，独立矢量用 SVG 等有效资源，自绘返回入口用同源正式媒体和源标题样式，缺图登记槽和状态。
7. 源纵向顺排时用 Column 保持前后、顶部留白与 API 8 起的 `justifyContent(FlexAlign.Start)`，将内容定高与可用余量分层，一侧 margin 挂原侧，均等相邻间距且分布方式兼容时用 `Row({ space: gap })`。文案或说明页用原语言资源保留分行、插图和标题条背景。
8. 主弹窗及后续确认按实际装载的 inflate、Binding、适配器或已核实的模板还原标题、文案、分区、说明行及图标、滚动、几何、遮罩与主次操作，渐变和圆角按实际配置绑定。只有配置时按已确认的槽位放内容，把勾选初值和两态图接到实际状态，各协议文字接自己的回调并用资源承载已给的链接色，日夜同值时保留原值、分主题取色时保留两个值，同意、拒绝及确认或退出按原回调，说明条目的位置、按钮文字和面板几何仍未知时逐项标为未验证。

## 可选检查

- 自己写脚本对照本次运行布局引用、显隐、固定尺寸、边距和分层，只看差异。日期格、自绘网格、固定热区和图表模式核对应状态。
- 按共享组件表核真实渲染调用，区分普通动态根与有专用背景的类型。弹层用匹配的运行基线核内容分区、文案、两态图、链接位置、主次操作及面板结构，按各自缺口登记未核几何和未接动作。

来源支持：18 张卡 · 8 次迁移 · 8 个应用

## 来源（按需复核）

- [case-04bf2dcacf8602ede15e](../../../store/cases/case-04bf2dcacf8602ede15e/95388b5ab0f358b54e3e053c35b894dc84c7381770953fd5dbb5bf134d06c234.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`95388b5ab0f358b54e3e053c35b894dc84c7381770953fd5dbb5bf134d06c234`
- [case-2906493a39c662495a11](../../../store/cases/case-2906493a39c662495a11/5503aea0839a4e315ea963b02fa35fa9972a6a153c491c611c21b9a9e339c608.json) · 结论：diagnosis, recommendation:3
  卡片版本：`5503aea0839a4e315ea963b02fa35fa9972a6a153c491c611c21b9a9e339c608`
- [case-3eb3514a903386524e37](../../../store/cases/case-3eb3514a903386524e37/1236f09edef125248d0e00d310ba34a2b80cc47b92e7ad721d0a7a13a4f89aa6.json) · 结论：diagnosis, recommendation:3
  卡片版本：`1236f09edef125248d0e00d310ba34a2b80cc47b92e7ad721d0a7a13a4f89aa6`
- [case-436d1b16d79796c667d6](../../../store/cases/case-436d1b16d79796c667d6/fc0a6307eebf5b3bce1a7c1f60a97bf1685ed3251e7fcbb0728afeab5ff1ac70.json) · 结论：diagnosis, recommendation:4
  卡片版本：`fc0a6307eebf5b3bce1a7c1f60a97bf1685ed3251e7fcbb0728afeab5ff1ac70`
- [case-5b1b0e2ce03be0dc6d37](../../../store/cases/case-5b1b0e2ce03be0dc6d37/c2112b78bf1d0d405234089df63fe6c8009042f68c7baccf3b7dfbd9a1685e48.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`c2112b78bf1d0d405234089df63fe6c8009042f68c7baccf3b7dfbd9a1685e48`
- [case-5b1c11815476c648a9dc](../../../store/cases/case-5b1c11815476c648a9dc/92beb152d27b49d2a0ff5099af02806a8dd65402fb1e8539656c9492ad7304d3.json) · 结论：diagnosis, recommendation:4
  卡片版本：`92beb152d27b49d2a0ff5099af02806a8dd65402fb1e8539656c9492ad7304d3`
- [case-5d12548f9d559985c27d](../../../store/cases/case-5d12548f9d559985c27d/608dbd2b1d6e008fc1af336ba33a164d3fc8a14bc9efa8aaf99219ea3d4be3a0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`608dbd2b1d6e008fc1af336ba33a164d3fc8a14bc9efa8aaf99219ea3d4be3a0`
- [case-639b36918b1cd5c1bbe8](../../../store/cases/case-639b36918b1cd5c1bbe8/850e7b3c43e0bb91a6f7f25a1271120775093e04c52c24d414078253d5c56084.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`850e7b3c43e0bb91a6f7f25a1271120775093e04c52c24d414078253d5c56084`
- [case-6597b7f7858db941262c](../../../store/cases/case-6597b7f7858db941262c/5df98131b17c6e84b2f61d4e454c9248bb40405f74bd41c3851a51f49d4e9697.json) · 结论：diagnosis, recommendation:5
  卡片版本：`5df98131b17c6e84b2f61d4e454c9248bb40405f74bd41c3851a51f49d4e9697`
- [case-7d027e7b2cd42e741308](../../../store/cases/case-7d027e7b2cd42e741308/a0808689930d5749846a364a828bc8beb982939ff21b60369478a4af33e4b92d.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`a0808689930d5749846a364a828bc8beb982939ff21b60369478a4af33e4b92d`
- [case-8f39b7ae0d79870e9ad8](../../../store/cases/case-8f39b7ae0d79870e9ad8/cb165d6fc39da34c7a33d30e6d83f6aa6197076bd980760ae392c24343c5b8a6.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`cb165d6fc39da34c7a33d30e6d83f6aa6197076bd980760ae392c24343c5b8a6`
- [case-9714f0bc8ce70721ee6b](../../../store/cases/case-9714f0bc8ce70721ee6b/904b1c0e79b747236aa970f4432e438efba4c53086442809077d6bfb09bac6ff.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`904b1c0e79b747236aa970f4432e438efba4c53086442809077d6bfb09bac6ff`
- [case-b2c7b25e7fdfde0c6ec1](../../../store/cases/case-b2c7b25e7fdfde0c6ec1/54fdf7375c7df149cf80bacb158a266cee12c29172076257f335c61a1270bc70.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`54fdf7375c7df149cf80bacb158a266cee12c29172076257f335c61a1270bc70`
- [case-bd76c218ac0773e443e3](../../../store/cases/case-bd76c218ac0773e443e3/e2da61f6059badfaf173eab73983fdf4e3ad82215573fad87116e60e2727ca7e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e2da61f6059badfaf173eab73983fdf4e3ad82215573fad87116e60e2727ca7e`
- [case-cdc57384e71fa7c70345](../../../store/cases/case-cdc57384e71fa7c70345/037233e15fe0fb44c8cc98e82060508d223a5a4eed01a1c90f1e7f451bdb00c7.json) · 结论：diagnosis, recommendation:2
  卡片版本：`037233e15fe0fb44c8cc98e82060508d223a5a4eed01a1c90f1e7f451bdb00c7`
- [case-d64f11b7100c739bb292](../../../store/cases/case-d64f11b7100c739bb292/be2c9959146eee51aa722f1754c173ce460687aa56d650c3139f81e3ae512cef.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`be2c9959146eee51aa722f1754c173ce460687aa56d650c3139f81e3ae512cef`
- [case-f62209d059dec8e6aca4](../../../store/cases/case-f62209d059dec8e6aca4/1a18e9b5dfbae66db4693b94563e6ad2a12b31a37a4e5e77f33b0299d6effed1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`1a18e9b5dfbae66db4693b94563e6ad2a12b31a37a4e5e77f33b0299d6effed1`
- [case-f663597a71756594de10](../../../store/cases/case-f663597a71756594de10/f55846b9625c600c28d1e4a360ffd46f8a3b264fda7e2a9bcc545b99c24fe7ea.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f55846b9625c600c28d1e4a360ffd46f8a3b264fda7e2a9bcc545b99c24fe7ea`
