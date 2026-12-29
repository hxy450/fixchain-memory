# ShimmerFrameLayout 的 alpha 作用在内容自身：用 DST_IN 渐变遮罩，不叠白色高光层

## 何时使用

规格提取与界面实现阶段，为源端 facebook Shimmer 微光效果决定合成方式、渐变色标与时序时

## 适用情境

源布局用 ShimmerFrameLayout（shimmer_base_alpha、shimmer_highlight_alpha 等属性）包住卡片或行内容，未开 shimmer_colored；ArkUI 没有对应组件，需要自绘扫动动画。

## 例外与边界

- 布局开了 shimmer_colored 时库改用 SRC_IN 合成：shimmer_clip_to_children 为默认 true 时，内容颜色被换成 base/highlight 颜色，结果透明度 = 内容透明度 × 该处颜色的透明度（默认 base 为 30% 白，高亮带外内容只剩约三成不透明度），不是在原内容上叠色；设为 false 时库在子内容之上直接画这层渐变、不按内容形状裁。不论该开关取值，base 段颜色只从 shimmer_base_color 取 RGB、它自带的 alpha 被丢弃（写不透明底色也一样），透明度按 shimmer_base_alpha（未写时 0.3）取。按这一合成方式处理，不套 DST_IN 透明度遮罩

## 原因

库用渐变遮罩按 DST_IN 改内容自身的透明度；按属性名写成“高光扫过”会叠一层色块盖住内容，停顿期也不撤。ArkUI 渐变 colors 的第二项是色标位置而不是透明度，把透明度填在那里颜色仍不透明。

## 做法

