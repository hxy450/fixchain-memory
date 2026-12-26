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
- [MotionLayout 展开/收起迁成状态动画时按 end 约束重算每个控件位置，不沿用展开态顶距](lesson-0b91a5d577ae4ac1c7c1.lesson.md)
  - 时机：规格提取写 end 状态几何时，以及界面实现阶段把两个 ConstraintSet 的展开/收起写成 ArkUI 状态动画时
  - 情境：MotionScene 把顶部卡片收起为高 0、top 对父顶，end 的 Constraint 没有再写展开态的 layout_marginTop；跨卡片上沿的图标按钮收起态只约束 top，下方列表约束在卡片底边。
- [View 动画调用（fade、startAnimation、setCustomAnimations）按行为迁移：取源动画资源与时长，动画结束才切显隐](lesson-284e67e299e71fc63095.lesson.md)
  - 时机：实现与接线阶段，为源端用 View 动画完成的行显隐、列表项进入详情、Fragment 切换等状态变化选择 ArkUI 过渡时；规格提取阶段为导航与显隐验收项登记转场契约时
  - 情境：源端在置 VISIBLE/GONE 或 replace Fragment 前后调用自有动画辅助类（淡入淡出、缩放进入详情）、View.startAnimation 或 FragmentTransaction.setCustomAnimations，动画取 res/anim 资源、config_mediumAnimTime 等平台时长或代码常量，常在动画结束回调里才切 visibility；目标用 if 条件渲染与 Navigation/NavDestination，未写 transition、animateTo 或 customTransition。
  - 例外：决策记录以编号批准省略该动画并写明差异验收；第 3 步“事务没有设动画”要连 Fragment 本身一起看：事务没调 setCustomAnimations、setTransition，但 Fragment 自己设了进入或退出 Transition（setEnterTransition、setExitTransition 等）或覆写 onCreateAnimator 返回了动画的，切换时仍有动画，按第 1 步取这些动画迁移，不关闭转场
- [sharedBounds 包住 sharedElement 的两层共享转场，每端只挂一个 geometryTransition（外层容器），不逐层各配一对](lesson-cf45ff2e03a84ab1a0a4.lesson.md)
  - 时机：界面实现与规格提取阶段，把 Compose SharedTransitionLayout 内 sharedBounds 包住 sharedElement、两层 key 不同的共享转场落为 ArkUI geometryTransition，确定每端挂几个配对键、挂在哪个节点时
  - 情境：源端在 SharedTransitionLayout 内用 sharedBounds("${id}-bounds") 包住带 sharedElement(id) 的内容，两层 key 不同，列表卡与同页详情浮层两端各有这两层；目标用同页条件浮层加 geometryTransition 做展开和收起，规格页面结构一节可能把源端两层 key 原样列出。
- [帧时钟动画（Animatable、ValueAnimator）改自驱 ticker 时，时间分数取“当前帧时间 − 起始时间”再套源端插值：后台停帧、回前台按真实流逝追平（无限重复的 Animator 除外），不钳制单次增量](lesson-6d6ba721c81206d45fbe.lesson.md)
  - 时机：计时或动画引擎的规格与实现阶段，把 Animatable.animateTo(tween)、ValueAnimator/ObjectAnimator 等由帧时钟驱动的进度改写为 setInterval、displaySync、postFrameCallback 等自驱 ticker，确定进度曲线、刷新周期与退后台、回前台的时间推进时
  - 情境：源端进度由 Compose Animatable.animateTo(tween(duration, easing)) 一类帧时钟动画驱动，或由 Android ValueAnimator/ObjectAnimator 逐帧写入绘制用的进度字段；插值曲线可能显式设置，也可能取框架默认。Compose 的帧时钟随宿主 ON_STOP 暂停、ON_START 恢复（只到 ON_PAUSE 时不暂停）；ValueAnimator 不随生命周期暂停，只有无限重复的 Animator 自 Android 13 起在应用窗口全部不可见一段时间后（Android 13 为 10s，14 起 1s）被暂停，恢复时扣除暂停时长、不追平后台时间；目标没有可直接复用的同语义帧时钟，自写 ticker 复刻进度推进与前后台切换。同一应用可能另有后台 Worker 以固定周期（如 tickerFlow + elapsedRealtime）推进，其周期与补偿方式不属于前台动画。 「回前台按真实流逝追平」针对按帧时间减起始时间算播放时间的源端（Compose 帧时钟、有限时长的 Animator）；源端是无限重复的 Animator 并被系统后台暂停时，源端恢复后把暂停时长从进度里扣掉、不追平，目标端恢复时把起始时间后移同样的时长，不按本条追平。
- [把 AnimatedVisibility 等条件块改成常驻折叠容器时，只把源 lambda 内的节点放进容器，lambda 外的兄弟留在容器外常驻](lesson-fef54f39225a043ac692.lesson.md)
  - 时机：界面实现阶段，把源端条件显隐块（AnimatedVisibility、if 块）转写为显式宽/高 0↔内容加 clip(true) 的常驻折叠容器，决定哪些兄弟节点放进容器、展开尺寸怎样确定时
  - 情境：源端同一行里既有常驻节点，又有只包住其中一部分兄弟的 AnimatedVisibility 或条件块；目标用常驻容器配显式宽/高 0↔内容、clip(true) 实现显隐，展开尺寸按容器内节点手算成常量。
- [源端 wrap_content 容器要做收起/展开高度动画：数值高度只在动画期间用，展开态保持 'auto'](lesson-2cac1a273e9a110be1e8.lesson.md)
  - 时机：界面实现阶段，为需要收起/展开高度动画、而静止时按内容定高的卡片决定 height 写法时
  - 情境：源容器 layout_height 是 wrap_content、内容行数随数据变化，另有 MotionLayout 等动画把高度收到 0；目标准备用 onAreaChange 量高度，再作为数值喂给同一组件的 .height()。
- [源端用 facebook shimmer 默认透明度高光时：做内容透明度遮罩扫动，不叠白色亮带、扫完不停顿](lesson-3d2b96ee748d17c80292.lesson.md)
  - 时机：规格提取与界面实现阶段，把 com.facebook.shimmer 的 ShimmerFrameLayout 翻成自绘动画时
  - 情境：工程里只有 com.facebook.shimmer 依赖和 base_alpha、highlight_alpha、duration、repeat_delay、repeat_mode 等属性值，渲染方式与时间曲线在库内；目标需要自绘替代。
  - 例外：布局写 shimmer_colored="true" 或代码用 Shimmer.ColorHighlightBuilder 时是颜色高光：库用 SRC_IN 合成，内容原来的颜色被渐变色替换，结果透明度是渐变 alpha 乘内容 alpha，不套本条的透明度遮罩
- [自写 animated-vector 播放器、同一目标同一属性有多段 objectAnimator 时：按当前时刻取已开始中最晚的那段](lesson-44f69b70c0ec5f73391d.lesson.md)
  - 时机：界面实现阶段，编写按时间对 animated-vector 关键帧求值的播放器、决定某时刻用哪一段动画器时
  - 情境：源 animator set 里同一 target、同一 propertyName 有多个 startOffset 不同的 objectAnimator（书写顺序可能与时间顺序不一致），数值、颜色、pathData 各段带自己的 interpolator；目标没有等价组件，自写取值。
