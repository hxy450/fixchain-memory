# 从卡重新归并的经验（试验，2026-12-07）

这个分支只供阅读，没有进经验库，也没有改 main。

- **做了什么**：几个评测单元实际交给影子的 61 条经验，把它们引用的卡（232 张）用 `skill/` 里的归并 skill 从卡和平台知识重新归并。归并时看不到原经验的任何文字，按「卡是下限、知识是上限、在两者之间举一反三写宽」来写，归并和查知识一步做完。
- **结果**：223 条（新建 160 条，改写库里已有的 63 条）。`lessons/` 里每个文件是影子会看到的样子：经验正文加「已核实的平台事实」。
- **已知问题**（还没处理）：
  - 61 组是并行跑的，各组看不到别组新写的经验，同一张卡在几组里各并了一次，所以有措辞不同的重复（例如两条讲 RTL 逻辑方向的经验），同一条库里经验也有几个改写版本。顺序归并可以避免。
  - 新经验还没按影子的排除标准（通用审查式、没有具体触发的流程类）过一遍，例如引用 19 张卡的「阶段推进与收尾」那条。

下面按原经验分组；原经验链接到 main 上的版本，可以对照看。

### 原经验：[“不确定”“待补资源”“无等价”“延期”“契约未确认”这类占位只登记输入确实缺值的情况：登记前查源码、SDK 与写入时刻](https://github.com/hxy450/fixchain-memory/blob/main/memory/process/task-handoff/lesson-a2f6a4ae9a72be740de6.lesson.md)

原来引用 26 张卡；重新归并出：

- [源全景由快门启停和陀螺验收逐帧时，目标把引导、合成批次、取消和快门状态接成一次会话](lessons/lesson-49afadf5c9c3d4a2849c.md) · 1 张卡 · 新建
- [源端录制选项映射前核全枚举与运行时编码能力，确无对应封装或配置时在建资产前报错](lessons/lesson-938301f1bd3b133b6af4.md) · 2 张卡 · 改写库里的 `938301f1`
- [源照片尺寸偏好有固定字面格式与模式约束时，共用读写编码并在相机会话内按可用尺寸回退](lessons/lesson-06a45f36f67c9bcdb9e2.md) · 1 张卡 · 新建
- [源端会话建表后即确定录像档时，目标同批选当前档并挂齐输入输出再提交](lessons/lesson-1c5ea21b7b8c1c2615bd.md) · 2 张卡 · 改写库里的 `1c5ea21b`
- [源预览读捕获结果或录音振幅时，按会话接入事件或受控采样，让界面读取内存](lessons/lesson-2fd3f5f24a7571d3eded.md) · 2 张卡 · 改写库里的 `2fd3f5f2`
- [源相机设置由模式能力门和 Bundle 快照驱动时，目标用真实条件构造并逐键交付快照](lessons/lesson-5408fe08e006c54b540b.md) · 1 张卡 · 新建
- [源端活行为要跨文件兑现才登记前向占位，接收方必须有实际工件、写权和验收](lessons/lesson-4f81eeea17b94190c2de.md) · 47 张卡 · 改写库里的 `4f81eeea`
- [Compose 显隐、内容尺寸与列表换位显式带动画时，分别驱动容器尺寸、内容过渡和条目位置](lessons/lesson-e5f0b5fba3ad24fa8012.md) · 1 张卡 · 新建
- [Compose 端点渐变按实际色轴长度换算 stop，Mirror 按完整回文周期平移并裁出显示区](lessons/lesson-4ce3a1c186651285f362.md) · 2 张卡 · 改写库里的 `4ce3a1c1`
- [单行 TextView 指定头部或中间省略时用 ellipsisMode，富文本或定制留字按同位置测量截断](lessons/lesson-a184209501ba02cb62e7.md) · 1 张卡 · 改写库里的 `a1842095`
- [源可折叠 Text 按排版溢出显示展开钮时，真实测量并保留裁切、链接、按压与容器色](lessons/lesson-c61ac79c7db81729a544.md) · 2 张卡 · 改写库里的 `c61ac79c`
- [源气泡整体着色或用比例定位箭头时，bindPopup 配置气泡外壳并按实际边长算箭头](lessons/lesson-05dc4eb9548bf3fef6ae.md) · 1 张卡 · 改写库里的 `05dc4eb9`
- [源大顶栏读连续 collapsedFraction 时，用滚动偏移驱动高度与外观，按源滚动消耗处理回拉](lessons/lesson-b15fa6ca5cdcbe305048.md) · 1 张卡 · 新建
- [可折叠头部拆成列表首项和钉顶工具栏时，行高由源内容定，叠层按父坐标与遮挡顺序定位](lessons/lesson-caf9a7a9d468af6f5813.md) · 1 张卡 · 新建
- [NavHost 显式定义进退场和回退转场时，Navigation 协议与两端页面的动画属性一起接入](lessons/lesson-8ec6e08a45b0040c9ef5.md) · 1 张卡 · 新建

### 原经验：[Compose FontWeight 按数值字重写入 ArkUI：SemiBold、Light 等没有同名枚举成员时写 ](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/text/lesson-605038b091e03c26c005.lesson.md)

原来引用 3 张卡；重新归并出：

- [Compose 惰性列表项显式调用 animateItem 时，按稳定键保留插入、移除和位置动画，持久化回推时在回推处过渡](lessons/lesson-6e11c6b798ade201aee4.md) · 1 张卡 · 新建
- [源 SnackbarHost 或全局提示库自带队列时，由唯一宿主排队，按调用分别保留时长、动作、关闭和结果](lessons/lesson-187c725b1bb9d8d1bf4d.md) · 4 张卡 · 改写库里的 `187c725b`
- [Compose Material3 Switch 的 thumbContent 明确提供滑块内容时，自绘同一滑块内的状态内容并保留开关交互](lessons/lesson-b7bcbdc0da15d915703b.md) · 1 张卡 · 新建
- [Compose SwipeToDismissBox 改页内滑删时按方向建锚点，默认阈值按松手速度分支，保留确认与落定动画](lessons/lesson-7f5eba1b969bddfb34dc.md) · 2 张卡 · 改写库里的 `7f5eba1b`
- [Compose clickable、combinedClickable 或可点击 Material3 Card 有按压指示时，ArkUI 自绘点击容器配 pressed 与 normal](lessons/lesson-b9b8afc9323b68f0c2e7.md) · 1 张卡 · 新建
- [源端直接取 navigationBars 的边距分量时，分别迁移导航栏与状态栏，系统导航不占顶边时该项为零](lessons/lesson-26778519e19de9fbee98.md) · 1 张卡 · 新建
- [Compose Text 或 BasicText 未设置行数且默认折行时，ArkUI 行标题保留自动折行，移除新增的单行上限和省略](lessons/lesson-18705cd321678f233188.md) · 2 张卡 · 新建
- [源端明确指定固定字重、目标枚举缺同值或用近邻代替时，直接写数值 fontWeight，SemiBold 用 600、Light 用 300](lessons/lesson-c03c5fe33679351a3d18.md) · 3 张卡 · 新建
- [Material3 大号 FAB 显式引用 LargeIconSize 或图标继承内容色时，分别落地容器、图标尺度和各状态主题色](lessons/lesson-ace09e9773569583fbb6.md) · 1 张卡 · 新建
- [可滑动 LazyRow 或 LazyColumn 被写成静态排布时恢复滚动轴，SpaceEvenly 摘要行保留最小视口宽和恒在槽位](lessons/lesson-9eb9ccf5c8924730c0a4.md) · 1 张卡 · 新建

### 原经验：[由内容定尺寸的父级（列表行、wrap_content 头部、FIT_CONTENT 半模态）里不写 width/heig](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/sizing/lesson-a58ebfe7a4c55b041b14.lesson.md)

原来引用 13 张卡；重新归并出：

