# MotionScene 终态的 <Constraint> 带 layout_* 时整组替换布局参数，未重写的 margin 为 0

## 何时使用

规格提取阶段把 MotionLayout 两态翻成目标实现契约时；界面实现阶段确定终态各控件尺寸、外边距与缩放时

## 适用情境

源端 MotionScene 的某个 ConstraintSet 用整组接管布局参数的 <Constraint> 重写视图（标签上写了 android:id、layout_marginStart、layout_marginEnd 以外的任一属性，常见是 layout_*，只写 visibility、alpha 这类也算；或带 <Layout> 子标签），布局 XML 里该视图原本带 layout_margin*；目标用状态动画实现两态。

## 例外与边界

- 用 <ConstraintOverride> 改属性时是在原布局参数上叠加，未写的 margin 沿用（它的属性表里没有 layout_constraint*_to*Of 这类约束连接属性，写了不生效）；<Constraint> 标签上除 android:id、layout_marginStart、layout_marginEnd 外没写属性、也没有 <Layout> 子标签时，布局参数同样整组沿用（这时标签上写的 marginStart/End 反被沿用来的值盖掉）。沿用的来源是 deriveConstraintsFrom 所指的 ConstraintSet，没写时是布局 XML；deriveConstraintsFrom 不会把父集合的布局参数并进整组接管的 <Constraint>

## 原因

把终态理解成“布局沿用、只改某个属性”，会让起始态 margin 常驻，或漏掉 margin 归零带来的尺寸变化，终态位置偏移、放大效果丢失。

## 做法

1. 按终态自己的 <Constraint> 重算每个控件的宽高、外边距和位置：整组替换时未重写的 layout_margin* 按 0；0dp 视图换算出两态实际 dp，规格分两态列出尺寸、margin、rotation、scale、alpha，不写“约束与布局相同”。
2. 起始态 margin 写成随状态切换（终态 0），与高度、缩放放进同一个 animateTo；终态内容尺寸与初态不同就由同一状态变量同时驱动 scale（终态/初态），再次触发一起还原。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 constraintlayout 2.2.1、2.2.2、2.1.0 源码包与 aar；constraintlayout-core 1.0.0、1.1.1、1.1.2 源码包。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕ConstraintLayout 2.1.0、2.2.1、2.2.2 中，MotionScene 的 <Constraint> 标签上只要有 android:id、layout_marginStart、layout_marginEnd 以外的任一属性（layout_*、android:visibility、android:alpha、android:rotation 等都算），Layout、PropertySet、Transform、Motion 四组参数就全部以本标签为准：组内没写的取库默认值，不从布局 XML 或父集合合并
- 〔做法第 1 步〕整组接管后 Layout 组没写的取默认值：layout_margin*（含 Start、End）为 0，layout_width、layout_height 为 0（即 0dp），约束全部未设，bias 0.5；只写 alpha 或 visibility 的 <Constraint> 因此会连宽高和约束一起丢掉
- 〔做法第 1 步〕整组接管后 PropertySet、Transform 组没写的也取默认值：visibility 为 VISIBLE、alpha 为 1、rotation/rotationX/rotationY 为 0、scaleX/scaleY 为 1、translation 为 0；布局 XML 上写的 android:alpha、android:rotation 等不沿用
- 〔例外与边界〕<Constraint> 标签上只写 android:id、改用 <Layout>、<PropertySet>、<Transform>、<Motion> 子标签时，只有写了子标签的那一组被替换（组内没写的取默认值），其余组沿用；标签上只多写 layout_marginStart/End 时不算接管，沿用来的布局参数会盖掉这两个值
- 〔例外与边界〕<ConstraintOverride> 的四组参数先整组沿用父集合或布局 XML，再只叠加标签上写出、且在 ConstraintOverride 属性表里的属性；layout_constraint*_to*Of、layout_constraintCircle 这类约束连接属性不在表里，写了不生效
- 〔例外与边界〕ConstraintSet 的 deriveConstraintsFrom 指定沿用来源（可逐级派生）；没写时来源是布局 XML 里各子视图的参数。沿用按组进行，只补当前集合没有接管的组
- 〔做法第 1 步〕ConstraintLayout 的 0dp（MATCH_CONSTRAINT）在没另设 layout_constraintWidth/Height 的 default=wrap、percent，也没设 layout_constraintDimensionRatio 时：该方向两侧都有约束则占满约束之间的可用空间（受 min、max 限制，同一条链里的多个 0dp 按权重分）；只有一侧有约束或两侧都没有时没有可占的区间，按 0（另设了 min 的取 min）。margin 只施加在有约束的那一侧；类注释写 margin 只能为 0 或正数，但 2.1.0、2.2.1、2.2.2 的代码没有把负值截成 0，负值照样参与求解
- 〔做法第 2 步〕MotionScene 的 <Transition> 没写 motion:duration 时时长取 <MotionScene> 的 defaultDuration，两处和代码都没设时是 400ms；没写 motionInterpolator 时，代码或点击触发的过渡用 AccelerateDecelerateInterpolator（easeInOut）推进
- 〔做法第 2 步〕ArkUI 用 this.getUIContext().animateTo(value: AnimateParam, event: () => void) 对闭包内状态变化引起的界面差异做动画；AnimateParam.duration 默认 1000ms、curve 默认 Curve.EaseInOut；全局 animateTo 自 API 18 起废弃
- 〔做法第 2 步〕ArkUI 的 margin、width、height 是布局属性，改变会重新布局；scale、rotate 是对布局结果做的图形变换，改变不触发重新布局（占位不变）。scale(value: ScaleOptions) 的中心默认 centerX、centerY 为 '50%'
