# 源控件只构造或由宿主后续刷新显隐时，按实际父链与各调用阶段渲染

ID：`lesson-c6282c0cd22bc6d9f8cb` · 版本：10

[本主题](index.md)

## 何时使用

源 XML 或封装有初始显隐，合成视图树列出节点却遗漏 visibility，或源只更新隐藏父容器里的文字和按钮、目标却把整个容器常驻。共享行被 beforeBind 或 afterBind 覆写、子组件初始化会上报显隐、目标只凭截图或监听推断入口时也适用。 同一 View 子类在一层只 new/addView、另一层才走绑定或绘制方法，而目标用一个数据值无条件隐藏两层时也适用。

## 适用情境

用于页面、共享行和工具栏的真实可见、占位、动作和位置。涵盖互斥及独立数据区、统计附属卡、相邻绘制区和列表空态，以及有锚定空槽的居中工具栏。

## 例外与边界

- 批准变更按批准分支实施，实际视觉、占位和点击等效时沿用。
- 源明确定义数据非空是开关时使用该数据谓词。要求保留占位时维持原测量。
- 提示归属仍无法确认时，落实明确要求的元素并登记文案位置缺口。

## 原因

节点出现于结构树或已注册点击，只说明它存在。实际可见需要自身及祖先有效可见，子项改字或切显隐不会揭开父容器。把独立启用状态并入显隐，也会导致重复标题、不可见热区或错误可用入口。 构造和后续刷新各有自己的状态写入，仅用刷新入参会吞掉可见底板。

## 做法

1. 从生效 XML 与构造器读本节点及祖先的初始 visibility，再按每处 addView 后实际经过的初始化、刷新方法和宿主覆写列出最终显隐。只构造的实例若可见、刷新方法才把某个值设成 INVISIBLE，就给共享槽独立传构造或刷新阶段，按阶段绑定构造态图文及后续可见性，同一数据值可落到不同显示。
2. 截图缺节点但源有绑定时按同一渠道、会话、主题配置和开关对照，未定变体保留源分支并在验收登记。只有共享方法、SDK import 或孤立处理器的入口在规格记本页无触发并移除误接，实际调用页保留能力。
3. 无需常驻初始化、装载或上报的 GONE 槽可条件省略或用 `Visibility.None`，父槽为 GONE 时连同子节点热区一起消失。仍需构建上报的槽保留构建，宿主以高度 0 加 clip 隐藏并关闭隐藏层操作，收到有效状态后恢复布局和操作。INVISIBLE 用 `Visibility.Hidden` 保留原测量、边距及居中空槽。
4. 同一状态按源更新共享槽显隐、图文和动作，独立的时长与播放进度用各自谓词。已赋值的按钮标签在 build 读取并按原锚点绘制，相邻标题栏标签按有效字号和深浅资源写入。槽保持可见而需禁用时同步图文色，整钮用 `enabled(false)`，部分槽按实际热区解除回调。
5. 宿主在 beforeBind 或 afterBind 仅改显隐时，把同一谓词作为共享槽实参，默认保持其他消费者行为。换整套 configure 时用同一描述符传图标、文案／无障碍标签及点击。缺共享实参就加入口并接到实际消费者，暂不能接通时登记具体接口并标未完成。 只构造的调用传构造态，旧刷新调用沿原默认；共享槽暂不能改时用能保留构造态的独立底层渲染，无法接通时登记缺口。
6. 渠道、会话、会员或配置为开关时直连真实来源，按源区分各列表的空判定。附属卡按实际来源和可用条件接字段与动作，如公历、农历、宜忌，放到原相邻网格之前或之后。
7. 画布只赋提示字段时追真正的绘制调用和兄弟节点的空态，边框、图例和提示分别留在实际绘制节点，移除画布中误加的提示。只在其所属列表为空时显示原提示。实际可达 tab、控件和区块写入验收，修复范围外保留有效分支。

## 可选检查

- 按本次改动切换开关、离线、恢复及有无数据，核原容器顺序、占位、间距、图文与点击。隐藏侧无点击，有居中锚时位置正确。
- 分别令图表和相邻列表为空，核提示归属。合成树里曾误加的标题或按钮按各页状态检查其父容器和独立可达性。
- 分别对只构造与刚刷新的实例代入同一空值，核构造底板、空文本及刷新态的占位。

来源支持：15 张卡 · 8 次迁移 · 8 个应用

## 来源（按需复核）

- [case-07655e78d2a5ab769146](../../../store/cases/case-07655e78d2a5ab769146/abd71acc4b5a73c206e8a4f93e18a878cb83cb6a9531a303afdac6bceea12b2c.json) · 结论：diagnosis, recommendation:3
  卡片版本：`abd71acc4b5a73c206e8a4f93e18a878cb83cb6a9531a303afdac6bceea12b2c`