- [用实色形状替换带 padding 的 ImageView 前景图时，分开可见尺寸与原布局热区](lessons/lesson-3f1a3b9663f218a109da.md) · 1 张卡 · 新建
- [GridView 或 ListView 默认条目以内容量高时，列宽只约束宽轴，图片固有高参与定行高](lessons/lesson-b349f44bd483f393506c.md) · 1 张卡 · 新建
- [TextView 的 lines 固定行框、maxLines 限制行数时，按实际样式分别映射](lessons/lesson-077267b0b9f63ba96ca2.md) · 1 张卡 · 新建
- [框架 AlertDialog 与 DialogPreference 按实际窗口样式复刻，ListPreference 保留默认取消键](lessons/lesson-9c4de55af3c1ecd8eaa4.md) · 11 张卡 · 改写库里的 `9c4de55a`
- [BottomSheet 源内容只展开到自身高度时，bindSheet 用 FIT_CONTENT 并以宿主落实外壳](lessons/lesson-818525dcdfe05feb12fb.md) · 2 张卡 · 新建
- [源端把叠层钉在父边或依次覆盖时，用父 Stack 对齐、独立锚点与原绘制顺序](lessons/lesson-b024b63d4991779f3ee8.md) · 3 张卡 · 新建
- [ScrollView 或 NestedScrollView 的短内容贴顶时，把 Alignment.Top 写到目标 Scroll](lessons/lesson-4256324efb5660747d20.md) · 1 张卡 · 新建
- [Compose 默认滚动或 View 的 overScrollMode 迁到 ArkUI 时，显式恢复对应边缘反馈](lessons/lesson-ca790b1f49ce32a1145c.md) · 1 张卡 · 新建
- [0dp 加权 ImageView 的槽高可能小于上下内距时，把权重占位与图片绘制分开](lessons/lesson-c74409c97f28828635e2.md) · 1 张卡 · 新建
- [源端按内容定尺寸或装饰不参与测量时，ArkUI 先定内容盒，再让填充层跟随它](lessons/lesson-cb64d5fadaa7e4f86d56.md) · 13 张卡 · 新建

### 原经验：[源端默认起始对齐和贴顶要显式写出：Android 与 Compose 的纵向容器默认贴起始边、Compose Row 默](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/constraints/lesson-08b9064f678f1635e647.lesson.md)

原来引用 14 张卡；重新归并出：

- [Compose Material3 Snackbar 由库定高且保留动作槽时，按实测文字行数与动作排布选高度和内距](lessons/lesson-991e4e6d558863278dc7.md) · 1 张卡 · 新建
- [源 painterResource 使用 vector 固有 dp 尺寸时按 XML 宽高设 Image，SVG 导出数值不再除位图密度](lessons/lesson-5f695c5bebda16a6498a.md) · 1 张卡 · 新建
- [源控件局部属性覆盖 style 时逐项迁有效值，目标资源按实际值选，图标和状态外观随源分支](lessons/lesson-e4e65a99e545871f96ae.md) · 6 张卡 · 改写库里的 `e4e65a99`
- [源线性容器的起始边或顶部约束迁到 Column/Row 时设在直接父级，嵌套列逐层落实，文字对齐留在文字框内](lessons/lesson-3ac7c89d9989dbb02da0.md) · 9 张卡 · 新建
- [源叠层按父边、角或同一锚点摆放时写 Stack 的子项位置，有不同锚点就分别定位，保留原叠放](lessons/lesson-7dcf2d92c689c96c190b.md) · 6 张卡 · 改写库里的 `7dcf2d92`
- [源标题与邻接按钮按内容打包贴起始边时，让末端动作前的空白吃余量，标题仅在宽度不足时收缩](lessons/lesson-8227af227ed68651087b.md) · 1 张卡 · 新建
- [源滚动区从顶部排且短内容仍贴顶时给 Scroll 设顶对齐，固定兄弟留在外，满高居中空态留在剩余区](lessons/lesson-46a0d7f239efac925d33.md) · 9 张卡 · 改写库里的 `46a0d7f2`
- [源 match_parent 带同轴 margin 时按父内容尺寸扣两侧外距，固定行里的单侧间隔保留在原来一侧](lessons/lesson-626ccb6021200a4a56a4.md) · 2 张卡 · 新建
- [源背景 match_parent 跟随 wrap_content 头部时，用头部内容算出等高范围，先定层高再铺满背景与遮罩](lessons/lesson-de46c5ff8c1c6fc1db3b.md) · 1 张卡 · 新建

### 原经验：[Compose 的显隐、内容切换、尺寸与条目位移动画（AnimatedVisibility expand/shrink、](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/animation/lesson-a4e6bcfb28597691c028.lesson.md)

原来引用 3 张卡；重新归并出：

- [Lazy 列表项有 animateItem 时，按稳定键兑现进退场和位置动画，在实际数据提交时执行 animateTo](lessons/lesson-e1dc2da89cb1f6e62b92.md) · 2 张卡 · 新建
- [Compose 显隐带 expand/shrink 或内容带尺寸动画时，用真实宽高过渡推动兄弟，纯 fade 走透明度](lessons/lesson-fef54f39225a043ac692.md) · 4 张卡 · 改写库里的 `fef54f39`
- [Compose clickable 或可点 Card 有按压指示时，自绘 ArkUI 容器用 pressed 样式补齐同一点击面的反馈](lessons/lesson-79a25f8f6481e136000d.md) · 1 张卡 · 新建
- [SwipeToDismissBox 自绘滑删时，按布局方向翻锚点，按源版本与状态重载实现位置阈值、速度和落定](lessons/lesson-c53b59a3bc695a68cf50.md) · 2 张卡 · 改写库里的 `7f5eba1b`
- [Compose Text 默认允许折行且没有 maxLines 上限时，ArkUI 保持自然行高与折行，去掉自行添加的单行截断](lessons/lesson-4e1d5e4c6336a738872f.md) · 1 张卡 · 新建
- [Compose FontWeight 找不到同名 ArkUI 枚举时按数值迁移，SemiBold 用 600，富文本逐段设置字重](lessons/lesson-c28421fcd6dfd9adce83.md) · 1 张卡 · 新建
- [LazyRow 的固定摘要槽内做显隐时，用横向 Scroll 加最小视口宽的 Row，保留零宽槽与 SpaceEvenly](lessons/lesson-fd05d9113449561cca4d.md) · 1 张卡 · 新建
- [NavHost 显式定义 push/pop 四向转场时，用 Navigation 自定义转场驱动各页面，规格验收到实际绑定](lessons/lesson-a18727ff431d570a5304.md) · 1 张卡 · 新建

### 原经验：[迁移源端异步结果回调时，按成功、失败分支（含失败类型）列出全部副作用（跳转与关页、提示、引导弹窗、标记写入），计划与代码](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/feedback/lesson-ac7a2e17b8d88c3cee7b.lesson.md)

原来引用 9 张卡；重新归并出：

- [Android 前台定位同时请求粗略与精确位置时，鸿蒙两项同申并接受模糊授权；先授权再定位的入口保留各失败出口](lessons/lesson-b72e0d67fe27db2ae041.md) · 2 张卡 · 改写库里的 `b72e0d67`
- [源回调在信封成功内按 data 的键分流时，保留外层分支和取值层；已解包的容器字段按 Bean 类型逐层读取](lessons/lesson-dc5c370e370c2be803c1.md) · 3 张卡 · 改写库里的 `dc5c370e`
- [源写入成功先关闭本次资源再提示和关页时，服务的成功返回要等关闭完成，按原顺序交还页面](lessons/lesson-991af8b2e6bb4079e35a.md) · 1 张卡 · 新建
- [源页面在异步结果回调里写状态、提示或导航时，接线须消费完成结果，按原顺序执行各分支动作](lessons/lesson-1750711601f5596d0e95.md) · 3 张卡 · 新建
- [源端权限拒绝弹出去设置、操作启动失败只提示时，目标按失败类型分流，把设置入口留在用户确认后](lessons/lesson-5b7c1776500d41b0b600.md) · 1 张卡 · 新建
- [源端只在成功回调更新区块或计数时，失败保留上次成功值，首取失败留空并给出局部提示或重试](lessons/lesson-a82d821385bf8fb3feb0.md) · 7 张卡 · 改写库里的 `a82d8213`
- [源 LinearLayout 子项按起始边或顶部摆放时，转成 Column 或 Row 要显式写同样的交叉轴对齐](lessons/lesson-6abde823c3d417ef3a09.md) · 1 张卡 · 新建
- [源端登录成功回调继续原操作时，目标仅跳登录的守卫要暂存本次动作，认证完成后校验权限并执行一次](lessons/lesson-defa23189f8898085dcd.md) · 1 张卡 · 新建

### 原经验：[源端 XPopup/DialogFragment 真弹窗（居中、锚点、底部）迁成可关闭的系统弹窗或半模态，不以页面可见性](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/dialog/lesson-368c4592e4c7075c1871.lesson.md)

原来引用 9 张卡；重新归并出：