1. 内容容器写 .blendMode(BlendMode.SRC_OVER, BlendApplyType.OFFSCREEN)，.overlay() 放与内容实测等大的渐变层并写 .blendMode(BlendMode.DST_IN)、hitTestBehavior(HitTestMode.None)，渐变沿扫动方向从内容一侧外移到另一侧外。base_alpha 小于 1 时（平移出去后盖不到的部分没有文档保证按 base_alpha 显示）改为层固定不动、linearGradient 写 angle: 90，用 createAnimator 的 onFrame 按缓动进度 f（0→1，right_to_left 时取 1−f）逐帧重算 colors：第 2 步的四个位置各加 (2f−1)·(w+h·tan(tilt))/w（w、h 为内容实测宽高，tilt 库默认 20 度），只保留落在 (0,1) 内的色标，并在 0 和 1 处按这条分段线性的透明度曲线各补一个插值色标（竖直扫动时 angle: 180、w 与 h 对调）。
2. colors 每项是 [颜色, 位置]：透明度写进颜色的 alpha（黑色，按 base、highlight、highlight、base 取 base_alpha 与 highlight_alpha）；线性形状的四个位置依次为 max((1-intensity-dropoff)/2,0)、max((1-intensity-0.001)/2,0)、min((1+intensity+0.001)/2,1)、min((1+intensity+dropoff)/2,1)（shimmer 0.5.0）。
3. 时序（shimmer 0.5.0）：单向扫一次历时 duration+repeat_delay，按缓入缓出推进，repeat_mode=reverse 时下一次反向扫回；不写成扫 duration 后静止 repeat_delay。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 shimmer 0.5.0 源码包；框架源码 android-16.0.0_r1（AOSP）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕shimmer 0.5.0 在布局、style、主题都没写对应的 shimmer_* 属性、代码也没另设 Shimmer 时的默认值：base_alpha 0.3、highlight_alpha 1、intensity 0、dropoff 0.5、tilt 20 度、duration 1000ms、repeat_delay 0、repeat_mode restart、无限重复、方向 left_to_right、形状 linear、auto_start 与 clip_to_children 为 true、colored 为 false
- 〔原因〕alpha 模式（未开 shimmer_colored）下，不论 clip_to_children 取值，只有 alpha 起作用的渐变都按 PorterDuff DST_IN 绘制。clip_to_children 没另设（默认 true）时库给整个控件开硬件层，先画内容再画渐变：结果透明度 = 内容透明度 × 渐变透明度，内容颜色不变；设为 false 时不开这一层，同样的 DST_IN 直接作用在当前画布已有的像素上，范围不限于子内容
- 〔做法第 1 步〕遮罩每帧画满整个视图，渐变用 TileMode.CLAMP：alpha 模式下高亮带以外（含带还没进入、已经离开时）整块内容都按渐变边缘色的 base_alpha 显示
- 〔做法第 1 步〕扫动位移（w、h 为视图宽高，T=tan(tilt)）：left_to_right 时 dx 从 -(w+T·h) 到 +(w+T·h)，right_to_left 反向；top_to_bottom 时 dy 从 -(h+T·w) 到 +(h+T·w)，bottom_to_top 反向。渐变先绕视图中心旋转 tilt 度（正值顺时针）再平移
- 〔做法第 1 步〕ArkUI blendMode(value: BlendMode, type?: BlendApplyType) 自 API 11 起：DST_IN 为 r = d × sa，SRC_IN 为 r = s × da；BlendApplyType.OFFSCREEN 建当前组件大小的离屏画布，把组件连同子组件画进去再与下方混合（默认 FAST 不离屏）
- 〔做法第 1 步〕overlay 浮层默认阻塞下方组件的交互；HitTestMode.None 的节点自身不响应触摸测试，也不阻塞子节点、兄弟节点和祖先节点。overlay 不传 options 时按 TopStart 对齐
- 〔做法第 1 步〕用 CustomBuilder 设置的 overlay，浮层内容在页面刷新时会销毁并重新创建；文档对频繁刷新的场景推荐改用 ComponentContent 方式设置浮层
- 〔做法第 1 步〕逐帧回调用 this.getUIContext().createAnimator(options: AnimatorOptions): AnimatorResult（API 10 起；AnimatorOptions、AnimatorResult 从 @kit.ArkUI 导入）：options 的 duration、easing、delay、fill、direction、iterations、begin、end 都是必填，iterations 为 -1 表示无限次；给返回对象设 onFrame: (progress: number) => void（API 12 起）后调 play()，回调按帧给出 begin 到 end 的插值
- 〔做法第 2 步〕linear 形状的渐变从 (0,0) 到 (宽,0)（竖直方向扫动时到 (0,高)），宽高取 fixed_width/height，未设时为视图宽高乘 width/height_ratio（默认 1）；颜色依次 base、highlight、highlight、base，四个位置为 max((1-intensity-dropoff)/2,0)、max((1-intensity-0.001)/2,0)、min((1+intensity+0.001)/2,1)、min((1+intensity+dropoff)/2,1)
- 〔做法第 2 步〕radial 形状是径向渐变：圆心 (宽/2, 高/2)、半径 max(宽,高)/√2，宽高取法同 linear（fixed_width/height，未设时为视图宽高乘 width/height_ratio；都没另设时圆心即视图中心）；颜色依次 highlight、highlight、base、base，位置 0、min(intensity,1)、min(intensity+dropoff,1)、1
- 〔做法第 2 步〕ArkUI linearGradient 的 angle 默认 180（从上到下），0 度从下往上、顺时针为正，从左到右要写 angle: 90 或 direction: GradientDirection.Right；colors 每项为 [ResourceColor, 0~1 的位置]，位置比前一项小时按前一项处理
- 〔做法第 3 步〕扫动进度取 ValueAnimator 的 getAnimatedFraction（插值后的值），一个周期时长是 duration+repeat_delay，位移在整个周期内走完、中间没有停顿；库没另设插值器，用 ValueAnimator 默认的 AccelerateDecelerate：cos((t+1)π)/2+0.5；repeat_mode=reverse 时奇数轮进度反向
- 〔做法第 3 步〕ArkUI 可用 curves.customCurve((t) => Math.cos((t + 1) * Math.PI) / 2 + 0.5)（API 10 起，从 @kit.ArkUI 导入 curves）复现安卓的缓入缓出；AnimateParam.iterations 为 -1 表示无限次，PlayMode.Alternate 为正反交替
- 〔例外与边界〕colored 模式（shimmer_colored=true）下，布局、style、主题都没写颜色与透明度属性时 base 为 30% 白（0x4CFFFFFF）、highlight 为不透明白；shimmer_base_color 只取 RGB、透明度仍由 base_alpha 决定，shimmer_highlight_color 连同透明度整个替换 highlight_alpha 的结果；这两个颜色属性只在 colored 模式下读取
