# 经桌面快捷方式、通知点击或通知动作按钮拉起入口 Ability 时：module.json5 快捷方式声明、EntryAbility 的 Want 分支与目标页参数或动作路由都要有确定写者

ID：`lesson-c46f182cf1d01a97e05f` · 版本：9

[本主题](index.md)

## 何时使用

规格拆分、切片实现与入口接线阶段，迁移源端由外部 Intent（桌面快捷方式、本地通知点击）进入的页面时，含应用运行时固定到桌面的快捷方式，包括这些页面在应用内另有菜单入口的情形；把源端经 BroadcastReceiver 接收的通知动作 PendingIntent 改写为通知按钮 wantAgent、确定动作投递入口时

## 适用情境

源端页面由静态或动态 shortcut、通知 PendingIntent 携带 extras（如 shortId、通知渠道）进入；目标规格把入口配置定为 module.json5 静态声明；页面与切片 worker 的写域不含 module.json5 和 EntryAbility。EntryAbility 的 onCreate、onNewWant 对点桌面图标的普通启动和其他入口同样触发（某些系统场景下实例已存在时也会触发 onNewWant），加快捷方式、通知分支时只认带源端 extras 键的 Want；不带这些键的 Want 照原有启动流程（启动页分流、首页或留在当前页）走，已有的其他 Want 分支原样保留，但不再处理新分支认领的 Want（已有分支的判定可能宽到连通知深链也命中，如分享提取对任意非空 want.uri 都返回原串）。 也包括源 AndroidManifest 的启动 Activity 用 android.app.shortcuts meta-data 引用 res/xml/shortcuts.xml，目标页同时可从应用内菜单进入，切片写者以“应用内入口可达”把快捷方式对接点记为完成。 也包括源通知的停止、退出、恢复等按钮用 PendingIntent.getBroadcast 投给清单注册的 BroadcastReceiver，onReceive 按 action 解码 data URI 后调管理器；目标按钮的 wantAgent 以 START_ABILITY 指向入口 UIAbility 并携带动作与编码 URI，编码端、解码路由与入口 Ability 分属不同工作单元，入口不解析 want 时点按钮只会拉起应用。 也包括源端经 ShortcutManagerCompat.requestPinShortcut 固定带 action 和 extras 的快捷方式，目标用 productViewManager.checkPinShortcutPermitted / requestNewPinShortcut 固定，并复用应用内通知或卡片的 Want 构造。

## 原因

页面写者把“由 EntryAbility 解析 Want 后进入”写成既成事实注释，却没有登记入口接线；切片账本漏列规格里的入口验收项时，入口声明、EntryAbility 分支和路由器分支都没有写者，页面能编译却永远不可达。

## 做法