- [case-1320d29332e802ec2cce](../../../store/cases/case-1320d29332e802ec2cce/278e56b306fd212be8ad18ce632df9d007368ebb268c613d0ffd8ebf7112e605.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`278e56b306fd212be8ad18ce632df9d007368ebb268c613d0ffd8ebf7112e605`
- [case-3eb3514a903386524e37](../../../store/cases/case-3eb3514a903386524e37/1236f09edef125248d0e00d310ba34a2b80cc47b92e7ad721d0a7a13a4f89aa6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`1236f09edef125248d0e00d310ba34a2b80cc47b92e7ad721d0a7a13a4f89aa6`
- [case-47b9e1107e4e4ecd40bd](../../../store/cases/case-47b9e1107e4e4ecd40bd/87b0c345ca3fa21bf70b01c74e3a2714a0880c4a2e5531942fe4d81a24d85b98.json) · 结论：diagnosis, recommendation:3, recommendation:6
  卡片版本：`87b0c345ca3fa21bf70b01c74e3a2714a0880c4a2e5531942fe4d81a24d85b98`
- [case-55bbad53c11b2d1b95e6](../../../store/cases/case-55bbad53c11b2d1b95e6/0fc10fb1ff61028dc2a64bc1cea2a5a75c8437eb92967ddc5ada779fa4b263c7.json) · 结论：diagnosis, recommendation:2
  卡片版本：`0fc10fb1ff61028dc2a64bc1cea2a5a75c8437eb92967ddc5ada779fa4b263c7`
- [case-590e7a719e7ced6a558d](../../../store/cases/case-590e7a719e7ced6a558d/a06d50e4608fc813ee38b5709db5b02832a251760aec789ba9ab960201db143a.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`a06d50e4608fc813ee38b5709db5b02832a251760aec789ba9ab960201db143a`
- [case-5b1c11815476c648a9dc](../../../store/cases/case-5b1c11815476c648a9dc/92beb152d27b49d2a0ff5099af02806a8dd65402fb1e8539656c9492ad7304d3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`92beb152d27b49d2a0ff5099af02806a8dd65402fb1e8539656c9492ad7304d3`
- [case-5b7b00a1deb25ed0b8d3](../../../store/cases/case-5b7b00a1deb25ed0b8d3/919bf87f71df8c5347bde16fb06fa3396a51d284ab648ce5d123265dfbf05b5e.json) · 结论：diagnosis, recommendation:1
  卡片版本：`919bf87f71df8c5347bde16fb06fa3396a51d284ab648ce5d123265dfbf05b5e`
- [case-5e406619f9f3d3f028c6](../../../store/cases/case-5e406619f9f3d3f028c6/ec7b1c5842776bc1c8fdcffb526b3bd98f868110250f7b3dfe7fe66274f94c7f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`ec7b1c5842776bc1c8fdcffb526b3bd98f868110250f7b3dfe7fe66274f94c7f`
- [case-9ccc879e5d89039f29f4](../../../store/cases/case-9ccc879e5d89039f29f4/ba463f985e72325b65841bef5c26d654c423dfa850c0fa3755446f132dc44fed.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`ba463f985e72325b65841bef5c26d654c423dfa850c0fa3755446f132dc44fed`
- [case-a348083ad18c6f87030f](../../../store/cases/case-a348083ad18c6f87030f/ff4ca14c213bc58cab29a246315afb07ff950c3ead8d54b4816a9b98629adda5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ff4ca14c213bc58cab29a246315afb07ff950c3ead8d54b4816a9b98629adda5`
- [case-a754a952e8280c8d915a](../../../store/cases/case-a754a952e8280c8d915a/418e872f46863ad64f19e418dd76975b636a4d07d194ab477473ae2a6fd62cab.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`418e872f46863ad64f19e418dd76975b636a4d07d194ab477473ae2a6fd62cab`
- [case-be590c45de6e4195a7aa](../../../store/cases/case-be590c45de6e4195a7aa/8bd4ff591319a27aad91736ee43fe1cde1fd581f63d209f68e730ac2f406e5bb.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`8bd4ff591319a27aad91736ee43fe1cde1fd581f63d209f68e730ac2f406e5bb`
- [case-d827908975df4e90ae2b](../../../store/cases/case-d827908975df4e90ae2b/3a1473debde2f4a16a58728c1585a9683b0c44be2bd9aaf8fdaf26b2db0fb492.json) · 结论：diagnosis, recommendation:3
  卡片版本：`3a1473debde2f4a16a58728c1585a9683b0c44be2bd9aaf8fdaf26b2db0fb492`
- [case-e364fc4ed310fa72992c](../../../store/cases/case-e364fc4ed310fa72992c/2b4a4e92f4bcdcd4672326d483f8ad02c9f7ab2e80432ffdf3280f4ed19f2cbb.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`2b4a4e92f4bcdcd4672326d483f8ad02c9f7ab2e80432ffdf3280f4ed19f2cbb`