- [源端显式跟随 atView 的依附弹窗挂在锚点页，用锚定气泡或自定义弹窗承接点外与返回](lessons/lesson-29f62d177a17d08b4e4f.md) · 2 张卡 · 改写库里的 `29f62d17`
- [源端居中窗口对话框迁移时保留弹窗层和取消路径，V2 自定义正文用 openCustomDialog](lessons/lesson-3f3e1ff0a4d0e0299bda.md) · 6 张卡 · 改写库里的 `3f3e1ff0`
- [源端在宿主页 show 的底部弹窗保持宿主可见，规定系统半模态时从弹窗入口打开](lessons/lesson-7ef02de8bbc10734c3d2.md) · 4 张卡 · 改写库里的 `7ef02de8`
- [Android 上下文菜单按调用是否传坐标选择弹窗层，点击保留居中标题图标，触点长按保留锚定](lessons/lesson-8117a3de6ca521b0ffac.md) · 1 张卡 · 新建
- [Compose 锚定或居中 Popup 菜单保持无遮暗，级联在原位切层，保留 Surface 明暗与阴影参数](lessons/lesson-b1006cf9981e5ff9bb2d.md) · 3 张卡 · 改写库里的 `b1006cf9`
- [Compose remember 与 LaunchedEffect 按组合身份和键值触发，弹窗关闭后同键不重启](lessons/lesson-3b4a96141329db62a6af.md) · 5 张卡 · 改写库里的 `3b4a9614`
- [源端选项回调只刷新或写入时，排序与筛选面板原位更新，完成动作才关闭](lessons/lesson-8c40a2b07e6a7594a43c.md) · 1 张卡 · 新建

### 原经验：[源端可点击容器自带的按压反馈（Compose clickable、Card(onClick)，View 体系主题 lis](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/interaction/lesson-fde79829831c2269e925.lesson.md)

原来引用 6 张卡；重新归并出：

- [Compose 惰性列表带 animateItem 时迁移条目进退和重排，展开 FAB 同时动画宽度与文字](lessons/lesson-64464c68f78db495a25f.md) · 1 张卡 · 新建
- [源点击指示迁 ArkUI：stateStyles 成对写 pressed 与 normal，纯色选择器按源层次铺色，ripple 按边界画径向层](lessons/lesson-1923315803dc42583735.md) · 6 张卡 · 新建
- [SwipeToDismissBox 迁自绘滑删：方向转成物理锚点，按库版本分开处理距离、松手速度和落定](lessons/lesson-16b47608a3d4fb980a59.md) · 2 张卡 · 改写库里的 `7f5eba1b`
- [Compose 用排版溢出控制正文折叠：实宽测两次高度，Text 自然排版，保留 Clip、行内链接和可切换按压态](lessons/lesson-c714c1bbfe8e933e9d1f.md) · 2 张卡 · 改写库里的 `c61ac79c`
- [框架偏好页或组件样式由主题隐式提供：按实际布局和资源限定取值，再迁移行、槽位与分隔线](lessons/lesson-5a82d62ff7e087616968.md) · 20 张卡 · 改写库里的 `5a82d62f`
- [固定槽位的 Compose LazyRow 迁 ArkUI：横向 Scroll 保住溢出滚动，均分留白，隐藏内容的槽位仍在](lessons/lesson-941b6b4ea1dba04ffeed.md) · 1 张卡 · 新建
- [有滚动范围的 GridView／ListView 迁 ArkUI：还原初显和滚动条样式，按源系统设置越界效果](lessons/lesson-c7cbe0dfe11d26953e89.md) · 1 张卡 · 新建

### 原经验：[引用 style 或抽成共享 @Builder 的控件：先展开共享默认值，再逐实例叠加元素自身的覆写（字号、圆角、间距）](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/theme/lesson-bc5b8558ab086168b462.lesson.md)

原来引用 5 张卡；重新归并出：

- [带 padding 的 ImageView 图源换成实心形状时，分别保留原内容框、外框与点击区](lessons/lesson-06bd81de33980be03c3d.md) · 1 张卡 · 新建
- [源 XML 的逐实例边距随 Builder 入参保留，有明确起点的顺序组按原轴排列](lessons/lesson-bcd65888aef90eea81d3.md) · 2 张卡 · 新建
- [TextView 的 lines 或 minLines 要给短文预留行高，ArkUI maxLines 只限制多行上限](lessons/lesson-5bc1b598c987bdbcd8f8.md) · 1 张卡 · 新建
- [XML 显式引用 style 或 textAppearance 时，逐属性展开继承并应用本实例覆写，再写 ArkUI 修饰链](lessons/lesson-26a43f45e14f5a90ccd9.md) · 4 张卡 · 新建
- [源码直接传 android.graphics.Color 常量时，按完整 ARGB 选颜色资源，绑定原有状态分支](lessons/lesson-ff31230a83fb74c81a07.md) · 1 张卡 · 新建
- [源 match_parent 带外距或位于内容定高行时，ArkUI 按槽的可用空间填充](lessons/lesson-0150ee78883539cdb2d2.md) · 2 张卡 · 新建
- [TableLayout 按单列单元格的测量最大宽定列，有外置表头时保留测宽行，拉伸收缩按源端分配宽差](lessons/lesson-6cb9ad45093ce2ca28af.md) · 2 张卡 · 改写库里的 `6cb9ad45`

### 原经验：[系统栏图标深浅按源端浅色状态栏标志推导（导航栏图标按其自己的标志）：未设标志时安卓图标为白色，不照搬模板默认，也不按主题](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-824031d5fddf81036b54.lesson.md)

原来引用 4 张卡；重新归并出：

- [源 Activity 在窗口上设置主题或隐私属性时，目标取得主窗后下发并支持重放](lessons/lesson-4663436d167c3f3b7244.md) · 1 张卡 · 新建
- [源全屏路由实际消费系统栏边距时，把避让接到尚未留位的标题栏和内容层](lessons/lesson-058f959bd86379fd321e.md) · 2 张卡 · 新建
- [源 Tab 分层处理系统栏时，目标宿主按槽位落实各边避让并保留贴顶背景](lessons/lesson-48e9408812c28e934db8.md) · 7 张卡 · 改写库里的 `48e94088`
- [源界面随系统栏显隐避让时，用同窗密度换算窗口数据并监听避让区变化](lessons/lesson-5ffd8d2d6f0ebf1d5901.md) · 2 张卡 · 新建
- [Android 状态栏只设底色或显式切换图标极性时，鸿蒙按生效标志设内容色](lessons/lesson-905b03913464f371dfce.md) · 4 张卡 · 新建
- [源工具栏无顶部避让就贴顶，有避让就在原层留位并保持工具栏内容高度](lessons/lesson-cde4120ab9ad7412b1da.md) · 5 张卡 · 改写库里的 `cde4120a`
- [源主题切换会重建或重组界面时，显式重取命令式颜色并重设窗口内容色](lessons/lesson-f1069f514c0eb98702fb.md) · 3 张卡 · 改写库里的 `f1069f51`

### 原经验：[仅当源窗口内容延伸到系统栏下，或窗口背景是按窗口尺寸拉伸或定位的位图（Material / AppCompat 系）时，](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-0e1c846868f2683cc280.lesson.md)

原来引用 12 张卡；重新归并出：

- [源端启用 RTL 且使用 start/end 或自动镜像图标时，保留逻辑边距和控件图形方向](lessons/lesson-ccabd38dea2966b49c7e.md) · 1 张卡 · 新建
- [源窗口已给导航让位、目标却铺到屏底时，把底部避让放进贴底前景及承接背景的容器](lessons/lesson-c2343d8e1522ef267278.md) · 5 张卡 · 新建
- [沉浸窗口用两类底边矩形测导航避让，按实际三键栏着色并随避让区变化重测](lessons/lesson-d49a5572e1b4fe137723.md) · 5 张卡 · 新建
- [源端仅去标题栏、仅藏状态栏或启用 edge-to-edge 时，逐边还原栏显隐、内容起点与应用窗口尺寸](lessons/lesson-d4bcd4d8be0a94d9c90b.md) · 5 张卡 · 新建
- [同名 Activity 主题被 values-vNN 覆盖时，用生效主题还原状态栏、窗口底色与框架 ActionBar 投影](lessons/lesson-232fa9de5808303cda93.md) · 1 张卡 · 新建
- [BottomSheetDialog 只展开状态且容器随内容时，用 FIT_CONTENT 并逐宿主还原关闭键、把手与外观](lessons/lesson-664fb6c56d0e17e5a2ec.md) · 1 张卡 · 新建

