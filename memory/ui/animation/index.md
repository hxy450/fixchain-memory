# ui/animation

动画：Compose 显隐、内容切换、容器尺寸与列表条目动画到 ArkUI animateTo、TransitionEffect 的落实（含 Crossfade 新旧两支互补淡变），帧时钟动画改自驱帧循环时的进度计算、刷新节奏与前后台追平；View 体系 fade、startAnimation、动画辅助类与 Fragment setCustomAnimations 的显隐与切换过渡（含动画结束才切显隐的顺序）；条件块改常驻折叠容器时的节点归属，两层共享元素转场到 geometryTransition 的配对；动画矢量形变见 graphics，Activity 与 NavHost 页面转场见 navigation/hosts

[上一级](../index.md)

## 本级经验

- [Compose Crossfade 切换同一位置的图标或内容时，新旧两支同时互补淡变，不用 if/else 直切](lesson-96560a11e52523dff085.lesson.md)
  - 时机：界面实现阶段，把 Compose Crossfade(targetState) 包住的状态分支（如播放与暂停图标）转成 ArkUI 时
  - 情境：源端用 Crossfade(targetState = 状态) { state -&gt; if (state) A else B } 在同一位置切换两个图标或内容块，只做透明度过渡、没有位移或尺寸动画；目标准备按状态 if/else 二选一渲染，点击回调与按钮标签随状态取值。
- [Compose 的显隐、内容切换、尺寸与条目位移动画（AnimatedVisibility expand/shrink、AnimatedContent + SizeTransform、animateContentSize、animateItem）逐项落为 ArkUI 动画，不以透明度渐变或直切代替](lesson-a4e6bcfb28597691c028.lesson.md)
  - 时机：规格提取与界面实现阶段，把 Compose 显隐、内容切换、容器尺寸与列表条目的动画翻译成 ArkUI 时；规格已写“animateTo 高度过渡 / expandVertically 等价”而准备换成其他转场时
  - 情境：源端用 AnimatedVisibility(enter = expandVertically, exit = shrinkVertically)、AnimatedContent(transitionSpec … using SizeTransform)、Modifier.animateContentSize，或 LazyColumn/LazyRow 条目上的 Modifier.animateItem()；目标用 if/else 条件渲染、TransitionEffect 与 animateTo 实现；流程允许把视觉差异登记为近似或留给后续核验。 源端 AnimatedVisibility 没写 enter/exit 时默认就是淡入加展开、收起加淡出（Column 内为 expandVertically / shrinkVertically，Row 内为 expandHorizontally / shrinkHorizontally，其余为 expandIn / shrinkOut），同样属于本条。
  - 例外：决策记录以编号批准省略该动画，并写明差异验收；源端显式只写 fadeIn / fadeOut（没有 expand、shrink、slide，也没有 animateContentSize、SizeTransform）时，源端本就只做透明度变化、容器尺寸随之直接变化，目标端挂透明度转场就是对的，不额外加高度或位移动画
- [MotionScene 终态的 &lt;Constraint&gt; 带 layout_* 时整组替换布局参数，未重写的 margin 为 0](lesson-6ce33b66ae504bbde1ad.lesson.md)
  - 时机：规格提取阶段把 MotionLayout 两态翻成目标实现契约时；界面实现阶段确定终态各控件尺寸、外边距与缩放时
  - 情境：源端 MotionScene 的某个 ConstraintSet 用整组接管布局参数的 &lt;Constraint&gt; 重写视图（标签上写了 android:id、layout_marginStart、layout_marginEnd 以外的任一属性，常见是 layout_*，只写 visibility、alpha 这类也算；或带 &lt;Layout&gt; 子标签），布局 XML 里该视图原本带 layout_margin*；目标用状态动画实现两态。
  - 例外：用 &lt;ConstraintOverride&gt; 改属性时是在原布局参数上叠加，未写的 margin 沿用（它的属性表里没有 layout_constraint*_to*Of 这类约束连接属性，写了不生效）；&lt;Constraint&gt; 标签上除 android:id、layout_marginStart、layout_marginEnd 外没写属性、也没有 &lt;Layout&gt; 子标签时，布局参数同样整组沿用（这时标签上写的 marginStart/End 反被沿用来的值盖掉）。沿用的来源是 deriveConstraintsFrom 所指的 ConstraintSet，没写时是布局 XML；deriveConstraintsFrom 不会把父集合的布局参数并进整组接管的 &lt;Constraint&gt;
- [View 动画调用（fade、startAnimation、setCustomAnimations）按行为迁移：取源动画资源与时长，动画结束才切显隐](lesson-284e67e299e71fc63095.lesson.md)
  - 时机：实现与接线阶段，为源端用 View 动画完成的行显隐、列表项进入详情、Fragment 切换等状态变化选择 ArkUI 过渡时；规格提取阶段为导航与显隐验收项登记转场契约时
  - 情境：源端在置 VISIBLE/GONE 或 replace Fragment 前后调用自有动画辅助类（淡入淡出、缩放进入详情）、View.startAnimation 或 FragmentTransaction.setCustomAnimations，动画取 res/anim 资源、config_mediumAnimTime 等平台时长或代码常量，常在动画结束回调里才切 visibility；目标用 if 条件渲染与 Navigation/NavDestination，未写 transition、animateTo 或 customTransition。
  - 例外：决策记录以编号批准省略该动画并写明差异验收；第 3 步“事务没有设动画”要连 Fragment 本身一起看：事务没调 setCustomAnimations、setTransition，但 Fragment 自己设了进入或退出 Transition（setEnterTransition、setExitTransition 等）或覆写 onCreateAnimator 返回了动画的，切换时仍有动画，按第 1 步取这些动画迁移，不关闭转场
