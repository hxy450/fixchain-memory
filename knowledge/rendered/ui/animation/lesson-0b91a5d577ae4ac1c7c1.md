# MotionLayout 展开/收起迁成状态动画时按 end 约束重算每个控件位置，不沿用展开态顶距

## 何时使用

规格提取写 end 状态几何时，以及界面实现阶段把两个 ConstraintSet 的展开/收起写成 ArkUI 状态动画时

## 适用情境

MotionScene 把顶部卡片收起为高 0、top 对父顶，end 的 Constraint 没有再写展开态的 layout_marginTop；跨卡片上沿的图标按钮收起态只约束 top，下方列表约束在卡片底边。

## 原因

收起态若只改高度和缩放，固定写在容器上的展开态顶距残留，列表整体偏低；跨边按钮沿用展开态偏移，收起并放大后顶出内容区被裁。

## 做法

1. 按 end ConstraintSet 重算收起态每个控件的完整位置：end 里用 <Constraint> 重写了布局（元素上带 android:id、layout_marginStart、layout_marginEnd 之外的任一属性，或带 <Layout> 子元素）而没写 layout_marginTop 的，收起态顶距取 0，不沿用展开态 XML 的值；写成 <ConstraintOverride> 的，以及 <Constraint> 元素自身只带 android:id、子元素只有 <PropertySet>、<Transform>、<Motion> 这类而没有 <Layout> 的，没写的顶距沿用基底（约束集写了 deriveConstraintsFrom 时是那个约束集，否则是布局 XML）；margin、offset 与高度、缩放一起按状态切换。
2. 约束在卡片底边的列表和空态跟着卡片新起点上移；规格写出收起态结果几何（卡片顶距、列表与按钮从哪里开始），不写“列表不变”。
3. 顶对齐父容器的图标按钮按源视图框（不是可见圆）定位，再确认缩放后的外框不超出内容区顶边。

## 可选检查

- 收起、展开两态分别截图，对比列表起点与按钮顶边

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；constraintlayout 2.1.4、2.2.1（ConstraintOverride 一条另比 2.1.0）；material 1.5.0、1.13.0（样式另逐版比 1.6.0–1.14.0）；安卓官方参考文档。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕MotionScene 的 <Constraint> 元素上只要带 android:id、layout_marginStart、layout_marginEnd 之外的任一属性，它的布局、PropertySet、Transform、Motion 四块就都以本元素为准，不再从基底补：没写的 layout_marginTop 等外边距是 0，没写的约束是未设置，没写的 visibility 是 VISIBLE、alpha 是 1、scaleX 和 scaleY 是 1
- 〔做法第 1 步〕MotionScene 加载约束集时先补基底：写了 deriveConstraintsFrom 的从那个约束集补，否则从 MotionLayout 布局 XML 里的 LayoutParams 补；只补本约束集里没有给出的整块（布局、PropertySet、Transform 分别判断），约束集里没提到的控件整个沿用基底
- 〔做法第 1 步〕<ConstraintOverride> 只覆盖元素上写出的属性，没写的属性沿用基底的值；它能覆盖的是尺寸、外边距、bias、可见性、变换这类属性，layout_constraint…_to…Of 连线写在它上面不生效（仍是基底的连线）
- 〔做法第 2 步〕ConstraintLayout 的某一侧外边距只在这一侧有约束时生效（作为本控件与约束目标之间的间距）
- 〔做法第 3 步〕material 的 FloatingActionButton 在 layout_width、layout_height 为 wrap_content 且父容器放得下时，可见直径取 fabCustomSize；fabCustomSize 没设时按 fabSize：mini 为 40dp、normal 为 56dp，缺省 auto 时屏幕宽高 dp 的较大者小于 470 取 mini、否则取 normal（宽高写了固定值或受父容器限制时，直径取两边量得值中较小者）。material 1.7.0 起 Material3 主题的 FAB 样式自带 fabCustomSize（Primary、Secondary、Surface、Tertiary 为 56dp，Small 样式 40dp，Large 96dp，1.13.0 起另有 Medium 80dp），用这些样式时只写 app:fabSize 不改直径（代码调 setSize 会清掉 fabCustomSize）；1.5.0、1.6.0 只有 Large 样式自带（96dp）
- 〔做法第 3 步〕Widget.MaterialComponents.FloatingActionButton（MaterialComponents 主题的缺省 FAB 样式，Material3 的 FAB 样式继承它）设 ensureMinTouchTargetSize=true：布局和样式没另设、useCompatPadding 为缺省 false 时（Android 5.0 起），直径 40dp 的 mini FAB 四周各补 4dp 透明内边距，View 量出来是 48dp 见方、可见圆在正中；56dp 的不补
- 〔做法第 3 步〕ensureMinTouchTargetSize 在代码里缺省为 false，Widget.Design.FloatingActionButton（主题没设 floatingActionButtonStyle 时的缺省样式）也没有设它：此时 FAB 不为触摸目标补内边距；useCompatPadding=true 时 View 还要算上阴影内边距，比直径大
- 〔做法第 3 步〕图标按钮样式 Widget.Material3.Button.IconButton（material 1.5.0–1.14.0 所查各版相同）：内边距 10dp、iconSize 20dp、四周 inset 4dp（背景只画在 inset 以内）、高度 minHeight 48dp；无文字、没另设宽高和这些属性时视图为 48dp 见方，带底色或描边的可见容器为 40dp 见方
- 〔做法第 3 步〕View 的缩放和旋转默认绕视图中心（没设 pivot 时）：高 48dp 的视图放大到 1.1 倍时，上下各向外超出 2.4dp
- 〔做法第 1、3 步〕ArkUI 的 scale(value: ScaleOptions) 缩放比例默认 1、缩放中心默认 centerX 与 centerY 都是 50%（组件中心）
- 〔做法第 1 步〕ArkUI 的 offset 只在绘制时挪位置，不影响父组件布局；margin 在计算位置时算作组件尺寸的一部分，会影响布局位置
- 〔做法第 1 步〕ArkUI 的属性动画 .animation(value: AnimateParam) 只对写在它前面的属性生效，写在它后面的属性变化直接跳到目标值；animateTo 闭包里改状态引起的变化由系统插入过渡
- 〔做法第 1、3 步〕ArkUI 组件默认不裁剪超出自身范围的子组件（clip 默认 false），高度收成 0 的容器里的内容仍可能画出来
