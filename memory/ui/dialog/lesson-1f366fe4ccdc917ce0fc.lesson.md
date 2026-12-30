# 源弹窗按它实际加载的布局 XML、函数全文或依赖库模板逐控件还原并接通配置回调，不以行为代码、相邻弹窗外壳、通用确认弹窗或现成文案代替

ID：`lesson-1f366fe4ccdc917ce0fc` · 版本：16

[本主题](index.md)

## 何时使用

界面转换与接线阶段，为源端弹窗编写或补建 ArkUI 弹窗内容（包括解接线标记时顺带新建弹窗、补齐流程闭环时新建弹窗、考虑复用通用弹窗）时；用自绘弹层替代源端第三方 SDK 或 Helper 弹窗（隐私概要、协议弹窗），确定其内容分区、文案与操作区并接线交互回调时（含收口时重写弹窗正文或操作区）；规格提取阶段为这类库弹窗写验收条目与导航表时；无自定义布局的 AlertDialog.Builder 系统对话框不在此列

## 适用情境

源弹窗由 ViewBinding/inflate 或工具类加载独立布局（DialogXxxBinding.inflate、R.layout.xxx），含标题、关闭图标、专用图标、说明文字、输入框、单个或多个按钮及容器级 margin；目标工程已有“标题 + 确定/取消”的通用确认弹窗或相邻弹窗写法可参照，或只拿到“展示、复制、关闭”一类功能描述。也包括源确认区是带形状背景、可点击的复合容器（勾选控件＋主文案＋小字号次文案），目标准备复用只收单个文字 label 的主题按钮 builder，或用一个共享弹窗组件承载普通、严格等多个变体。也包括源页通过 PrivacyDialogHelper.showXxx(PrivacyConfig{…}) 一类库调用弹出隐私概要：标题、权限说明条目与图标、勾选两态图、链接色、服务协议与隐私政策链接回调、拒绝回调都在配置对象里，弹窗布局不在页面 XML，页面规格与合成快照没有弹窗节点；依赖库坐标可能只写在 app/build.gradle，工程源码只有 import 与调用，生成期没有实机截图；参考规格可能只在页面结构描述里提到“协议链接”，验收条目没有对应项；目标 WebView 页已存在，协议 URL 提供者可能由后续切片负责。 前提是源弹窗有自己的布局、模板或配置对象；源端只是用 AlertDialog.Builder 设标题、正文和按钮、没有 setView 或自定义布局的系统对话框时，不在本条范围，目标用系统弹窗或通用确认弹窗按按钮角色映射即可，不为此改写成自绘浮层。 也包括写者已读到源弹窗的结果承载控件（命中页列表及其点击跳页、搜索中与无结果状态）或聚合偏好面板的控件全集，却以“保持最小”“避免新增字符串”或依赖的引擎暂为占位为由，只写命中计数、只接其中一个已有子对话框，回执把该入口记为已接线。 也包括应用自带、与平台同名的时间选择弹窗（自有 TimePickerDialog 加放射式钟面：12 小时制初始为小时盘、AM/PM 圆钮、点分钟标题切换分钟盘），目标有同名的 TimePicker 滚轮组件。 也包括依赖库经 Builder 弹出的日期、时间选择器（MaterialDatePicker、MaterialTimePicker），应用里没有它的布局文件，规格只写成时间或日期选择弹窗、或点名系统选择器。

## 原因

只读调用代码、功能描述或 toast 文案会漏掉布局里的控件：关闭图标被写成“取消”按钮、单按钮变双按钮、标题与图标缺失、hint 取自 toast；截断的 grep/head 读不到函数结尾的失败分支，会把“源端无提示”当成事实。通用确认弹窗缺任何一项都不等价，却常被注成“视觉由通用弹窗承载”后解除标记。另一应用里编排者写客服弹窗前只做了一次关键字搜索，输出被截断只见无关路径，便按功能自拟通用弹层：标题文案不同，缺专用图标、右上关闭与说明文字，多出整宽关闭按钮；工程 skill 已写明弹窗外观要取自布局抽取结果而非记忆。另一应用中，启动页隐私弹窗的实现者只读到 Activity 对 DialogHelper 的一行调用，没打开 helper 与它加载的布局，就断定源端没有拒绝路径，写成单按钮通用弹窗，缺了承诺卡片、权限图标与“不同意 → 二次确认 → 退出”；图标资源其实已迁移，只是没有引用。即使读全了布局，实现时把可点击的复合容器换成只收一个 label 的通用按钮，也会丢掉勾选控件与次行文案；共享组件承载多个变体时，只给带显式勾选状态的变体画勾选控件，其他变体同样缺件，而保留下来的延时等行为说明原结构曾被读到。配置对象驱动的库弹窗没有可读的布局文件，只按页面布局或“最小契约”收尾，会丢掉结构、按钮语义与链接跳转。反方向同样偏离：配置字段描述的是模板的输入，不是版面；把权限条目数组直接展开成独立摘要分区、保留占位的等宽双按钮并自拟按钮文案，会与依赖库模板实际的分区、文内协议链接和勾选确认式主操作不符。按“原文”重写正文时只对照文案、不对照回调，还会把尚未实现的协议入口一并删掉。

