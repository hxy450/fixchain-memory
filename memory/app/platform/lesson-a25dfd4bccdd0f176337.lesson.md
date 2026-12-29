# 代替清单静态广播接收器建进程级公共事件订阅时，createSubscriber 返回的订阅者要由静态字段或单例持有

ID：`lesson-a25dfd4bccdd0f176337` · 版本：1

[本主题](index.md)

## 何时使用

平台服务实现阶段，用 commonEventManager.createSubscriber 建立应用进程存活期间一直接收、没有退订路径的订阅时

## 适用情境

源端在 AndroidManifest 静态声明 BroadcastReceiver 接收通知按钮（PendingIntent.getBroadcast）或系统广播，接收不依赖应用持有对象；目标改为进程内动态订阅公共事件，订阅者由 createSubscriber 异步返回，之后没有 unsubscribe 调用点。

## 原因

接口签名看不出对订阅者对象的存活要求；只在 then 回调参数里拿到它、没有任何字段引用时，实测订阅成功约 0.3 秒后同一订阅出现 Unsubscribe，之后事件发给 0 个接收者，编译与单测都发现不了。

## 做法

1. 拿到订阅者后先存进与订阅同寿命的持有者（静态字段或单例成员）再调用 subscribe，订阅失败时清空该字段和“已订阅”标记；只在回调参数里传一次不算持有。没有退订路径的进程级订阅最容易漏。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-8b4168f97127ed04aa98](../../../store/cases/case-8b4168f97127ed04aa98/cffb3386cc444ada9afe72e24b7a994f1fa48691a1abcd95a22c44f8a71f916c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`cffb3386cc444ada9afe72e24b7a994f1fa48691a1abcd95a22c44f8a71f916c`
