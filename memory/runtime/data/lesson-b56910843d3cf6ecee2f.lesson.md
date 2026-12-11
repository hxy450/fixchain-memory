# 重载或停止只换播放器实例时，释放该代播放器并保留通道依赖，宿主结束才全清

ID：`lesson-b56910843d3cf6ecee2f` · 版本：2

[本主题](index.md)

## 何时使用

源同步重载先 release 旧实例又 create/load，宿主销毁才清理 Context 或订阅。目标异步通道的重载调用全清 release，或跨 await 共用播放器字段、双错误回调重复弹窗、停止后仍为 PLAYING。

## 适用情境

用于常驻播放服务及拥有宿主 Context 或工厂的音乐通道，包括本地源、流媒体、换集、停止重播和可继续播放的失败。

## 例外与边界

- 源确实结束通道拥有期时按原边界全清。已有实例归属、资源拥有期、错误去重和停止态均等效时沿用。可继续播放的错误按实际含义处理，播放器进入 error 时才按错误态退出。

## 原因

播放器实例与通道的宿主引用拥有期不同。重载清空 Context 会让首次和后续装载都短路；异步操作若没有实例归属，迟到结果会串到新一集或覆盖 STOPPED。

## 做法

1. 从源调用后的去向划分两类释放。下一步还要 create/load 的换源只作废旧代、摘下并释放当前实例，保留尚在拥有期的 Context、工厂和通道级订阅。宿主结束才复用实例释放步骤并清空或注销通道依赖；load 已做实例释放时由它统一执行一次。
2. 同步链改为含 await 的共享引擎时，让每次装载持有本代局部播放器并先注册回调。每次 await 返回和收到 completed、错误或位置变化时，只提交仍对应当前代次、实例与媒体的结果，释放废弃实例。
3. 等 idle 才写 url、fdSrc 或 API 12 起的 setMediaSource。可重置实例先 await reset 并等 idle，released 时新建。initialized 后 prepare，prepared、paused 或 completed 才 play，playing 才 pause，prepared、playing、paused 或 completed 才 stop。
4. 用 await 和 try/catch 或 catch 接 Promise。on('error') 提供原因，stateChange('error') 更新状态，Promise 拒绝只在尚未处理同一失败时补报；一次失败只发一次业务通知并作废在途操作。
5. 源停止会销毁实例、下次重建而服务常驻时，先作废在途操作、清待起播标志并提交 STOPPED，再停止或释放旧实例。源允许续播且旧实例已失效时用实际断点重装，完成副作用只由当前媒体提交。

## 可选检查

- 核第一次装载和再次换源都还能读取宿主 Context。交错两次装载后停止或制造失败，核只有当前媒体能开始及完成，失败通知一次，同集仍可重播。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0b0bf6cdf94608e17cbb](../../../store/cases/case-0b0bf6cdf94608e17cbb/dd2e8bf60efdf5837f24bc9a7ed3431911662580e1b814ee514fb8c78df9d3e0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`dd2e8bf60efdf5837f24bc9a7ed3431911662580e1b814ee514fb8c78df9d3e0`
- [case-6f949100d998a4784716](../../../store/cases/case-6f949100d998a4784716/9e5e7d7ca2943f7af99862db0c2aa407bea195ce80164d3224d9a0d17630f496.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9e5e7d7ca2943f7af99862db0c2aa407bea195ce80164d3224d9a0d17630f496`
