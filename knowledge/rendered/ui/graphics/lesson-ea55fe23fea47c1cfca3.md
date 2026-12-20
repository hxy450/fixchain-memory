# 源端用 Lottie 播放动画（View 动画层或 Compose 插画）时接入 @ohos/lottie 并迁移 JSON，按源端播放方式播放，不以静态图替代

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 com.airbnb.android:lottie 6.6.6、6.7.1，lottie-compose 4.0.0、6.7.1（另逐版比对 4.1.0、4.2.0、6.2.0、6.3.0；Maven Central 的 aar 与源码包）；@ohos/lottie 2.0.0、2.0.38（另比对 2.0.9、2.0.10；ohpm 中心仓的包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕LottieAnimationView 可在布局里用 lottie_fileName（字符串）、lottie_rawRes（资源引用）、lottie_url 指定动画来源，用 lottie_autoPlay、lottie_loop 指定播放方式（lottie 6.6.6）
- 〔适用情境 / 做法第 1 步〕lottie-compose（已核 4.0.0、6.7.1）的 LottieAnimation(composition, …) 与 animateLottieCompositionAsState 里，调用方没传 isPlaying、iterations 时分别为 true、1：组合加载好就自动播放一遍、停在末帧；iterations 为 N 时播 N 遍，必须为正数，否则抛异常；LottieConstants.IterateForever 即 Integer.MAX_VALUE，库的说明为一直重复（6.7.1 对它单独按无限动画帧处理）；isPlaying 为 false 时不推进进度；由 false 变回 true 时，没传 restartOnPlay（它默认 true）或传 true 的从头开始计进度和遍数
- 〔做法第 1 步〕lottie-compose（4.0.0、6.7.1）的 LottieAnimation 在调用方没传 contentScale、alignment 时为 ContentScale.Fit、Alignment.Center：动画等比缩放到完整放进组件尺寸、居中。modifier 没给尺寸时组件尺寸随版本不同：4.0.0、4.1.0 撑满父布局允许的最大尺寸；4.2.0 起取动画 JSON 里的宽高（按 dp，再受父布局约束）；6.3.0 起某一方向不受父布局约束（如在可滚动容器里）时，这一方向按动画宽高比由另一方向算出
- 〔例外与边界 / 做法第 1 步〕LottieAnimationView（lottie 6.6.6、6.7.1）布局里没写 lottie_autoPlay 时不自动播放、没写 lottie_loop 时不循环（两者默认 false）；lottie_loop 为 true 等于 setRepeatCount(LottieDrawable.INFINITE)（即 -1，一直重复）；布局另写了 lottie_repeatCount 时它在 lottie_loop 之后设置、以它为准；repeatCount 默认 0、只播一遍，为正数 n 时在首遍之外再重复 n 遍；lottie_rawRes 与 lottie_fileName 同时写会抛 IllegalArgumentException，两者都没写时才读 lottie_url
- 〔做法第 1、3 步〕@ohos/lottie 是 OpenHarmony 的三方库（ohpm 包；ohpm 中心仓当前最新 2.0.38，包内 module.json 的 minAPIVersion 为 12）：用 ohpm install @ohos/lottie 安装并写进工程 oh-package.json5 的 dependencies，代码里 import lottie, { AnimationItem } from '@ohos/lottie'
- 〔做法第 1 步〕@ohos/lottie（已核 2.0.0、2.0.38）的 lottie.loadAnimation(params: AnimationConfigWithPath | AnimationConfigWithData): AnimationItem：container 传与 Canvas 绑定的 CanvasRenderingContext2D（必填），renderer 写 'canvas'；loop?: boolean | number 不传（或为 null、空串、true）时无限循环，为 false 或 0 时只播一遍，为正整数 n 时共播 n+1 遍（声明注释写「≥1 时为设置重复播放的次数」），为负数时 2.0.38 只播一遍、2.0.0 一直循环；autoplay?: boolean 不传时为 true，加载完就开始播放；name 供 lottie.play、pause、stop、destroy(name) 按名控制；两版默认都按 xMidYMid meet 等比缩放到完整放进画布、居中；contentMode?: string（Fill、Top、Bottom、Cover、Contain）自 2.0.10 起才有（2.0.9 没有），不传时等于 Contain，即这一默认缩放
- 〔做法第 1 步〕@ohos/lottie 2.0.38 的 path 写相对路径（如 'common/lottie/data.json'）：加载时先找应用沙箱 files 目录下的同一路径，没有再找 resources/rawfile 下的同一路径，都没有才交给 CanvasRenderingContext2D.getJsonData 按 ets 目录下的相对路径读，仍读不到就报 the path has no data；2.0.0 只走 getJsonData 这一条；声明注释和 README 的使用说明仍写 path「只支持 entry/src/main/ets 下的相对路径」。path 与 animationData 二选一：animationData 直接传 JSON 对象（可用 ResourceManager 读 rawfile 后解析），HSP 里加载 JSON 要用 animationData
- 〔做法第 1 步〕ArkUI Canvas 的 onReady(event: VoidCallback) 在 Canvas 组件初始化完成时和大小变化时都会触发，触发时画布被清空，之后组件宽高确定、可以绘制；只改位置时不触发 onReady，只触发 onAreaChange
- 〔做法第 1 步〕@ohos/lottie 2.0.38 的 README：动画是异步加载的，对 AnimationItem 的操作放在 'DOMLoaded' 事件回调里；同一 Canvas 再次加载或换另一个动画前要先 lottie.destroy(name)，否则重复加载；页面不显示或退出时（aboutToDisappear、onPageHide 或 Canvas 的 onDisAppear）用 lottie.destroy(name) 销毁，不传 name 时销毁全部动画；示例在 onReady 里首次加载，已加载过的只调 animateItem.resize()