### 原经验：[按源端实际色值与字号在资源里反查同值键：主题语义色、排版样式先解析到值，不按 accent、primary、title/](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/theme/lesson-4e9507a2a793c5583aa8.lesson.md)

原来引用 8 张卡；重新归并出：

- [固定框且有 padding 的 ImageView 迁成纯色形状时，按图像内容框定可见尺寸](lessons/lesson-204e61ddd1ba1640b784.md) · 1 张卡 · 新建
- [TextView 引了 textAppearance 或行数样式时，字号、有效字色与行框分别落实](lessons/lesson-8f21492075fa08bf1c84.md) · 2 张卡 · 新建
- [源色值或排版字号已有定义时，按实际值及配置选择 ArkUI 资源键，缺同值键就补键](lessons/lesson-1bac9838ae88b21e2aac.md) · 8 张卡 · 新建
- [源布局只把一个子项贴父边时，在目标定位该子项并保留兄弟项的对齐](lessons/lesson-c7cdbcf75cd7d56a5c4e.md) · 1 张卡 · 新建
- [内容定高行里的 match_parent 子项，让装饰拉伸到行高，让并排卡片跟随实测高度](lessons/lesson-8334433bea644f2a89ae.md) · 2 张卡 · 改写库里的 `8334433b`
- [定宽父容器内 match_parent 加水平外边距，子项宽度取父内容宽扣去两侧边距](lessons/lesson-9683cc9cb1e6fd2cb1ed.md) · 1 张卡 · 新建

### 原经验：[图标按资源固有 dp 显示、触摸盒放在外层：centerInside、wrap_content 或未设尺寸的图片不设成盒](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/graphics/lesson-bdc493f5950835f9bfcc.lesson.md)

原来引用 12 张卡；重新归并出：

- [包装器委托 Compose Material3 Snackbar 时，按动作槽与换行分支移植条内几何](lessons/lesson-22eda2dc31b66c652679.md) · 1 张卡 · 新建
- [图标取 drawable 固有尺寸时按源密度或矢量宽高定 Image，固定点击槽另建外层](lessons/lesson-b7a2b7a7f7e150090bfa.md) · 11 张卡 · 新建
- [列表行的 TextView 样式给出行数或文字度量时，保留行盒并独立映射进度轨道](lessons/lesson-0d340a93dfd82c5e043b.md) · 1 张卡 · 新建
- [Compose Column 或 Row 省略交叉轴对齐时，ArkUI 显式设起始端或顶部](lessons/lesson-d78058b6cd3e13be6d3f.md) · 1 张卡 · 新建
- [源列表或宫格只固定部分轴时按源测量定项尺寸，撑满子层取本级剩余空间](lessons/lesson-3c8be713d93183fbf4ad.md) · 3 张卡 · 新建
- [LinearLayout 的显式 weightSum 或带权自然尺寸改变分配时，逐项计算正负余量](lessons/lesson-7d39200b1b4c6ab1e123.md) · 2 张卡 · 改写库里的 `adad817f`

### 原经验：[LazyRow 摘要行转成可横滑容器，不降成普通 Row：少量固定项用 Scroll 包最小满宽的 Row 保留 Arr](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/scrolling/lesson-caa043fb95ff63e321e2.lesson.md)

原来引用 1 张卡；重新归并出：

- [Lazy 条目写了 animateItem 时，分别迁移增删淡入淡出、稳定键和相邻项位移](lessons/lesson-ac6fd431e4842ee1d9f0.md) · 1 张卡 · 新建
- [SwipeToDismissBox 改自绘滑删时，用逻辑方向落位并保留对应版本的距离、速度和吸附](lessons/lesson-8ccda088e4bfd19fd8bf.md) · 2 张卡 · 改写库里的 `7f5eba1b`
- [Compose 点击仍有按压指示时，自绘行卡转 ArkUI onClick 要补同节点的按压状态](lessons/lesson-81af09d012bfb15475a3.md) · 1 张卡 · 新建
- [Compose Text 未限行且允许换行时，ArkUI Text 保留多行标题和说明](lessons/lesson-1335c035a031c5630cc1.md) · 1 张卡 · 新建
- [Compose 显式命名字重转为 ArkUI 数值，Text／Span 的 SemiBold 保留 600](lessons/lesson-24185487f20967e21c9e.md) · 1 张卡 · 新建
- [LazyRow／LazyColumn 的固定 slot 用同轴滚动承载，SpaceEvenly 留足视口，显隐留在 item 内](lessons/lesson-f82bc43f0f69ead3e6a8.md) · 1 张卡 · 新建

### 原经验：[Stack 中内容尺寸的子项按 alignContent 定位：子项自身的 .align() 不改变它在父容器中的位置，](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/constraints/lesson-92aee54a305ea0bde363.lesson.md)

原来引用 11 张卡；重新归并出：

- [Compose Column 或 Row 省略交叉轴对齐且子项未撑满时，ArkUI 容器显式设 Start 或 Top](lessons/lesson-1dd2d899109aa0bbed22.md) · 2 张卡 · 新建
- [ConstraintLayout 起始 packed 链中内容宽子项要贴住下一个，余宽留给链外末端入口之前](lessons/lesson-6234f4045ab5cd3afc9c.md) · 1 张卡 · 新建
- [源 layout_gravity 或 BoxScope.align 定位子项时，ArkUI Stack 的同向用 alignContent，异向用子项定位](lessons/lesson-6c0a5a0da4a9cace29a8.md) · 11 张卡 · 新建
- [源 addView 运行时挂根层或祖先时，按实际挂点、入栈顺序和布局参数承载覆盖层](lessons/lesson-c3dcc5a25a0ad59c53c1.md) · 2 张卡 · 改写库里的 `c3dcc5a2`
- [源固定栏留在 Scroll 外，源端贴顶的短内容让竖向 Scroll 对齐 Top，剩余区空态按原范围居中](lessons/lesson-9fcf1731ea7e8c0ed5a8.md) · 4 张卡 · 改写库里的 `46a0d7f2`
- [源遮罩只绘制或背景随内容等高时，定出内容尺寸再叠放，防止百分比层撑满滚动视口](lessons/lesson-07d9bd5bd535a4a7e05a.md) · 3 张卡 · 新建

### 原经验：[“父尺寸减边距”或“扣除兄弟后的剩余空间”不写成 '100%'：match_parent/0dp 加同轴 margin ](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/sizing/lesson-75f4743dff663f50966b.lesson.md)

原来引用 13 张卡；重新归并出：

- [源 ImageView 按内容定尺寸或 TextView 挂复合图时，目标 Image 按有效 drawable 的固有宽高落值](lessons/lesson-6a8736e55fd8fcaaf090.md) · 2 张卡 · 新建
- [源 XML 有逐项覆盖、item 布局或绑定分支时，按生效值写控件，字号资源按数值匹配](lessons/lesson-e61c11dff02308bfee3f.md) · 7 张卡 · 改写库里的 `e4e65a99`
- [源端预览规格按型号明确给出宽高时，外盒按规格取两轴，素材比例只供盒内排版](lessons/lesson-27a44fba89586a00d3f4.md) · 1 张卡 · 新建
- [固定栏后的内容只填剩余高时，先用 layoutWeight 分槽；自带标题的整页面板用同级 Stack 覆盖](lessons/lesson-7bbe7452392db498f93f.md) · 2 张卡 · 新建
- [LinearLayout 权重轴先扣 margin：常规 0dp 权重项把间距移到容器，weightSum 不符或有自然尺寸时按源分配](lessons/lesson-adad817f2c3c8f1eaa09.md) · 3 张卡 · 改写库里的 `adad817f`
- [源布局满轴并在外侧留边时，先扣同轴边距再填充：View 的 match_parent、双锚 0dp 与 Compose 的外侧 padding](lessons/lesson-f25e89050e171a8cf516.md) · 10 张卡 · 新建

### 原经验：[列表条目以新对象替换或整表重建时，ForEach/Repeat 键要包含会变且需要显示的字段；要稳定键就改为可观察实例原](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/state/lesson-2e636699fa65aefd63f0.lesson.md)

原来引用 10 张卡；重新归并出：

