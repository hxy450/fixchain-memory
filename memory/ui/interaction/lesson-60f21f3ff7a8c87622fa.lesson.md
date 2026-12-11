# 源 combinedClickable 启用长按触感时，把一次轻触感接到实际识别成功回调

ID：`lesson-60f21f3ff7a8c87622fa` · 版本：1

[本主题](index.md)

## 何时使用

源 combinedClickable 有有效 onLongClick、启用 hapticFeedbackEnabled，目标自绘 LongPressGesture 只调用业务，或在识别之前、重复事件中振动。

## 适用情境

用于在自定义长按上还原源系统触感，区分长按识别反馈、业务函数明确要求的额外反馈与视觉按压。

## 例外与边界

- 源关闭触感、未消费长按、已由实际控件产生相同反馈，或目标设备不支持对应效果时，保持对应分支和业务回调。

## 原因

长按手势识别和触感是两个能力。只迁移业务动作会丢失用户在达到长按门槛时感到的确认。

## 做法

1. 把源可操作条件和长按回调绑定到实际热区，在成功识别且实际消费的 onAction 路径触发一次反馈。重复长按只在源要求重复反馈时再次触发。
2. 已有与源强度等效的长按反馈通道时复用。确认为轻触感且目标 API 10 起支持 haptic.effect.soft 时，用 @kit.SensorServiceKit 的 vibrator.isSupportEffect 查到可用后，以 { type: 'preset', effectId: 'haptic.effect.soft', count: 1 } 及 { usage: 'touch' } 调 startVibration。遵循项目已接通的系统触感设置，保留源业务另有的显式反馈。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-e332c2cc4929f36c08c7](../../../store/cases/case-e332c2cc4929f36c08c7/99990fa89f7be35793b896d170fd65a4dbe46e7c285f99e1fd707e9d8d36f301.json) · 结论：diagnosis, recommendation:7
  卡片版本：`99990fa89f7be35793b896d170fd65a4dbe46e7c285f99e1fd707e9d8d36f301`
