# ShimmerFrameLayout 的 alpha 作用在内容自身：用 DST_IN 渐变遮罩，不叠白色高光层

ID：`lesson-45bc30cff22f0d1136e0` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-88135494aacf1f250647](../../../store/cases/case-88135494aacf1f250647/57a228c46065a7d4ca1042724b54d2edcb059190eb5cc778ca4603c76f05e495.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`57a228c46065a7d4ca1042724b54d2edcb059190eb5cc778ca4603c76f05e495`
