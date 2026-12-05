# View.invalidate 迁成唯一的“请求下一帧绘制一次”入口：待决标志合并请求，用 postFrameCallback 调度，只在动画活跃时续帧；SurfaceView 自建线程的 lockCanvas 循环不适用

ID：`lesson-27d9e16a099c2fb437eb` · 版本：4

[本主题](index.md)

## 何时使用

渲染与动画实现阶段，为 Canvas 自绘视图确定帧循环、invalidate 重绘入口与停止条件时

## 适用情境

源端自定义 View 在 onDraw 尾部按动画状态 invalidate()（加 tick）自续帧，业务层也用 invalidate() 请求重绘；目标在 ArkUI Canvas 上全量重绘，需要选下一帧调度 API，并处理同帧多次请求、动画结束停止和页面销毁。 不包括 SurfaceView 子类配自建 Thread、run() 里循环 lockCanvas 的渲染循环。

## 例外与边界

- 源端是 SurfaceView 加自建 Thread（或 Runnable）的渲染循环：run() 里 while 循环 lockCanvas → 绘制 → unlockCanvasAndPost，循环对象在初始化或重开时 new。实例数、停止时机与 surface 失效都是可观察行为，按 lesson-4da9eabca745b3b2be91 处理，不收敛成本条的单一入口或全局唯一句柄

## 原因

invalidate 只请求下一帧的一次 onDraw，多次请求会合并。写成定时器却在回调里只复位句柄、不清除，或在渲染尾部每帧新开定时器，旧定时器不会停，数量逐帧增加并在动画结束后继续全量重绘，占满 UI 线程。另留一条同步直调 render 的路径，会与自续帧的时序不一致，调用方也会依赖同步绘制的结果。 定时器回调排在 UI 线程任务队列里、不对齐 vsync，有最小粒度与排队延迟，实际频率可能明显低于 1000/周期；源端按帧计数的动画步进与速度会随之整体变慢。 定时器只绑组件挂载与卸载时，源端随宿主暂停而停的 tick 在退后台或被其他页覆盖时仍会按周期全量绘制。

## 做法

1. 实现一个 invalidate()：已有待决帧就返回；否则置待决标志，经 UIContext.postFrameCallback 在下一 vsync 绘制一次，回调先清标志再绘制。引擎桥、尺寸变化与绘制尾部的续帧都走这个入口，render 不再供外部同步调用；按源 onDraw 的顺序在绘制末尾判断动画是否活跃再 invalidate。 先确认源端是 View.invalidate/onDraw 式重绘；SurfaceView 自建线程循环见例外。
2. 定时器只用于源端本就按固定周期 tick 的逻辑（Handler.postDelayed、Timer、带 sleep 的循环）：用 setTimeout 做一次性调度；用 setInterval 必须以同一句柄 clearInterval。页面销毁时置停止标志，丢弃之后到达的帧回调。 源端节拍跟 vsync（onDraw 尾部 invalidate 自续帧、Choreographer.postFrameCallback）且速度、周期按帧计时，不用 setInterval/setTimeout(16) 代替帧回调。
3. 源端 tick 随宿主暂停与恢复移除、重启（onPause 里 removeCallbacks(tick)、onResume 里 tick.run()）时，目标定时器跟随同一暂停/恢复通知清除与重建（页面或 NavDestination 的显示/隐藏回调，或引擎暴露的暂停监听），绘制入口再判一次暂停；不只在 Canvas onReady 启动、aboutToDisappear 清除。tick 里还执行引擎逐帧逻辑（如对焦框过期复位、帧分析刷新）时，按源顺序先判暂停、再调引擎钩子、最后绘制。
4. 依赖绘制结果的状态（如按钮可用性）在消费时刻直读渲染器字段，不在请求重绘后立刻镜像，以免重绘改为异步后读到旧值。

## 可选检查

- 对帧循环有疑问时，记录动画期间与结束后的待决调度数：任一时刻不超过 1，动画结束后为 0，页面销毁后不再绘制。
- 规格声称定时器与源端 vsync 节拍等价时，在帧回调里计 1–2 秒帧数，与源端同场景比较。

来源支持：6 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

## 来源（按需复核）

- [case-4a352d41e71bd8f199f0](../../../../store/cases/case-4a352d41e71bd8f199f0/5c54ce910a03fd5e3e1b3df099b43884a037663ec8992b5e99e6bbbbe3575526.json) · 结论：diagnosis, recommendation:1
  卡片版本：`5c54ce910a03fd5e3e1b3df099b43884a037663ec8992b5e99e6bbbbe3575526`
- [case-4fcc5b67ed9185e18044](../../../../store/cases/case-4fcc5b67ed9185e18044/3e1ffaf8aa33f419dc54f5f8cb7964803182c7655d3644942dab38cebfa6c6d7.json) · 结论：diagnosis, recommendation:1
  卡片版本：`3e1ffaf8aa33f419dc54f5f8cb7964803182c7655d3644942dab38cebfa6c6d7`
- [case-569a68ae79caad45dbb6](../../../../store/cases/case-569a68ae79caad45dbb6/7d3ccf44753e29f54f92449b7412d489bec0aa34376ff25215c41138a29fb560.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`7d3ccf44753e29f54f92449b7412d489bec0aa34376ff25215c41138a29fb560`
- [case-5b4026f2fabf83812ff2](../../../../store/cases/case-5b4026f2fabf83812ff2/f0d289e53484424b970fbe49a28a2f0e9c68560d0874ab4eb33f8abe04524f13.json) · 结论：diagnosis, recommendation:1
  卡片版本：`f0d289e53484424b970fbe49a28a2f0e9c68560d0874ab4eb33f8abe04524f13`
- [case-74192ad19ea88a31750b](../../../../store/cases/case-74192ad19ea88a31750b/5bcb97e88bc3ceb91e13241e5fa63db5605752d15c92ffa4b4da687179d324a1.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`5bcb97e88bc3ceb91e13241e5fa63db5605752d15c92ffa4b4da687179d324a1`
- [case-d3f1bcc562a64e5f56f7](../../../../store/cases/case-d3f1bcc562a64e5f56f7/0a61e79072a7758c57ec45c26c447495a89777fa7acf0e1afb36b69b3dad873d.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0a61e79072a7758c57ec45c26c447495a89777fa7acf0e1afb36b69b3dad873d`