## 做法

1. 从调用代码定位实际加载的布局（XxxBinding.inflate → xxx.xml、setContentView/inflate 的 R.layout 名，或弹窗工具函数里的布局名），读完该 XML 与弹窗函数全文（被截断就继续读），工程提供弹窗 probe 时用其控件清单，再写。
2. 按源布局逐控件核对：标题文案、图标、正文与说明、按钮数量与文案、关闭控件类型与位置、遮罩点击行为，hint 取 android:hint；每个容器自身的 layout_margin/padding 与子控件属性分开检查。
3. 通用弹窗缺少任一项时不作为等价实现；公共组件不在写权限内时，在页面内用条件浮层复刻，确实做不到就登记未决项并写明缺口。以“保持最小”“避免新增字符串”、依赖的引擎或文本层暂为占位为由裁掉结果列表、点击跳转、状态分支或聚合面板的子项，同样不算等价：源字符串已转换成资源就直接引用，结果区与跳转按源接好，占位登记里写明当前结果为何为空；聚合面板关闭时按设置变化触发的效果（如重开文档重排）随面板一起接上；只接了部分子项时把未接控件登记为缺口，回执不把该入口记为已完成。 目标有与源端控件同名或同用途的系统组件时（源端自有控件，以及依赖库经 Builder 弹出、应用里没有布局文件的选择器都算），按源控件的可见部件、盘面、初始状态、输入方式与切换监听核对，形态或交互不同就不算等价实现、改自定义弹窗：如 MaterialTimePicker 有时钟盘和键盘输入两态、用切换按钮来回切，未设 inputMode 时默认先显示时钟盘（material 1.8.0 起 Builder 设了 TimeFormat.CLOCK_24H 时默认先显示键盘输入，1.14.0 起可用高度不足 320dp 时也是），ArkUI TimePicker/TimePickerDialog 是滚轮；MaterialDatePicker 带标题、所选日期抬头和文本输入切换，CalendarPickerDialog 没有标题与键盘输入入口。 依赖库选择器带输入框时，越界、清空与点确定的处理也是要复刻的行为，按应用实际依赖版本的库取：material 1.14.0 的 MaterialTimePicker 键盘输入超范围时框内报错并换成范围提示、点确定震动且不关闭、清空按 0；1.5.0、1.13.0 用 MaxInputValidator 过滤掉超过上限的输入。自建时不静默丢弃越界值后按上一个合法值提交；库行为取不到时至少让越界输入显示错误并拒绝确定，并登记为未核项。
4. 源确认区是可点击的复合容器（勾选或图标与多行文本）时整体转成复合按钮，如 Button() { Column() { Row() { 勾选, 主文案 } 次文案 } }，点击挂在整体上；不要用只收单个 label 的通用按钮 builder 代替。共享弹窗承载多个变体时，每个变体分别对照自己的布局，不因只有某个变体有显式勾选状态就推断其他变体没有勾选控件；保留延时等行为时，同时核对它依附的视觉元素。
5. 源弹窗由 Helper 或配置对象生成时，把配置字段与回调逐项列成清单（标题、说明条目、勾选控件及两态图、链接色与协议链接、同意与拒绝分支），按字段表达的语义落实：勾选两态图对应协议确认状态，链接回调与链接色对应可点击的服务/隐私协议文本，每个回调绑定到控件 onClick 与路由。重写正文或操作区前先与目标 onClick 逐项对账，替换文案时不删除仍未实现的入口；目标页已存在而 URL 提供者在后续切片时，仍绑定点击并留下指向负责切片的前向引用，不把链接降级为只改字色的静态文字。
6. 配置字段不等于版面：库渲染弹窗的分区、文案与操作区以依赖库为准，从 build.gradle 定位库坐标，解包其 AAR 的 res/layout 与 values/strings，或取实机截图，再按其结构实现。暂时取不到时，不把条目数组等数据直接展开成独立分区、不自拟按钮文案、不自定简化形态，把未核的文案与面板几何列为待截图或真机核对的差异写进报告，不标为“Android 原文”。规格提取阶段为会弹出库弹窗的页面补一节弹层结构：源调用锚点、全部配置字段、“布局由依赖库提供”及结构基准来源，每个交互回调写成验收条目并在导航表登记去向页（如各协议链接 → WebView 页）；上下文压缩后再写这类 UI 先重开对应源码片段。

