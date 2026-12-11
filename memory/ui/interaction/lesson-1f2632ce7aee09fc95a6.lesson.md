# 绑定点击图标会写偏好、触发按键反馈或打开历史时，把处理器的实际动作接回页面

ID：`lesson-1f2632ce7aee09fc95a6` · 版本：1

[本主题](index.md)

## 何时使用

源 onClick 来自 Data Binding 或按控件 ID 分派，图标由 ViewModel 状态选图，或面板指示箭头和历史容器同处一层。目标只取反换图、改默认值或放静态箭头。

## 适用情境

用于迁移非导航交互。状态切换、按键消费该状态和历史项回填需要各自接线。

## 例外与边界

- 源明确只有可见状态切换或箭头纯装饰时，按该行为绘制。已有等效回调及副作用时沿用。

## 原因

绑定布局描述呈现，统一处理器和 ViewModel 才执行持久化、按键反馈和数据回填，遗漏时界面有图标却没有对应功能。

## 做法

1. 沿绑定的 onClick、控件 ID 与状态名，读全实际 Fragment 或 Activity 分派和 ViewModel 消费分支。给每个目标 onClick 接原有状态含义、默认值、持久化分支和受它控制的后续动作，源是反向布尔时保留其映射。
2. 源开关有偏好读写时，打开时从实际偏好恢复，切换时更新界面和值。使用 ArkData Preferences 缓存模式时同步持久化写入并 flush。按键仍按源的静音和触感条件分别触发。
3. 源按键选择实际短音频资源时，将对应文件作为 rawfile。Stage API 10 起，用 getRawFd(path) 取得文件描述符、偏移和长度，以 MediaKit SoundPool 加载，等同一 soundID 的 loadComplete 再播放；前台音乐类音效可用 MUSIC，按宿主拥有期释放池和文件描述符。
4. 源要求固定时长触感时，声明 ohos.permission.VIBRATE，用 SensorServiceKit 的 vibrator.startVibration 传 { type: 'time', duration: 源毫秒数 } 与对应 usage，按键触感用 'touch'。源要求预置短振且设备支持该效果时用 preset，按既有回退规则处理不支持的效果。
5. 源指示控件控制的历史容器按实际触发展开或收起，按源加载历史和保留条数，项点击回填正确输入或结果。源还有清空动作时接到同一数据归口。

## 可选检查

- 分别切换各开关、重进页面再触发按键，并记录音效及触感的设备实际结果。展开历史后核对应条目点选回填以及收起。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a224386ed55020afec18](../../../store/cases/case-a224386ed55020afec18/2958fcb9dcffb768a6de5f22611abb54998ebabd238b74a8f81f3032a1b77432.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`2958fcb9dcffb768a6de5f22611abb54998ebabd238b74a8f81f3032a1b77432`