- [同名资源遇 values-sw、w、h 与横竖屏覆盖时，按源配置分别取最小宽、当前宽高并运行时分支](lessons/lesson-0c9e222422d81871b464.md) · 4 张卡 · 改写库里的 `0c9e2224`
- [工具栏 showAsAction 随窗口分配时用可观察尺寸和动作 ID，导航图标按实际控制者实现](lessons/lesson-a6121cc7eaf207b702f7.md) · 9 张卡 · 改写库里的 `a6121cc7`
- [LazyForEach 改 Repeat 后整批换数据时传完整 RepeatItem，短列表出现旧项或首项被撑高时保留 ForEach](lessons/lesson-150e48577e599f64ee23.md) · 2 张卡 · 改写库里的 `150e4857`
- [源列表换入同 ID 新对象或重建重复行时，按渲染机制配对键和数据更新，点击按唯一身份找当前行](lessons/lesson-70c5d4a6fc60dd56732e.md) · 10 张卡 · 新建
- [源端文案或内容随状态重算时，ArkUI 私有 @Builder 在体内读状态，跨组件用响应式输入](lessons/lesson-841f3eb236dbd00fe33f.md) · 1 张卡 · 新建
- [定尺寸 FrameLayout 叠层的 match_parent 轴迁到 Stack 时，给覆盖层写满该轴并保留贴边位置](lessons/lesson-a9669c3e3ffa973bed72.md) · 1 张卡 · 新建

### 原经验：[开启全屏布局前逐边核对源端系统栏：只沉浸状态栏（透明状态栏、未设 navigationBarColor、targetSd](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-a8452bfea5d42d3dcae3.lesson.md)

原来引用 8 张卡；重新归并出：

- [源端支持 RTL 时保留起止间距与自动镜像，源 View 固定 LTR 时逐个设布局方向](lessons/lesson-148a3e67bd557bafd722.md) · 2 张卡 · 改写库里的 `148a3e67`
- [源端前景已消费系统 inset 时，全屏壳与路由页逐边落实到前景容器并在开全屏前接齐](lessons/lesson-27a89c0f0ad33a7403d6.md) · 5 张卡 · 新建
- [Android 只铺到状态栏或按导航方式着色时，窗口逐边还原背景并分别测量底部避让](lessons/lesson-3afdfe1ef6b520a63d37.md) · 3 张卡 · 新建
- [源工具栏由根布局避让、带固定顶距或从窗口顶起时，分别保留位置与工具栏内容高度](lessons/lesson-2c36e15f51fab1612fee.md) · 5 张卡 · 改写库里的 `cde4120a`
- [源端按浅色栏标志或主题切换图标深浅时，在主窗口就绪后由主题服务统一设置](lessons/lesson-f03fc028c351f2dafff7.md) · 2 张卡 · 新建

### 原经验：[按源弹层类型逐个选呈现形态：居中 CustomDialog/AlertDialog（含框架生成的 ListPrefere](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/dialog/lesson-21db515a505be4845497.lesson.md)

原来引用 7 张卡；重新归并出：

- [同页工具入口混用贴底 PopupWindow、锚定菜单和全屏交互时，逐入口保留弹出位置与后续状态](lessons/lesson-675e8f60bb65083febb1.md) · 1 张卡 · 新建
- [源 AlertDialog、偏好框和无坐标上下文菜单保留居中模态，返回先处理弹窗，按源保留按钮与提交时机](lessons/lesson-caf7ac324be8ecdf798c.md) · 6 张卡 · 新建
- [EditText 与 AppCompatEditText 默认背景按源主题状态绘制，分开保留下划线 inset 与文字内距](lessons/lesson-1150c0c721e6dc0dede4.md) · 5 张卡 · 改写库里的 `1150c0c7`
- [MaterialAlertDialogBuilder 自绘卡片按主题代际与库版本还原宽度、圆角、底色和遮罩](lessons/lesson-39077e6612d5f97b0731.md) · 1 张卡 · 改写库里的 `39077e66`
- [源库或 Dialog 主题决定浮动窗口时，按提供方还原宽度、卡片轮廓、遮罩和内容留白](lessons/lesson-dcd9ca5a3ac384a1b6b7.md) · 3 张卡 · 改写库里的 `dcd9ca5a`

### 原经验：[源页面在每次可见时、或由事件订阅与结果回调触发的重新加载，要迁成可见性回调或订阅：Navigation 根页、Tab 内](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/state/lesson-b3bb0bc33f4caded78a2.lesson.md)

原来引用 5 张卡；重新归并出：

- [Android 逐 Activity 开关 NFC 前台派发时，UIAbility 管注册，标签只交当前启用的栈顶页](lessons/lesson-a4ee90eabe3eef99ddbe.md) · 1 张卡 · 改写库里的 `a4ee90ea`
- [源端开关受控或逐行翻转，目标回调给出新值时，原样写回对应字段或 setter](lessons/lesson-40fc63b124b4a44e7a9f.md) · 2 张卡 · 改写库里的 `40fc63b1`
- [源端订阅业务事件或接收子流程结果后重查时，给常驻 Tab 和首页接成功回调与释放](lessons/lesson-46b4ee182e290252f4e8.md) · 2 张卡 · 新建
- [源端每次回页都要重读或重建时，按 Router 与 NavDestination 的显示回调刷新](lessons/lesson-71c05a0043e3554d84f1.md) · 2 张卡 · 新建

### 原经验：[页面级安全区订阅从承载页面的主窗口取窗口对象：复用工程主窗口入口或入口 Ability 已维护的避让状态，不用 wind](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-8e0e9fe5373a2bbe47af.lesson.md)

原来引用 2 张卡；重新归并出：

- [源整页前景避让系统栏时，全屏 NavDestination 按内容原点补留位，原生标题栏遮挡时用自绘栏](lessons/lesson-1a49110447498b729202.md) · 1 张卡 · 新建
- [源 Tab 共用系统栏留位时由全屏宿主统一避让，各 Tab 留位不同或背景铺到状态栏下时逐 Tab 避让前景](lessons/lesson-04744c778d5fba58e5d0.md) · 7 张卡 · 改写库里的 `48e94088`
- [页面消费所在窗口的系统避让值，或源端给 Activity 窗口设属性时，绑定对应主窗口并等它就绪](lessons/lesson-8ea6cc3bf12ac202d783.md) · 2 张卡 · 新建
- [源主题切换会重设系统栏极性时，目标主窗口按源端标志逐栏下发，命令式取色和画布随主题重算](lessons/lesson-e302beb1fbf80338612e.md) · 2 张卡 · 改写库里的 `f1069f51`

### 原经验：[BottomSheetDialogFragment 或 Compose ModalBottomSheet 迁移为 bin](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/dialog/sheets/lesson-df1f691759f84ba9e688.lesson.md)

原来引用 3 张卡；重新归并出：

- [Compose ToggleButton 使用 connected*ButtonShapes 时，按分组位置与交互状态绘制并保留选择语义](lessons/lesson-4a2a3494cfd7688a2144.md) · 1 张卡 · 新建
- [源底部弹层只展开已有内容时用 FIT_CONTENT：高度跟随内容，溢出的 Scroll 显式保留边缘效果](lessons/lesson-4d458279bd4ce9c6a1e8.md) · 3 张卡 · 新建
- [Compose 默认越界或 View 仅内容可滚时越界：Scroll 显式设 Spring，短内容关闭回弹](lessons/lesson-678791870f6c3126f88b.md) · 1 张卡 · 新建

### 原经验：[随状态变化的控件参数不作 @Builder 值参，改为内联读取状态或用 @ComponentV2 子组件的 @Param](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/state/lesson-8d2979542fa2cd65150c.lesson.md)

原来引用 10 张卡；重新归并出：

- [LazyForEach 改 Repeat.virtualScroll 时传完整 RepeatItem，内容定高的首项量 bounds，短列表按豁免用 ForEach](lessons/lesson-e9d424ce1b2c97449d20.md) · 2 张卡 · 改写库里的 `150e4857`
- [源列表同标识的内容会被替换时，ForEach 等复用行按内容换键，需保留节点则原位更新可观察字段](lessons/lesson-8cc4302b05d693952e97.md) · 3 张卡 · 新建
- [源界面会在挂载后重算显示值时，ArkUI V2 的 @Builder 在渲染处读状态，整体换对象与原位更新分开接](lessons/lesson-f4e12f59459a599d4e87.md) · 9 张卡 · 新建

### 原经验：[源应用声明 supportsRtl=true 时保留逻辑方向：start/end 边距写 LengthMetrics 的](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/lesson-786a04847bf10d364d9d.lesson.md)

