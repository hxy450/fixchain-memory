# 源端用 Lottie 播放动画（View 动画层或 Compose 插画）时接入 @ohos/lottie 并迁移 JSON，按源端播放方式播放，不以静态图替代

ID：`lesson-ea55fe23fea47c1cfca3` · 版本：5

[本主题](index.md)

## 何时使用

界面实现阶段，转换含 LottieAnimationView、setAnimation("json/...") 或 Compose LottieAnimation 的页面头图、背景、空态与错误态插画时；规格提取与共享组件派工阶段描述这类插画时

## 适用情境

Android 页面在静态背景 ImageView 之上叠加 LottieAnimationView，代码按天气、昼夜等状态选择 assets/json 中的动画文件；或 Compose 共享空态、错误态组件用 rememberLottieComposition 加载 res/raw 动画，以 isPlaying = true、iterations = IterateForever 自动循环播放。目标工程可能尚无 lottie 依赖，静态兜底图或同名静态图标已迁移，动画 JSON 可能已在目标资源里。

## 例外与边界

- 接入动画时保留源端的播放方式和来源：布局里的 lottie_autoPlay、lottie_loop（以及代码里对播放、循环次数的设置）决定是否自动播放、是否循环，不要一律改成自动循环；动画文件按源端 lottie_fileName、lottie_rawRes、lottie_url 或 setAnimation 实际指向的那一份迁移
- 已迁移的静态背景图保留在动画层下面作为兜底，不因接入动画而删掉

## 原因

只迁静态兜底图、不接动画层，页面在所有状态下都显示同一张静态图，与源端的动态头图明显不符，且不会被编译或结构检查发现。来源中转换者读到 LottieAnimationView 叠层与 setBgAnimationByStatus 调用，派工还要求检测到动画信号时转入动画迁移流程，输出仍只有一张静态图，没有依赖、没有迁移 JSON、没有占位，报告也没提动画层；返修重建又改成固定夜景图，直到后来补上 lottie 组件。共享组件或页面规格只写“空态占位”“错误图标”、不写动画资源与播放方式时，实现者会选静态图；依赖暂缺时把已写好的动画实现退回静态图并登记占位，依赖装好后没人回填，静态图留到交付。

## 做法

1. 看到 LottieAnimationView、setAnimation("json/...") 或 Compose LottieAnimation 时，在 oh-package.json5 接入 @ohos/lottie，把源端实际引用的动画文件迁入工程，在 Canvas 就绪后加载，自动播放与循环照源端设置（Compose 看 isPlaying 与 iterations，两者都不传时是自动播放一遍；@ohos/lottie 的 loop、autoplay 不传时都为 true：源端只播一遍时显式传 loop: false，Compose 的 iterations 为有限的 N（N>1）时传 loop: N−1，LottieAnimationView 的 repeatCount 为正数 n 时传 loop: n；Compose 的 iterations 为 IterateForever、LottieAnimationView 的 lottie_loop 为 true 或 repeatCount 为 INFINITE（-1）时不传 loop 或传 loop: true，不把 -1 照抄成 loop；源端不自动播放时传 autoplay: false），画布宽高取源端动画区的尺寸；按状态选文件的复刻选择表；静态图只作加载前或失败时的兜底。
2. 规格或共享组件派工描述这类插画时，写明动画资源名、尺寸、自动开始条件与循环次数，并给出源组件锚点；不只写“空态占位”“错误图标”。
3. 依赖未声明时在 oh-package.json5 声明并安装，不因依赖暂缺把已有的动画实现改回静态图；本任务确实接不了时登记占位，写明回填触发条件（依赖入仓）、负责方和要恢复的分支，依赖就绪后交接前回查该分支，不以静态图静默替代。

来源支持：5 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0dd25455d592a77ed652](../../../store/cases/case-0dd25455d592a77ed652/9ff39416955058d9b639c07325eef6467c5e7ced4618af1ca9cbd9e618168bc4.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9ff39416955058d9b639c07325eef6467c5e7ced4618af1ca9cbd9e618168bc4`
- [case-5e9ef08ae325d802230f](../../../store/cases/case-5e9ef08ae325d802230f/48aa690dd4b6d8e5ce9cafb579d11edd2c3279ffb1dc1643f6d91f0f1272b185.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`48aa690dd4b6d8e5ce9cafb579d11edd2c3279ffb1dc1643f6d91f0f1272b185`
- [case-5ecf26767bdc7a1be838](../../../store/cases/case-5ecf26767bdc7a1be838/bb22e9455a975d3c2463fb6c76f60c8cbb39f88fe1e887b7edafdd378f453b9d.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`bb22e9455a975d3c2463fb6c76f60c8cbb39f88fe1e887b7edafdd378f453b9d`
- [case-70b694b3c4fb6b3ffaef](../../../store/cases/case-70b694b3c4fb6b3ffaef/523e5a61fc96f33db6ccdbb1b29e8231ad6d34aa0c185cac6c83563d67bb79f1.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`523e5a61fc96f33db6ccdbb1b29e8231ad6d34aa0c185cac6c83563d67bb79f1`
- [case-9f7c8bc6e9506dd3f206](../../../store/cases/case-9f7c8bc6e9506dd3f206/5b0400f0ae08ecafb4c4d21b4a74e9e50a96f6c680bb37bee547a8e3219f85f8.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`5b0400f0ae08ecafb4c4d21b4a74e9e50a96f6c680bb37bee547a8e3219f85f8`
