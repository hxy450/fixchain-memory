# FlutterBoost 实际宿主有事件或原生路由委托时，迁移双向行为和载荷

ID：`lesson-f8c49ecb7d60cc7da0a0` · 版本：1

[本主题](index.md)

## 何时使用

Activity 或服务挂载 FlutterBoost 自定义 Fragment，或 `pushNativeRoute` 中按 pageName 分支。目标只挂 Flutter 容器、把 pageName 原样交给原生路由，或载荷用了邻近类的占位字段。

## 适用情境

用于把宿主的 FlutterBoost 收发、路由委托与事件载荷一起落地。源可能同时有独立 MethodChannel，或多个载荷类位于同一个 Kotlin 文件。

## 例外与边界

- 源只是静态宿主且实际没有这些回调时，只迁容器。目标已有同样的双向事件、路由映射和载荷时沿用。
- 目标页未列入迁移范围，留带事件或路由名的待定标记并维持约定的缺页行为。

## 原因

嵌入容器只提供画面，事件按登记名、触发时机和载荷分派，原生跳转由委托按外部名称解释。忽略这层会让界面可见但点击无效、回传为空或打不开目的页。

## 做法

1. 沿宿主实际挂载的类和 Flutter 消费者定位 `addEventListener`、`sendEventToFlutter`、路由 delegate 和载荷定义，写清每条方向、通道与事件名、宿主、时机和字段；独立的 MethodChannel 照其自己的接口表。
2. 目标适配提供对应 FlutterBoost 接口时，在所迁宿主按源接收时段注册 `addEventListener` 并分发收到的事件，对按时段订阅且接口返回解除句柄的实现保存并在时段结束解除。按源推送点调用 `sendEventToFlutter`，保留接收端字段、含义与顺序；待迁页面分支写告警和待办。
3. 在 `pushNativeRoute` 按源 `pageName` 分支选择目标已登记的原生路由并转交应有参数。原生目的页尚不可用时保留源对应的跳转意图及告警，目的页接入时回填映射；未识别项沿用源处理。
4. 从每条事件实际载荷类的定义取字段、类型、可空值及判别枚举，按类名查所属 Kotlin 文件。源用类型与参数分派时保留这两项并对应 Flutter 接收分支，定义未找到就记录缺项。

## 可选检查

- 自己写脚本比较本次双向事件和路由字面量，只看缺分支、缺映射和载荷键不匹配的报告；对本次迁移的宿主可见事件验证一次推送。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-b98aad1336d85a238cd7](../../../store/cases/case-b98aad1336d85a238cd7/1b1048f7aeb0b8a70838ac7223c8c31fd0564271f85a608b01cd3b70ad02eb69.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`1b1048f7aeb0b8a70838ac7223c8c31fd0564271f85a608b01cd3b70ad02eb69`