原来引用 2 张卡；重新归并出：

- [源布局支持 RTL 且用了 start/end 或自动镜像图标时，保留逻辑边距、对齐与图像镜像](lessons/lesson-b8fe61504d2b8051dcad.md) · 2 张卡 · 新建
- [源端按导航方式给底栏着色或保护贴底内容时，用系统底部矩形识别可见三键栏，沉浸式避让取两类高度较大值](lessons/lesson-2a235f90a630b5562969.md) · 1 张卡 · 新建
- [源窗口按 adjustResize 避让软键盘时设 RESIZE，全窗一致在入口设置，个别页面在显示期间设置](lessons/lesson-f86b02e97cc77e31d51a.md) · 2 张卡 · 改写库里的 `f86b02e9`

### 原经验：[深浅主题与应用内色板状态放在可观察对象里并由入口同步，组件在渲染期从主题对象读取主题色：应用内切换色板时 build()](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/theme/lesson-7b19b801e0f21481d1d6.lesson.md)

原来引用 5 张卡；重新归并出：

- [页面要求零硬编码色值时，按一套深浅资源或可观察主题令牌绑定语义色](lessons/lesson-9ffec025ac54cf6a317d.md) · 3 张卡 · 改写库里的 `2e4279c4`
- [Compose 从当前主题读色或排版时，ArkUI 页面与公共组件在渲染期读同一可观察主题](lessons/lesson-bb4e1cef1c97c9a68675.md) · 5 张卡 · 新建
- [Compose 顶栏采用 exitUntilCollapsed 时，用滚动先后次序和同一高度状态实现折叠](lessons/lesson-e753e6cf3f4b0e2b4ad9.md) · 1 张卡 · 新建

### 原经验：[Stack 上层全尺寸容器和页面级遮罩会参与命中测试：不处理点击的覆盖层显式 Transparent，贴底内容栏直接锚定](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/interaction/lesson-4a4f8d845a204ffa244b.lesson.md)

原来引用 7 张卡；重新归并出：

- [源端覆盖层让下层接收点按或滑动时，在 Stack 实际命中的上层设 Transparent，纯绘制末端可用 None](lessons/lesson-3f060be2cb0907efb960.md) · 5 张卡 · 新建
- [源端 Box 或 FrameLayout 的内容高顶底栏保留各自尺寸，在 Stack 按子项贴边定位](lessons/lesson-607c9fcff9160a5e4279.md) · 2 张卡 · 新建
- [加载或成功引导须盖满宿主页时，用无避让内边距的根 Stack 按状态挂遮罩](lessons/lesson-50cac100ad2ab6f266cb.md) · 1 张卡 · 新建

### 原经验：[getWindowAvoidArea 与 windowRect 的数值是 px：在 windowStage.loadCo](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-cf111aadb8804649b578.lesson.md)

原来引用 3 张卡；重新归并出：

- [源端为浅底设置深色系统栏图标时，鸿蒙按各栏生效的前景配置设色，透明栏底色取页面对应边缘](lessons/lesson-835277f08c7fd3899ece.md) · 1 张卡 · 新建
- [源端按窗口避让或尺寸布局，鸿蒙窗口像素进 vp 模型前换算一次，在对应窗口加载内容成功后取 UIContext](lessons/lesson-a0133e126b06f14d7729.md) · 3 张卡 · 新建
- [源全屏页要保留系统栏边缘底色并让前景避让时，逐边消费动态内距，交给实际画到该边的普通容器](lessons/lesson-fe10bd2491ca4ba82cb5.md) · 3 张卡 · 改写库里的 `fe10bd24`

### 原经验：[Compose Material 图标（Icons.Rounded、AutoMirrored.Rounded 等变体）从](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/resources/lesson-74d535afb21b2270119e.lesson.md)

原来引用 3 张卡；重新归并出：

- [Android 系统启动窗使用自适应图标时，按底板可见性生成启动 PNG，底色跟随入口主题](lessons/lesson-c4af68b3ee1456525e8e.md) · 3 张卡 · 改写库里的 `c4af68b3`
- [源端已有启动图标与名称、目标只改 app_name 时，补齐应用和入口图标、标签及启动窗引用](lessons/lesson-feec63f65102f5396e51.md) · 2 张卡 · 改写库里的 `feec63f6`
- [Compose Material Icons 具名矢量按库版本和变体迁为 SVG，重建时逐指令保真并拒绝漏译](lessons/lesson-1a1e45f3ba2bf1a642a7.md) · 3 张卡 · 新建

### 原经验：[落地应用显示名时同时改 AppScope 的 app_name 与入口 Ability 的 label 字符串，值取 A](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/identity/lesson-55f44e2efdc1a49ac387.lesson.md)

原来引用 6 张卡；重新归并出：

- [Android 清单的应用与入口标签有真实值时，按各自引用写入 AppScope 与 entry，源有译名就补齐对应语言目录](lessons/lesson-42b67d5bf7042e09900a.md) · 6 张卡 · 新建
- [Compose 的 Icons.<变体> 或 AutoMirrored 图标转 SVG 时，按实际依赖版本和完整符号提取矢量](lessons/lesson-29b3a298a6a635aa5c58.md) · 1 张卡 · 新建
- [阶段规范指定收尾步骤或放行产物时，推进与续跑先验实际调用和输出，把待接事项逐项交给负责方](lessons/lesson-5754b7be28238f1bdf57.md) · 19 张卡 · 改写库里的 `5754b7be`

### 原经验：[values 批量转 element JSON 按目标格式出口：颜色只写 hex 或已定义的 $color:，数组项写成](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/resources/lesson-94a3f7a5ec5ad8f8a3e8.lesson.md)

原来引用 3 张卡；重新归并出：

- [Android 颜色值含系统引用或悬空别名时，先解析引用再写 color.json，按主题落定回退色](lessons/lesson-147702b882b19af9f44d.md) · 1 张卡 · 新建
- [Android 数组与复数按 element 项类型输出，文案数组解析 @string/ 引用](lessons/lesson-20df1afd4dca54b5521b.md) · 2 张卡 · 新建
- [源端将 code 或 ID 转为展示字段时，目标接真实格式化或查表，传齐上下文与样式](lessons/lesson-22f5100f6718eaecc66f.md) · 4 张卡 · 改写库里的 `22f5100f`

### 原经验：[修复安全区等按关键字判定的结构检查时逐页落实实现，不用含检查关键字的注释让检查通过](https://github.com/hxy450/fixchain-memory/blob/main/memory/process/gates/lesson-f6b95d7d6d0159cb0436.lesson.md)

原来引用 1 张卡；重新归并出：

- [源端分栏指定浅底深图标或深底浅图标时，按生效主题迁移系统栏内容色，去掉目标模板的统一白字](lessons/lesson-02b24c9a692f931cbdf1.md) · 1 张卡 · 新建
- [源端按系统栏或窗口量测布局时，目标把窗口矩形原始 px 写入数值布局前统一换成 vp](lessons/lesson-14bbec0e1b968acbd806.md) · 1 张卡 · 新建
- [源端按系统栏实际高度给前景让位时，全屏页面用可观察的窗口避让值落实尚未消费的边](lessons/lesson-e95caa003b10d0d507b1.md) · 1 张卡 · 新建

### 原经验：[ScrollView 未写 overScrollMode、Compose verticalScroll/Lazy 列表未](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/scrolling/lesson-80dd4e626e1c207028e6.lesson.md)

原来引用 4 张卡；重新归并出：

- [GridView、ListView 的纯色 listSelector 画在内容下时，用条目 pressed 背景保留图文](lessons/lesson-70b06d6fe873d8ab9973.md) · 1 张卡 · 新建
- [ScrollView 默认越界与 Compose 默认滚动越界迁为按可滚范围回弹，FIT_CONTENT 弹层也要设置](lessons/lesson-1deb11636b16a08ac9bd.md) · 4 张卡 · 新建
- [源滚动条进页会先亮再淡出时，Scroll 到时关条、触摸再恢复 Auto，宽色按源主题](lessons/lesson-33f3b7d135ff909cc8ab.md) · 2 张卡 · 新建

### 原经验：[maxLines + Ellipsis 两端截断粒度不同：单行补 wordBreak(BREAK_ALL)，多行写明差异](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/text/lesson-836a5414b52f0e062f1f.lesson.md)

原来引用 2 张卡；重新归并出：