来源支持：22 张卡 · 已知 12 次迁移（部分未记录） · 已知 12 个应用（部分未记录）

## 来源（按需复核）

- [case-141f3a893612e2454400](../../../store/cases/case-141f3a893612e2454400/396bfec5183909985de3c95df46435c55e171978501b6b461789cea8eec95599.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`396bfec5183909985de3c95df46435c55e171978501b6b461789cea8eec95599`
- [case-1f107c5992d58b6efb4a](../../../store/cases/case-1f107c5992d58b6efb4a/d660500b37882fc3453e127921975b97636206ac29ffebd57c0bf2ec32d4e1b1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d660500b37882fc3453e127921975b97636206ac29ffebd57c0bf2ec32d4e1b1`
- [case-25eda5cb37177902877b](../../../store/cases/case-25eda5cb37177902877b/9710bf1e58a428e53cb16411843c300d498300abc09359d15676509951bf994c.json) · 结论：recommendation:4
  卡片版本：`9710bf1e58a428e53cb16411843c300d498300abc09359d15676509951bf994c`
- [case-2bf39e3fe40a3c3fc4fc](../../../store/cases/case-2bf39e3fe40a3c3fc4fc/a10952e32815b9b6ebc6858ecd72166d50ac1d369b15d23cae8332524f2a744a.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`a10952e32815b9b6ebc6858ecd72166d50ac1d369b15d23cae8332524f2a744a`
- [case-33e573eb45a893e750aa](../../../store/cases/case-33e573eb45a893e750aa/bafb1d7d9243e34613eed1a6ac4dfc4cd00cfa383042b77cb46b413c5e61a99b.json) · 结论：diagnosis, recommendation:1
  卡片版本：`bafb1d7d9243e34613eed1a6ac4dfc4cd00cfa383042b77cb46b413c5e61a99b`
- [case-3c0f4820c78f8ffd4da0](../../../store/cases/case-3c0f4820c78f8ffd4da0/d86f53bd361332cd9441c99671759f426147bb4e9f1326697c20fac86bd9e6d9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d86f53bd361332cd9441c99671759f426147bb4e9f1326697c20fac86bd9e6d9`
- [case-5527cd2351af0799ed4b](../../../store/cases/case-5527cd2351af0799ed4b/0f53c56f995a6df6ee73d8f0768f65019afbb68d1c4f0f48d02e6acba6d69488.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0f53c56f995a6df6ee73d8f0768f65019afbb68d1c4f0f48d02e6acba6d69488`
- [case-614499de7942f7f8a1dd](../../../store/cases/case-614499de7942f7f8a1dd/cc907aa2363e48d52dd7c7241c9d8653820062fc61cab9d834455a1a07fa1da7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cc907aa2363e48d52dd7c7241c9d8653820062fc61cab9d834455a1a07fa1da7`
- [case-630eaafbf9b1994f82c1](../../../store/cases/case-630eaafbf9b1994f82c1/f09580b6bede19fc0c2c9f5743285a45426a2c60c9c1481bf9737b8a9896cf31.json) · 结论：diagnosis, recommendation:1
  卡片版本：`f09580b6bede19fc0c2c9f5743285a45426a2c60c9c1481bf9737b8a9896cf31`
- [case-657863004453c2aeb842](../../../store/cases/case-657863004453c2aeb842/812d442e355fb77ec4651a1d53060e9e4bed72c4095ae06893fda96c58ab684b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`812d442e355fb77ec4651a1d53060e9e4bed72c4095ae06893fda96c58ab684b`
- [case-7b70559b51241bd8bf60](../../../store/cases/case-7b70559b51241bd8bf60/6a20a5692a28f3668bd60cc5b9cc351a2beede36db9d608cb85e3c1b813b292f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`6a20a5692a28f3668bd60cc5b9cc351a2beede36db9d608cb85e3c1b813b292f`
- [case-89e7732b8a374944c6b2](../../../store/cases/case-89e7732b8a374944c6b2/77b7b178dfe59c12f98ad20677d061f7555bf1c3cd8312ebe7501597bcfdbeb7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`77b7b178dfe59c12f98ad20677d061f7555bf1c3cd8312ebe7501597bcfdbeb7`
- [case-91f8e7d157380a2457fa](../../../store/cases/case-91f8e7d157380a2457fa/a4253b061657442aa62e37d0add73cf9c1878bbe17dc74f0cca45287f3213b4e.json) · 结论：recommendation:2
  卡片版本：`a4253b061657442aa62e37d0add73cf9c1878bbe17dc74f0cca45287f3213b4e`
- [case-9714f0bc8ce70721ee6b](../../../store/cases/case-9714f0bc8ce70721ee6b/876dbcf146d6a927e185f766b31b2ea1ae4f2fd3e92a0524993f8a82b7ec3500.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`876dbcf146d6a927e185f766b31b2ea1ae4f2fd3e92a0524993f8a82b7ec3500`
- [case-9f9881c4a9db00d14d07](../../../store/cases/case-9f9881c4a9db00d14d07/c1068c4c6060f86953b2d095a58bf35f6f96746ff27993d89da5182e2a333ffa.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c1068c4c6060f86953b2d095a58bf35f6f96746ff27993d89da5182e2a333ffa`
- [case-a3404675917f8a352eb9](../../../store/cases/case-a3404675917f8a352eb9/25b361286f937e93067bef605294dfc9a65bf96385c5137a3a0daefb2ba354f0.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`25b361286f937e93067bef605294dfc9a65bf96385c5137a3a0daefb2ba354f0`
- [case-ae1e7b09c5cfe5214cd2](../../../store/cases/case-ae1e7b09c5cfe5214cd2/ab3c7046c49ce7d5994adaf15853db424509af664c8d333be9fbd6c1460079f9.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ab3c7046c49ce7d5994adaf15853db424509af664c8d333be9fbd6c1460079f9`
- [case-b2c7b25e7fdfde0c6ec1](../../../store/cases/case-b2c7b25e7fdfde0c6ec1/61c3a5113665decc52dd4b7870a813f19a8d2ad645e04022deb76cf8b6fbdb22.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`61c3a5113665decc52dd4b7870a813f19a8d2ad645e04022deb76cf8b6fbdb22`
- [case-bebaba79e02c02cca6a1](../../../store/cases/case-bebaba79e02c02cca6a1/1a9f450ef3a54eca2443fdb557ff92747de81a6b83bc531e5d1dbe281a9378dd.json) · 结论：diagnosis, recommendation:1
  卡片版本：`1a9f450ef3a54eca2443fdb557ff92747de81a6b83bc531e5d1dbe281a9378dd`
- [case-d02d627509cb8fdb7ed3](../../../store/cases/case-d02d627509cb8fdb7ed3/c22a3ef7290014a09a5e1133b04a25a795d653cc110367dce8b1be5e843a7d87.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c22a3ef7290014a09a5e1133b04a25a795d653cc110367dce8b1be5e843a7d87`
- [case-d5caf639de4ba1e70e28](../../../store/cases/case-d5caf639de4ba1e70e28/42f9b8e4958dddfdb5806a921328e46d8dbbffe70f3578607d5f056070223398.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`42f9b8e4958dddfdb5806a921328e46d8dbbffe70f3578607d5f056070223398`
- [case-f62209d059dec8e6aca4](../../../store/cases/case-f62209d059dec8e6aca4/31aa7b709202404a552296aa20fb465c74a3ebcd2c6d68b295a4f9168997ddc7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`31aa7b709202404a552296aa20fb465c74a3ebcd2c6d68b295a4f9168997ddc7`
