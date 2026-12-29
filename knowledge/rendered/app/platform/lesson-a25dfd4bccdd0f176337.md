# 代替清单静态广播接收器建进程级公共事件订阅时，createSubscriber 返回的订阅者要由静态字段或单例持有

## 何时使用

平台服务实现阶段，用 commonEventManager.createSubscriber 建立应用进程存活期间一直接收、没有退订路径的订阅时

## 适用情境

源端在 AndroidManifest 静态声明 BroadcastReceiver 接收通知按钮（PendingIntent.getBroadcast）或系统广播，接收不依赖应用持有对象；目标改为进程内动态订阅公共事件，订阅者由 createSubscriber 异步返回，之后没有 unsubscribe 调用点。

## 原因

接口签名看不出对订阅者对象的存活要求；只在 then 回调参数里拿到它、没有任何字段引用时，实测订阅成功约 0.3 秒后同一订阅出现 Unsubscribe，之后事件发给 0 个接收者，编译与单测都发现不了。

## 做法

1. 拿到订阅者后先存进与订阅同寿命的持有者（静态字段或单例成员）再调用 subscribe，订阅失败时清空该字段和“已订阅”标记；只在回调参数里传一次不算持有。没有退订路径的进程级订阅最容易漏。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；AOSP frameworks/base android-16.0.0_r1（服务端源码）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用〕订阅接口（import { commonEventManager, BusinessError } from '@kit.BasicServicesKit'）：commonEventManager.createSubscriber(subscribeInfo: commonEventManager.CommonEventSubscribeInfo): Promise<commonEventManager.CommonEventSubscriber>（另有 callback 重载，API 9 起）；同步版 createSubscriberSync(subscribeInfo): CommonEventSubscriber（API 10 起）；subscribeInfo 的必填项是 events: Array<string>。
- 〔做法第 1 步〕commonEventManager.subscribe(subscriber, callback: AsyncCallback<commonEventManager.CommonEventData>): void，事件和订阅失败的 err 都从这个回调回来；unsubscribe(subscriber, callback?: AsyncCallback<void>): void；API 20 起另有 subscribeToEvent(subscriber, callback: Callback<CommonEventData>): Promise<void>，订阅成败由 Promise 给出。
- 〔原因〕文档要求订阅者对象的生命周期由接入方管理：保存 createSubscriber 返回的对象用于订阅、退订和接收回调，不用时先取消订阅再释放；每个进程最多 200 个订阅者，超限报 1500010（适用 API 20 起）。声明和文档没写订阅者对象失去引用后系统会不会退订。
- 〔原因〕订阅者只在 createSubscriber 的 then 回调参数里传给 subscribe、没有任何字段引用时，设备日志里订阅成功约 0.3 秒后同一 subId 出现 Unsubscribe（代码没有调用退订），之后发布的事件送达 0 个接收者。
- 〔适用情境〕文档：应用处于后台时收不到动态订阅的公共事件，从后台切回前台时最多回调切回前 30 秒内监听的事件；进程被挂起后公共事件不可用。
- 〔适用情境〕订阅者被静态字段持有时，应用退到后台放置 1 分多钟后点通知按钮，按钮发出的公共事件被订阅回调处理（卡里没记录当时进程是否因长时任务等原因保持运行、有没有被挂起）。
- 〔适用情境〕鸿蒙静态订阅（StaticSubscriberExtensionAbility，应用没运行时也能被事件拉起）仅对系统应用开放；三方应用只能动态订阅，即应用运行时的订阅。
- 〔适用情境〕安卓投递指名到本应用清单接收器的广播（如通知按钮的 PendingIntent.getBroadcast）时，目标进程没在运行就先启动进程再投递；registerReceiver 动态注册的接收器遇到进程已不在时直接跳过。用户强行停止应用后，应用在被显式启动之前不能自行拉起。
- 〔适用情境〕通知按钮发公共事件的鸿蒙写法：WantAgentInfo 里 actionType: wantAgent.OperationType.SEND_COMMON_EVENT、wants[0].action 填事件名（import { wantAgent } from '@kit.AbilityKit'），getWantAgent 得到的对象放进按钮的 wantAgent；触发时只是发布这个公共事件。
- 〔做法第 1 步〕订阅自定义公共事件后任意应用都能向订阅者发同名事件；CommonEventSubscribeInfo.publisherBundleName（API 11 起）限定只接收该包名发布的事件。
- 〔适用情境〕低电量两个系统广播在鸿蒙对应 commonEventManager.Support.COMMON_EVENT_BATTERY_LOW（'usual.event.BATTERY_LOW'）和 COMMON_EVENT_BATTERY_OKAY（'usual.event.BATTERY_OKAY'），订阅者不需要权限。