- [Android 多行正文由 Builder 或 TextView 设行距倍数时，ArkUI 按源基线间距补行间距](lessons/lesson-b693a8a42310fc243206.md) · 1 张卡 · 新建
- [Android 尾部有省略号时，单行词内切、多行预截末行、库自定义规则用测量复刻](lessons/lesson-d0504a8971e51799c3f8.md) · 2 张卡 · 新建

### 原经验：[源端 exitUntilCollapsed 连续折叠顶栏按滚动偏移算折叠比例插值，不用首个可见行索引做两态切换；ente](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/scrolling/lesson-67ab02abe6ec76f4129e.lesson.md)

原来引用 3 张卡；重新归并出：

- [源颜色跟随主题时，直设颜色用资源或色板令牌，插值端点读取当前深浅色与应用配色](lessons/lesson-2e4279c4b82f06af64fd.md) · 3 张卡 · 改写库里的 `2e4279c4`
- [Compose 顶栏已接折叠滚动时，按源端优先级分配滚动量，按位移更新高度、标题与颜色](lessons/lesson-179653461e1c0c394414.md) · 3 张卡 · 新建

### 原经验：[源 Activity 未声明 configChanges 时，旋转（未被 screenOrientation 锁定）、语](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/entry/lesson-94715d0df4c03a8fb5a5.lesson.md)

原来引用 8 张卡；重新归并出：

- [源 Activity 遇未接管的配置变化而重建，目标页面常驻时重放新实例的可见行为，直接弹窗关闭、托管弹窗按存态重显](lessons/lesson-181bcdcb1f9530992b98.md) · 7 张卡 · 新建
- [入口或配置重放会重套应用语言时，先记配置基线，按真实字段变化重放并在分派前更新基线](lessons/lesson-7d9137efa648f45258d2.md) · 1 张卡 · 新建

### 原经验：[Compose Switch 的 thumbContent（如选中时的勾选图标）等显式子内容，在目标原生开关没有对应参数](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/input/lesson-c3a3797da8b412c31aa7.lesson.md)

原来引用 1 张卡；重新归并出：

- [源开关显式提供滑块内容或图样时，目标在滑块内按状态绘制并保留原切换入口](lessons/lesson-0448ee2412c31f08bfc6.md) · 1 张卡 · 新建
- [源端显式指定半粗等字重且 ArkUI 无等值枚举成员时，按源数值设置文字字重](lessons/lesson-c0de9a00fe88fc7798d0.md) · 1 张卡 · 新建

### 原经验：[Compose LazyColumn 默认无滚动条：ArkUI List/Scroll 显式 BarState.Off，](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/scrolling/lesson-29b42ac7502c0f284b9a.lesson.md)

原来引用 1 张卡；重新归并出：

- [Compose M3 省略 progress 或使用浮层式下拉指示器时，自绘线、环或刷新动效，保持源端叠放层级与内容位置](lessons/lesson-a7f81d00f3aefd7cc618.md) · 1 张卡 · 改写库里的 `a7f81d00`
- [Compose 滚动容器无滚动条修饰符或自绘滑块时，关闭 ArkUI 系统条并保留自绘滑块的几何与淡入淡出](lessons/lesson-52c8beaaef61ced0b5c1.md) · 1 张卡 · 新建

### 原经验：[NavHost 的 enter/exit/popEnter/popExit 自定义转场迁到 Navigation：用 c](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/navigation/hosts/lesson-9de3322165e533d6b790.lesson.md)

原来引用 1 张卡；重新归并出：

- [Compose 显式尺寸、内容切换或条目动画，按宿主分别驱动 ArkUI 布局、进退场与位移](lessons/lesson-42c7f16c32da4679ab69.md) · 1 张卡 · 新建
- [NavHost 显式指定进退场时，在 Navigation 接四向自定义转场并绑定参与页的动画状态](lessons/lesson-774e6ceb2527323ab2a8.md) · 1 张卡 · 新建

### 原经验：[layout_marginStart/End 写成 margin 的 start/end 时同一对象各边都用 Lengt](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/sizing/lesson-e3077bf60cfc3f34d0a2.lesson.md)

原来引用 2 张卡；重新归并出：

- [源端使用 start/end 或自动镜像图标时，按实效保留逻辑方向，逻辑边距各边用 LengthMetrics](lessons/lesson-6e07cead3570bb9666cb.md) · 2 张卡 · 新建
- [源端按导航方式给底栏着色或要求内容避让时，用系统底区识别三键，底部留白取两类避让区较大值](lessons/lesson-140933ec3e1105e80eea.md) · 1 张卡 · 新建

### 原经验：[VectorDrawable 转 SVG 时 viewBox 取 viewport、width/height 取显示尺寸](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/resources/lesson-4e306a66aba5f1d76fdf.lesson.md)

原来引用 2 张卡；重新归并出：

- [VectorDrawable 转 SVG 时把源 viewport 写进 viewBox，显示尺寸另取 dp，根 tint 按实际主题与状态覆盖有效绘制](lessons/lesson-e8df5f805130d7c1320c.md) · 2 张卡 · 新建
- [源主题提供状态图时用原图按状态切换，功能映射才用内置控件，主题与控件的其余隐式外观按来源显式实现](lessons/lesson-47785524c7f132ea7efe.md) · 33 张卡 · 改写库里的 `47785524`

### 原经验：[pushPathByName 传参用目标页 instanceof 的类：ArkTS 名义匹配，同形局部类与 JSON 对](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/navigation/parameters/lesson-b714378f18d168bce81c.lesson.md)

原来引用 4 张卡；重新归并出：

- [源端带参路由迁到 ArkUI 且目标用 instanceof 收窄时，发送端复用同一导出类，JSON 入参按字段接](lessons/lesson-1679b4a49c7e9ac23f89.md) · 2 张卡 · 新建
- [源端深链把路径与 query 一起交给各目的页时，鸿蒙壳按每个接收页读的键构造参数再入栈](lessons/lesson-d5bc92e1daf885f43071.md) · 1 张卡 · 新建

### 原经验：[V2 组件成员装饰器裸写（@Local/@Param/@Once/@Event），@BuilderParam 的默认值只](https://github.com/hxy450/fixchain-memory/blob/main/memory/arkts/decorators/lesson-8b145360b447a10d52ef.lesson.md)

原来引用 1 张卡；重新归并出：

- [源端内容插槽可省略时，ArkUI 的 @BuilderParam 字段以匹配签名的 @Builder 引用写默认值](lessons/lesson-0f41de71d17c4f466ce9.md) · 1 张卡 · 新建
- [Android 回调或状态迁入 ArkUI V2 时，@Event 等直接装饰器裸写，共享与监听工厂按参数调用](lessons/lesson-5e28932e2ca3d3cd2190.md) · 1 张卡 · 新建

### 原经验：[页面直接读共享 @ObservedV2 模型的 @Trace 字段，不复制成 @Local 快照再手动同步](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/state/lesson-08c38f950b69e991607d.lesson.md)

原来引用 3 张卡；重新归并出：

- [源端持续观察当前账号或先过账号守卫时，读共享账号，等装载再消费入口，逐回调通过守卫再写](lessons/lesson-d7dcfc800aa6cefa869b.md) · 1 张卡 · 改写库里的 `d7dcfc80`
- [源端持续观察状态或多屏共写同一模型时，ArkUI V2 用同一模型直接渲染，去掉页面内一次性快照](lessons/lesson-ffc0122e1406dbb2b2c3.md) · 2 张卡 · 新建

### 原经验：[底部 tab 的 popUpTo(start){saveState}、外部入口的 CLEAR_TOP，以及进程存活时从桌](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/navigation/back-stack/lesson-39f137ee173e50363f79.lesson.md)

原来引用 2 张卡；重新归并出：

- [入口 Intent 命中已有任务的 CLEAR_TOP 时，在鸿蒙热启动重放入口并清到源端目标](lessons/lesson-240c59c75f253087882f.md) · 2 张卡 · 新建
- [顶级标签切换用非 inclusive 的 popUpTo(起点) 时，索引切换须补上系统返回起点](lessons/lesson-d43b2cd232d8377d4ae3.md) · 1 张卡 · 新建

### 原经验：[源端只在三键导航时给导航栏着色：以 TYPE_SYSTEM 底部避让高度判定导航方式，非手势时用 navigationB](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-8bc258c2833be65f4fcd.lesson.md)

原来引用 1 张卡；重新归并出：

