# 经桌面快捷方式或通知点击进入的页面：module.json5 快捷方式声明、EntryAbility 的 Want 分支与目标页参数都要有确定写者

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 AOSP frameworks/base tag android-16.0.0_r4（ShortcutParser 与 r2 相同）的 ShortcutParser、ShortcutService，另比对 7.1.0_r1、7.1.2_r39、8.0.0_r1、8.1.0_r81、9.0.0_r1、9.0.0_r61、10.0.0_r1、10.0.0_r47、11.0.0_r1、11.0.0_r48、12.0.0_r1、12.0.0_r34、12.1.0_r27、13.0.0_r1、13.0.0_r84、14.0.0_r75、15.0.0_r36 的 ShortcutService；android-36.1 的平台资源与源码。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓静态快捷方式由系统从 main activity（声明了 ACTION_MAIN 与 CATEGORY_LAUNCHER intent filter 的 activity）上名为 android.app.shortcuts 的 meta-data 所指的 xml 资源解析；每个 <shortcut> 的 android:shortcutId 必须是非空的字符串字面量（不能用资源引用），android:shortcutShortLabel 必须是字符串资源引用，两者取不到时这一项被丢弃，shortcutLongLabel 和 icon 可省；启用的快捷方式要有至少一个 action 非空的 <intent>，没有或 action 为空也被丢弃，与已解析项 id 重复的也被丢弃；系统给第一个 intent 加上 FLAG_ACTIVITY_NEW_TASK、FLAG_ACTIVITY_CLEAR_TASK、FLAG_ACTIVITY_TASK_ON_HOME，点快捷方式时先结束这个任务里原有的 activity 再按 intent 列表启动，这个任务退到底时回到桌面。设备的系统配置没有另设 max_shortcuts 时，每个 activity 最多解析的项数：Android 7.1–9 为 5，Android 10 为 10，Android 11 起到 Android 16 为 15，到上限后其余项不解析
- 〔做法第 1 步〕快捷方式要在 module.json5 abilities 里需要它的 UIAbility 下配置 metadata 才对该 UIAbility 生效；metadata 的 name 必须是 ohos.ability.shortcuts，resource 写资源索引（不超过 255 字节），如 $profile:shortcuts_config 指向 /resources/base/profile/shortcuts_config.json
- 〔做法第 1 步〕快捷方式的 shortcutId 取值为不超过 63 字节的字符串，不支持用 $string 资源索引配置，不可缺省；wants 可缺省，缺省为空
- 〔做法第 1、2 步〕快捷方式 wants 里的 parameters 是拉起快捷方式时带的自定义数据，只支持字符串类型的值，键和值都最长 1024 个字符；bundleName、moduleName、abilityName 分别是目标包名、模块名、组件名
- 〔做法第 2 步〕UIAbility 冷启动时系统依次触发 onCreate、onWindowStageCreate、onForeground，入口 want 在 onCreate 里拿到；UIAbility 实例已创建、再次被启动时不再走 onCreate，而是依次触发 onNewWant、onForeground，新的 want 在 onNewWant 里拿到
- 〔做法第 1、3 步〕shortcuts_config 每项的 label 是快捷方式对外显示的文字，取不超过 255 字节的字符串或 $string 资源索引，可缺省（缺省为空）；icon 取资源文件索引（如 $media:…），可缺省（缺省为空）；visible（API 20 起）为 false 时不显示该快捷方式，缺省 true
- 〔做法第 1、3 步〕鸿蒙应用的 UIAbility 没有配置 ohos.ability.shortcuts metadata、只把安卓 shortcuts.xml 原样放进 rawfile 时，桌面长按应用图标只有卸载项，没有应用快捷方式；EntryAbility 配有指向 shortcuts_config 的 ohos.ability.shortcuts metadata 时，桌面长按图标列出 profile 里的各项，点任一项按其 wants 拉起应用、parameters 随 Want 送达
- 〔做法第 2、3 步〕NavPathStack.pushPathByName(name: string, param: unknown, animated?: boolean): void（API 10）把名为 name 的 NavDestination 入栈并传 param，API 11 另有 pushPathByName(name: string, param: Object, onPop: Callback<PopInfo>, animated?: boolean)；popToName(name: string, animated?: boolean): number（API 10）回退到从栈底起第一个名为 name 的页面并返回其索引，栈里没有这个名字时返回 -1；animated 默认 true。连续调用几个栈操作时中间过程被忽略、只显示最终结果；应用在后台时调用的栈操作在回到前台时才刷新
