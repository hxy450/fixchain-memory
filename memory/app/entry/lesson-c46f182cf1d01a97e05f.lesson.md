# 经桌面快捷方式或通知点击进入的页面：module.json5 快捷方式声明、EntryAbility 的 Want 分支与目标页参数都要有确定写者

ID：`lesson-c46f182cf1d01a97e05f` · 版本：4

[本主题](index.md)

## 何时使用

规格拆分、切片实现与入口接线阶段，迁移源端由外部 Intent（桌面快捷方式、本地通知点击）进入的页面时，包括这些页面在应用内另有菜单入口的情形

## 适用情境

源端页面由静态或动态 shortcut、通知 PendingIntent 携带 extras（如 shortId、通知渠道）进入；目标规格把入口配置定为 module.json5 静态声明；页面与切片 worker 的写域不含 module.json5 和 EntryAbility。EntryAbility 的 onCreate、onNewWant 对点桌面图标的普通启动和其他入口同样触发（某些系统场景下实例已存在时也会触发 onNewWant），加快捷方式、通知分支时只认带源端 extras 键的 Want；不带这些键的 Want 照原有启动流程（启动页分流、首页或留在当前页）走，已有的其他 Want 分支原样保留。 也包括源 AndroidManifest 的启动 Activity 用 android.app.shortcuts meta-data 引用 res/xml/shortcuts.xml，目标页同时可从应用内菜单进入，切片写者以“应用内入口可达”把快捷方式对接点记为完成。

## 原因

页面写者把“由 EntryAbility 解析 Want 后进入”写成既成事实注释，却没有登记入口接线；切片账本漏列规格里的入口验收项时，入口声明、EntryAbility 分支和路由器分支都没有写者，页面能编译却永远不可达。

## 做法

1. 在 module.json5 入口 Ability 的 metadata 加 { "name": "ohos.ability.shortcuts", "resource": "$profile:shortcuts_config" }，新建 resources/base/profile/shortcuts_config.json：每项写 shortcutId、label（$string 引用）、icon（$media 引用）与 wants（bundleName、moduleName、abilityName、parameters，parameters 的值为字符串）。
2. EntryAbility 的 onCreate/onNewWant 把 Want 交给路由器；路由器按 parameters 里的源端 extras 键识别快捷方式或通知入口，冷启暂存、热启直跳到目标页；目标页兼容路由器实际传入的参数形态（Map 或参数类）。
3. 无权写这些文件的任务，把入口声明、Want 分支、参数键与目标页参数形态作为跨切片草稿或带负责方的移交项交出；收尾验收沿“入口声明 → EntryAbility → 路由分支 → pushPathByName”逐段在代码中找到落点，排除注释命中。 应用内菜单能到达目标页，不能抵作快捷方式入口已完成；源端有 shortcuts.xml、工程里转换出的快捷方式图标和字符串却没有任何引用时，按入口声明缺写者处理。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-c699af1f5c3b03105480](../../../store/cases/case-c699af1f5c3b03105480/8355cf8caf643dadffaa83c57e0c287cde3f437615e65ffceb2d2205f23bf324.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`8355cf8caf643dadffaa83c57e0c287cde3f437615e65ffceb2d2205f23bf324`
- [case-e46b2ec906e27e995eec](../../../store/cases/case-e46b2ec906e27e995eec/7786433173a5116311ae0b7618cb90f36fa138c211861951cbfee3de0c496d53.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`7786433173a5116311ae0b7618cb90f36fa138c211861951cbfee3de0c496d53`
