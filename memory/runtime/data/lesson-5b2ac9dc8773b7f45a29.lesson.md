# 源视频消费真实缓冲或共享播放器实例时，用 AVPlayer 会话与当前 Surface 接线

ID：`lesson-5b2ac9dc8773b7f45a29` · 版本：1

[本主题](index.md)

## 何时使用

源 Media3 或 ExoPlayer 显示 BUFFERING 和真实 bufferedPosition，或数张内嵌卡轮流挂同一播放器，目标却用 ArkUI Video 的已准备状态模拟缓冲或靠卸载重建组件切换。

## 适用情境

用于有网络缓冲或共享实例要求的查看器和内嵌播放。每个会话跟随播放器身份，Surface 跟随当前拥有者。

## 例外与边界

- 源只需基础播放控制且无需真实缓冲或共享句柄时，Video 可以承担对应基础功能。AVPlayer 的 bufferingUpdate 针对网络播放。

## 原因

Video 的公开组件事件与底层缓冲状态不同；每张卡独立创建的节点也没有同一个播放器拥有期，切卡时播放状态会丢失。

## 做法

1. 从源监听、进度条、播放器创建点和宿主生命周期列出消费的能力。需要网络缓冲事件或跨表面复用会话时，决策和实现在 Stage API 9 起走 @kit.MediaKit 的 AVPlayer 与 XComponent 的 Surface 类型，API 9 用字符串 surface，API 10 起用 XComponentType.SURFACE。
2. 用 media.createAVPlayer 创建会话并登记状态与缓冲监听，在 initialized 设置已就绪的 surfaceId 再 prepare。网络播放里 BUFFERING_START 与 BUFFERING_END 映射源等待和恢复态，CACHED_DURATION 表示当前播放点之后的缓存毫秒，按事件同一时间的 currentTime 求缓冲端点并限制在有效时长。未收到可靠缓冲值时用未确定状态。
3. 源共享播放器时以宿主拥有的会话作为唯一播放器，按活跃条目绑定 Surface，已经初始化的 Surface 在 prepared、playing、paused、completed 或 stopped 可切换。换媒体按 AVPlayer 状态机重新设源，保持同一会话对象，对已经失效的 owner 回调加代次守卫，宿主结束释放，空候选按源暂停。
4. 源在应用前后台与页面覆盖时分别暂停恢复时，在 API 10 起将 ApplicationContext 的 applicationStateChange 和 NavDestination 的 onShown、onHidden 接入同一个可播放判定。恢复只在两门均满足且源要求续播时运行。

## 可选检查

- 网络限速观察播放中再次缓冲及缓冲进度。让同一会话在两张卡交接，再测切后台和页面覆盖。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-dfd68051bcdcc94eba9f](../../../store/cases/case-dfd68051bcdcc94eba9f/07a5310040b53c84865c2afcdfe94396e276549a1c5ea8d94f07ee774232607a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:6
  卡片版本：`07a5310040b53c84865c2afcdfe94396e276549a1c5ea8d94f07ee774232607a`
