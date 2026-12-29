# 源端在后台线程逐采样生成流式声音时，目标不在 AudioRenderer 的 writeData 回调里现算

## 何时使用

平台封装与功能实现阶段，把安卓流式发声（AudioStream、AudioTrack 写线程）映射到 AudioRenderer 的 writeData 时

## 适用情境

源端声音由流对象逐采样生成（next 为 suspend 或在写线程、协程里运行），播放器可能在读不到源码的三方库里；目标用 writeData 拉取数据，噪声、多振荡器合成每个采样要做多次随机数或三角函数运算。

## 例外与边界

- 回调里只拷贝已解码的数据或查固定波表

## 原因

writeData 回调跑在注册它的线程上（在主线程注册时就是界面线程），重的流现算赶不上缓冲消耗，出现周期性静音；惰性预计算仍在第一次回调里同步计算，代替不了后台生成。

## 做法

1. 回调只从预生成缓冲取样；生成放到 TaskPool LongTask 或 Worker，用 SharedArrayBuffer 环形缓冲交接，缺数据补零并计数。库源码看不到时，suspend 的取样接口按“不在界面线程生成”处理。
2. 公共接口写清取样接口在哪个线程被调用、何种流必须提供后台生成；每一种声音含默认声音都按后台生成核对，不只看最重的一种。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Android AudioTrack 流模式（MODE_STREAM）下，write() 按 WRITE_BLOCKING 工作时通常阻塞到数据全部排进播放队列才返回，生成数据的写线程由此被播放进度节流；轨道已停止或暂停、被 stop/pause 打断或发生 I/O 错误时可能短写。
- 〔原因〕AudioRenderer 的 writeData 回调是 ArkTS 函数，在注册它的线程上执行（ArkTS 线程间内存隔离）：在主线程注册时，主线程上的其他业务会推迟回调而造成卡顿；文档要求避免在主线程注册，建议用独立的异步线程处理回调。
- 〔做法第 1 步〕audioRenderer.on('writeData', callback)（API 11 起）的回调类型 AudioRendererWriteDataCallback 为 (data: ArrayBuffer) => audio.AudioDataCallbackResult | void（API 12 起可返回结果），import { audio } from '@kit.AudioKit'；返回 VALID 或不返回值时整个缓冲按有效数据播放，返回 INVALID 时本段不处理。
- 〔做法第 1 步〕writeData 回调没把缓冲填满就返回 VALID 会产生杂音、卡顿；文档建议此时返回 INVALID，由系统重新请求数据；最后一帧数据不够时用空数据补满，避免缓冲里的历史数据被播出；回调返回后缓冲进入播放队列，不能在回调外再改。
- 〔做法第 1 步〕writeData 回调只用来写音频数据：不要在回调里调用 AudioRenderer 的接口，不要与耗时业务耦合或等待其他业务（例如等界面绘制），否则数据送不及时产生卡顿。
- 〔做法第 1 步〕TaskPool 普通任务的任务函数 CPU 执行时长不能超过 3 分钟（异步 I/O 和 await 等待不计）；taskpool.LongTask（API 12 起，import { taskpool } from '@kit.ArkTS'）没有执行时间上限，但同一任务不能多次执行、不能加入任务组，执行它的线程持续存在到任务完成并调用 taskpool.terminateTask 之后才可能被回收。
- 〔做法第 1 步〕taskpool.cancel(task) 对还在等待队列里的任务是不再执行；对已在工作线程上执行的任务不中断它，任务函数里要自己用 taskpool.Task.isCanceled()（API 10 起）查到取消后返回。
- 〔做法第 1 步〕SharedArrayBuffer 内部是一块可跨并发实例（TaskPool、Worker 与主线程）共享的 Native 内存，读写共享内存要用 Atomics 类防止数据竞争。
- 〔原因〕模拟器实测：在界面线程的 writeData 回调里逐采样现算时，每个采样平均约 8 个高斯随机数的噪声流播放中约每 2 秒出现一次 0.1–0.2 秒静音（14 秒内 7 次），同样时长、计算量小的噪声流没有静音间隙；真机未测。