- [sharedBounds 包住 sharedElement 的两层共享转场，每端只挂一个 geometryTransition（外层容器），不逐层各配一对](lesson-cf45ff2e03a84ab1a0a4.lesson.md)
  - 时机：界面实现与规格提取阶段，把 Compose SharedTransitionLayout 内 sharedBounds 包住 sharedElement、两层 key 不同的共享转场落为 ArkUI geometryTransition，确定每端挂几个配对键、挂在哪个节点时
  - 情境：源端在 SharedTransitionLayout 内用 sharedBounds("${id}-bounds") 包住带 sharedElement(id) 的内容，两层 key 不同，列表卡与同页详情浮层两端各有这两层；目标用同页条件浮层加 geometryTransition 做展开和收起，规格页面结构一节可能把源端两层 key 原样列出。
- [wrap_content 容器做高度收起展开动画时，稳态保持自适应，只在过渡期写数值高度](lesson-9b4d4850e438a71590eb.lesson.md)
  - 时机：界面实现阶段，把带高度收起/展开动画的 wrap_content 容器（如 MotionLayout 两态卡片）写成 ArkUI 高度约束时
  - 情境：源视图 layout_height 为 wrap_content、内容会随数据变化，另一状态把高度压到 0；目标为了让高度可插值，准备用 onAreaChange 实测值给容器写数值高度。
- [为自绘播放器定矢量动画数据结构时，连静态填充描边与组层级一起承载](lesson-a353e95580d827cf632a.lesson.md)
  - 时机：动画矢量迁移阶段，派工者固定数据结构、转换者生成数据、播放器实现者按它绘制时
  - 情境：源端 animated-vector 内嵌的 vector 带逐 path 的 fillColor、strokeColor、alpha（多为 ?attr 主题色）和带 pivot、初始位移或缩放的具名 group；目标不用现成动画格式，用自定义数据结构加 Canvas 播放器重画。
- [帧时钟动画（Animatable、ValueAnimator）改自驱 ticker 时，时间分数取“当前帧时间 − 起始时间”再套源端插值：后台停帧、回前台按真实流逝追平（无限重复的 Animator 除外），不钳制单次增量](lesson-6d6ba721c81206d45fbe.lesson.md)
  - 时机：计时或动画引擎的规格与实现阶段，把 Animatable.animateTo(tween)、ValueAnimator/ObjectAnimator 等由帧时钟驱动的进度改写为 setInterval、displaySync、postFrameCallback 等自驱 ticker，确定进度曲线、刷新周期与退后台、回前台的时间推进时
  - 情境：源端进度由 Compose Animatable.animateTo(tween(duration, easing)) 一类帧时钟动画驱动，或由 Android ValueAnimator/ObjectAnimator 逐帧写入绘制用的进度字段；插值曲线可能显式设置，也可能取框架默认。Compose 的帧时钟随宿主 ON_STOP 暂停、ON_START 恢复（只到 ON_PAUSE 时不暂停）；ValueAnimator 不随生命周期暂停，只有无限重复的 Animator 自 Android 13 起在应用窗口全部不可见一段时间后（Android 13 为 10s，14 起 1s）被暂停，恢复时扣除暂停时长、不追平后台时间；目标没有可直接复用的同语义帧时钟，自写 ticker 复刻进度推进与前后台切换。同一应用可能另有后台 Worker 以固定周期（如 tickerFlow + elapsedRealtime）推进，其周期与补偿方式不属于前台动画。 「回前台按真实流逝追平」针对按帧时间减起始时间算播放时间的源端（Compose 帧时钟、有限时长的 Animator）；源端是无限重复的 Animator 并被系统后台暂停时，源端恢复后把暂停时长从进度里扣掉、不追平，目标端恢复时把起始时间后移同样的时长，不按本条追平。也包括系统托管播放的动画（如 AnimatedVectorDrawableCompat，应用代码不管理前后台）改由 setInterval 等自驱循环向 CanvasRenderingContext2D 逐帧重绘。
- [把 AnimatedVisibility 等条件块改成常驻折叠容器时，只把源 lambda 内的节点放进容器，lambda 外的兄弟留在容器外常驻](lesson-fef54f39225a043ac692.lesson.md)
  - 时机：界面实现阶段，把源端条件显隐块（AnimatedVisibility、if 块）转写为显式宽/高 0↔内容加 clip(true) 的常驻折叠容器，决定哪些兄弟节点放进容器、展开尺寸怎样确定时
  - 情境：源端同一行里既有常驻节点，又有只包住其中一部分兄弟的 AnimatedVisibility 或条件块；目标用常驻容器配显式宽/高 0↔内容、clip(true) 实现显隐，展开尺寸按容器内节点手算成常量。