1. 在 module.json5 入口 Ability 的 metadata 加 { "name": "ohos.ability.shortcuts", "resource": "$profile:shortcuts_config" }，新建 resources/base/profile/shortcuts_config.json：每项写 shortcutId、label（$string 引用）、icon（$media 引用）与 wants（bundleName、moduleName、abilityName、parameters，parameters 的值为字符串）。
2. EntryAbility 的 onCreate/onNewWant 把 Want 交给路由器；路由器按 parameters 里的源端 extras 键或源端深链 URI 识别快捷方式或通知入口（应用运行时固定到桌面的快捷方式，系统启动时带 parameters 而 action 为空——模拟器实测，传给固定接口的 want 原本带 action；识别信息以字符串值放进 parameters，不按 want.action 分派，别的 Want 带同名键时先分开），冷启暂存、热启直跳到目标页；目标页兼容路由器实际传入的参数形态（Map 或参数类）。同一入口 Ability 里已有其他入口（如分享）的 Want 分支、且其判定也会命中这些 Want 时，先用一个共享判定把快捷方式、通知与深链的 Want 分出来：冷启动命中时不写分享等其他入口的启动状态、不按它们选首页，热启动在入口分派之后、其他分支之前返回。
3. 无权写这些文件的任务，把入口声明、Want 分支、参数键与目标页参数形态作为跨切片草稿或带负责方的移交项交出；收尾验收沿“入口声明 → EntryAbility → 路由分支 → pushPathByName”逐段在代码中找到落点，排除注释命中。 应用内菜单能到达目标页，不能抵作快捷方式入口已完成；源端有 shortcuts.xml、工程里转换出的快捷方式图标和字符串却没有任何引用时，按入口声明缺写者处理。
4. 通知动作按钮的 wantAgent 指向入口 Ability 时，在 onCreate（新建 UIAbility 实例时，含冷启）与 onNewWant（实例已存在并被复用时，如 launchType 缺省的 singleton 下再次拉起）解析 want.action 与 want.uri，按与编码端同一张动作常量表交给动作路由；声明动作类验收完成前逐跳 grep“按钮 wantAgent → 入口 → 路由 dispatch → 管理器方法”，路由至少有一个真实调用方。 动作常量按源端每个 PendingIntent 的实际消费者映射：通知主体的 contentIntent 打开页面（getActivity，如按条目 ID 进详情）与到期或按钮广播（getBroadcast 交接收器）各对应自己的分支，名称相近的动作（如“显示条目”与“重新展示提醒”）不派到同一处理函数。

来源支持：7 张卡 · 6 次迁移 · 6 个应用

## 来源（按需复核）

- [case-1950e62f5bbd9731f802](../../../store/cases/case-1950e62f5bbd9731f802/c471908ff1ca80cdb2c1095982eb2890965779b2fadf1e7f4ae0dde4a4537594.json) · 结论：diagnosis, recommendation:1
  卡片版本：`c471908ff1ca80cdb2c1095982eb2890965779b2fadf1e7f4ae0dde4a4537594`
- [case-427ddd9d39a7b60578e1](../../../store/cases/case-427ddd9d39a7b60578e1/00335f2187e19515eabce137bbb0799d0491cacd12953493cda1fb72be247fc2.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`00335f2187e19515eabce137bbb0799d0491cacd12953493cda1fb72be247fc2`
- [case-7ca1bb24f6a1d5f33d1b](../../../store/cases/case-7ca1bb24f6a1d5f33d1b/5c3aeb469560d066e18370fd1d4577eb76dc67200609ff250342a8dde82654a6.json) · 结论：diagnosis, recommendation:1
  卡片版本：`5c3aeb469560d066e18370fd1d4577eb76dc67200609ff250342a8dde82654a6`
- [case-be8d5e5537c6430f3625](../../../store/cases/case-be8d5e5537c6430f3625/0f89a391c0a92ba9b961942819f4f3ce776e732b6329ed469575531650ea122a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0f89a391c0a92ba9b961942819f4f3ce776e732b6329ed469575531650ea122a`
- [case-c699af1f5c3b03105480](../../../store/cases/case-c699af1f5c3b03105480/c72a3c4be90ba39870c1fb30a0dfb61eb1ea57f81342286db3093ade4a14db9d.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`c72a3c4be90ba39870c1fb30a0dfb61eb1ea57f81342286db3093ade4a14db9d`
- [case-d27d80b3f6411b5bfdf8](../../../store/cases/case-d27d80b3f6411b5bfdf8/bd8dc2718c27940252fc0e4a9e2c90cd2c17fa229634b2d7c9445f53577eeb02.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`bd8dc2718c27940252fc0e4a9e2c90cd2c17fa229634b2d7c9445f53577eeb02`
- [case-e46b2ec906e27e995eec](../../../store/cases/case-e46b2ec906e27e995eec/1eec5d1154c19c9f624902f49d24018aaac8948144eaf47e8dff992fd45d5080.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`1eec5d1154c19c9f624902f49d24018aaac8948144eaf47e8dff992fd45d5080`