- [源端启用 RTL 且使用逻辑边距或自动镜像图标时，保留 start/end 并按原图标语义启用镜像](lessons/lesson-15f1cd82deb8021eb343.md) · 1 张卡 · 新建
- [源端区分三键与手势导航时保留三键着色，沉浸式主窗手动避让取两类底部区域的较大值](lessons/lesson-445162def1d29b03ee75.md) · 1 张卡 · 新建

### 原经验：[Compose Modifier 链里位于背景之前的内距与 inset 放外层，背景、圆角和裁剪放内层](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/layout/sizing/lesson-5c6217b05bb4c266f254.lesson.md)

原来引用 2 张卡；重新归并出：

- [Compose 留白在背景或裁剪之前时，ArkUI 把留白放到绘制层外，同轴撑满用外层内距或扣减尺寸](lessons/lesson-b1f1c3da431ed0b325d4.md) · 2 张卡 · 新建

### 原经验：[源端在导航目的地内用 LocalLifecycleOwner 观察 ON_STOP/ON_RESUME 时，owner ](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/navigation/hosts/lesson-19dd006e049c3f9d7563.lesson.md)

原来引用 2 张卡；重新归并出：

- [目的地 ON_STOP 涵盖导航离开，源 Activity 销毁无存档就从目标销毁钩子移出写入](lessons/lesson-0cacccf8303461373e8e.md) · 2 张卡 · 新建

### 原经验：[分开单行文本盒与多行行距，不把 Compose lineHeight 同名直映为 ArkUI .lineHeight](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/text/lesson-2a2924aaebbfbea80780.lesson.md)

原来引用 3 张卡；重新归并出：

- [Compose 行高裁剪首尾时，ArkUI 单行用自然高，多行单独校准行距，横向列表按文本实高定尺寸](lessons/lesson-59b384fbf6e7d2aaf48b.md) · 3 张卡 · 新建

### 原经验：[源端 clickable 吞触摸或组件实例带通用属性时显式写 hitTestBehavior：空 onClick 不阻断](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/interaction/lesson-6aeb4924b6d6ee3d15f6.lesson.md)

原来引用 2 张卡；重新归并出：

- [源端叠层按状态和热区分配触摸时，在 ArkUI 实际覆盖节点上设置透传或阻断](lessons/lesson-ba953db15ca4137655bb.md) · 2 张卡 · 新建

### 原经验：[弹窗防穿透的 Block 只放在无子控件的遮罩层，内容面板与根容器保持 Default；改真弹窗 API 后删掉自绘防穿](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/interaction/lesson-cf018b76af68b4c00895.lesson.md)

原来引用 2 张卡；重新归并出：

- [源端遮罩挡住底页、面板子控件可交互时，弹层祖先用 Default，自绘由叶子遮罩拦截，框架模态用内置蒙层](lessons/lesson-afae8d13e00941efe808.md) · 8 张卡 · 改写库里的 `afae8d13`

### 原经验：[侧栏分类页的右侧做成承载全部一级分组的 List + Scroller：点击 scrollToIndex、onScrol](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/list/lesson-7723af3766fb843a2577.lesson.md)

原来引用 2 张卡；重新归并出：

- [源端点索引滚到分组、拖列表回写选中时，用一张列表承载全部分组，隔离程序滚动的中间回调](lessons/lesson-8ff02b1f12fce9c02396.md) · 2 张卡 · 新建

### 原经验：[全屏窗口下先确认路由页的内容原点：已在状态栏 inset 之下就只补源端顶距的剩余部分，背景需延伸到状态栏时在背景节点自](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-c7ee1769ca29abd236d3.lesson.md)

原来引用 1 张卡；重新归并出：

- [Android 透明状态栏下按窗口顶定位的路由页，按实测原点折算前景，在实际绘制节点延伸背景](lessons/lesson-39ce957e164ea4e7d3d9.md) · 1 张卡 · 新建

### 原经验：[执行已批准计划的批次与全量收口时，把替换清单逐行转成本批检查项；横切项与当前批次同等对待，公共门面先建立再搬页面](https://github.com/hxy450/fixchain-memory/blob/main/memory/process/gates/lesson-af15c43279110b3b7692.lesson.md)

原来引用 1 张卡；重新归并出：

- [源端文字 Toast 已列入统一入口的替换清单时，先导出公共门面，再按批替换直调与页内提示并核到归零](lessons/lesson-ad1b8e42cabf5be8d834.md) · 1 张卡 · 新建

### 原经验：[从 apktool 反编译 APK 转资源时，把 $父名__N 内联片段单独分类；库前缀按父名匹配，写后校验输出文件名只](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/resources/lesson-850dc758d337c4780ae9.lesson.md)

原来引用 1 张卡；重新归并出：

- [反编译 APK 出现 `$父名__N` 内联资源时，先按父项取舍，给需保留的编译资源分配合法名](lessons/lesson-b6ecd7528528d14e4b67.md) · 1 张卡 · 新建

### 原经验：[源端给根视图设状态栏高度的顶部 padding 并自绘底色时：目标在页面容器上设 padding 与背景色、系统栏保持透](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/safearea/lesson-baf0ca22a69e7b76f636.lesson.md)

原来引用 1 张卡；重新归并出：

- [源根视图用状态栏 inset 作内边距并铺底色时，鸿蒙沉浸页按内缩后的内容尺寸布局，状态栏透明并由页面铺底](lessons/lesson-cd86fdf31c179f604554.md) · 1 张卡 · 新建

### 原经验：[手写 getString/String.format 的位置参数插入时，不把用户数据作为 String.replace ](https://github.com/hxy450/fixchain-memory/blob/main/memory/arkts/stdlib/lesson-ecbaa1723e2beb9b1aec.lesson.md)

原来引用 1 张卡；重新归并出：

- [源端 getString / String.format 的 %s 字符串参数迁成手写替换时，按原格式串一次做字面插入](lessons/lesson-f84ffa43655030b64721.md) · 1 张卡 · 新建

### 原经验：[resourceManager 代码内取值（字符串、数组、复数、颜色）一律传 $r(...).id 数字重载（HAR 内](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/text/lesson-22432022455bff6f849b.lesson.md)

原来引用 2 张卡；重新归并出：

- [源端按当前配置取文案或色值，ArkTS 代码用所属模块管理器按 ID 取，中间码或字节码 HAR 自身资源 ID 无效时按名取](lessons/lesson-cb26737b8ad48ee774fa.md) · 2 张卡 · 新建

### 原经验：[从图库选图用系统 PhotoViewPicker 并复制进应用目录：一次性处理放缓存，要写进持久配置的复制到 files](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/media/lesson-ad1db0aa0434c2e766fd.lesson.md)

原来引用 2 张卡；重新归并出：

- [源端从相册选图或视频并保存自有文件时，缺整库读授权用系统选择器，持久配置引用 filesDir 中的产物](lessons/lesson-82a564428bd68e8721a3.md) · 1 张卡 · 新建

### 原经验：[源端返回栈靠框架在进程回收后重建（rememberNavController、savedInstanceState、Ac](https://github.com/hxy450/fixchain-memory/blob/main/memory/app/entry/lesson-b0405a29415547485ecb.lesson.md)

原来引用 2 张卡；重新归并出：

- [Android 导航随保留任务重建时，鸿蒙在恢复入口还原整栈与原参数，按导航宿主选系统恢复或手动重放](lessons/lesson-80f9ecab144312465858.md) · 2 张卡 · 新建

### 原经验：[源 Activity 或其基类 onCreate 调 overridePendingTransition(0,0) 时，](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/navigation/hosts/lesson-9886f489045488c8b454.lesson.md)

原来引用 2 张卡；重新归并出：

- [同任务 Activity 转场随路由迁移，双零覆盖关闭当次动画，沿用窗口样式时还原打开与返回的进退场](lessons/lesson-ecf5d71bd0ba9abf26d2.md) · 2 张卡 · 新建

### 原经验：[源端经 TaskStackBuilder.addNextIntentWithParentStack(...).start](https://github.com/hxy450/fixchain-memory/blob/main/memory/ui/navigation/back-stack/lesson-2986423250986124d039.lesson.md)

原来引用 1 张卡；重新归并出：

- [Android 用 TaskStackBuilder 合成任务栈、目标只压一页时，按完整路径清栈重建，从非根页验返回](lessons/lesson-87a49ae6bc4b4bd5eeef.md) · 1 张卡 · 新建
