# 源端在后台线程逐采样生成流式声音时，目标不在 AudioRenderer 的 writeData 回调里现算

ID：`lesson-1eee00f1683cdb3f39e0` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-d4e86fdc5d2eec3759cb](../../../store/cases/case-d4e86fdc5d2eec3759cb/3ce69973fb6bf385551440784ccb50fda2130b2df0dfbab623252bd78385f0c6.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`3ce69973fb6bf385551440784ccb50fda2130b2df0dfbab623252bd78385f0c6`
