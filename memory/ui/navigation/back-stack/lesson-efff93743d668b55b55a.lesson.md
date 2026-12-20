# 唯一页面被压在空的 Navigation 首页之上时，由栈底 NavDestination 自身的 onBackPressed 接管返回（不写在 @Entry 页，@Entry.onBackPress 收不到）：size()<=1 时 moveAbilityToBackground 退后台、不出栈露出空白宿主；源端未覆写返回时按 Activity finish() 同时执行 onDestroy 的释放并复位页面实例态，参照设备实测为 HOT 恢复时才保留实例

ID：`lesson-efff93743d668b55b55a` · 版本：6

[本主题](index.md)

## 何时使用

规格提取与入口装配阶段，为单 Activity 应用确定根页面的返回语义、搭建 Navigation 入口壳并决定首页放在 Navigation 内容区还是首次 push 时；页面转换阶段为首启引导页、主菜单等可能成为栈底的页面接返回时；把注入经验转成派工要求、确定栈底返回的生命周期效果时

## 适用情境

安卓启动 Activity 未覆写 onBackPressed，也没有 OnBackPressedDispatcher、BackHandler 或 KEYCODE_BACK 处理（含 Compose NavHost 的起始目的地），返回键走 Activity 默认行为：默认 finish()，onDestroy 执行（如释放音乐、关闭数据源），实例态（输入框文字、所选值、播放位置）丢失，进程与静态单例保留；部分 Android 12+ 设备与启动方式下任务根 Activity 改为移到后台、onPause 存档、onResume 读档，以参照设备实测为准。目标按 Navigation + NavDestination 模板，用内容为空的 Navigation 首页在启动时 pushPathByName 压入唯一页面，或启动页已生成为 NavDestination、入口只能首次 push。也包括源端根 Activity 自己注册按状态启用的 OnBackPressedCallback（如锁屏时只提示、暂停预览时恢复、先关弹出面板），未消费时才走 Activity 默认行为，目标根页同样由入口 Navigation 首次 push。

## 原因

“空栈时返回退出应用”只对 Navigation 首页成立；唯一页面被压栈后栈深为 1，返回会把它弹出，露出空白首页，应用仍在前台。栈内有 NavDestination 时返回先交栈顶 NavDestination，返回 false 即出栈，@Entry 页的 onBackPress 不会被调用，把兜底写在 @Entry 页等于没写。来源中“由根页接管”被三个 agent 读成 @Entry 入口页，“按 Activity 默认退到后台”被规格写成“默认退后台”。把“Activity 默认返回”一律当成退后台，还会漏掉 finish() 的释放与复位：再次进入仍保留输入框文字、所选值与音乐播放位置；改用 terminateSelf 又会结束鸿蒙进程、丢失源端保留的静态局面。另一应用中注入的一行提醒被编排者写进派工当作源码事实，参照设备（以 am start 启动的 SDK 37 模拟器）实测却是 finish。

## 做法

1. 在每个可能成为栈底的 NavDestination（冷启首页、首启引导页、清栈回根后的页，或它们共用的裁决函数）的 .onBackPressed 中按栈深判断：navPathStack.size() <= 1 时取 UIAbilityContext 调用 moveAbilityToBackground() 并 return true，消费返回、不出栈（不用 terminateSelf，以保留进程与静态单例）；不写在 @Entry 页的 onBackPress。源端未覆写返回时同时执行源 onDestroy 的释放并把页面实例态复位到 onCreate 初值，下次 onShown 重走 onCreate 的初始化，只有参照设备实测返回后再启动是 HOT 恢复原实例时才省略复位。栈深大于 1 时不拦截；页面上的对话框或抽屉打开时先由它们消费返回。
2. 源端有返回处理（onBackPressed 覆写，或按状态启用的 OnBackPressedCallback）时按源端逻辑实现：由状态拥有方（如 ViewModel）提供一个按源端回调优先级返回“是否已消费”的裁决方法，栈底 NavDestination.onBackPressed 先关页内覆盖层、再调用它，都未消费才走上一步的栈深分支；宿主页由其他任务负责时把这条接线登记为移交，不用“由 Navigation 返回拦截承载”一类注释代替实现；对 onBackPressed 的可用 API 版本有疑问时查本机 SDK 声明或编译验证，不因猜测回避。首屏不必是 NavDestination 时，也可把它作为 Navigation 根内容常驻、不压栈，空栈返回按系统默认处理。
3. 列出所有会把栈收成只剩根页的路径（冷启动首次 push、首启引导、深链清栈重建、删除或克隆后清栈回根），确认它们都由同一个栈底返回处理接管，不只覆盖冷启动。
4. 规格提取时，源端根页没有返回处理、依赖 Activity 默认行为，也要在导航规格写出栈底返回的可验收项，锚点指向栈底页的 onBackPressed，不写“系统默认/默认退后台”：列出 finish 的可观察效果（onPause、onStop、onDestroy 各做什么，哪些实例态回初值，哪些静态单例保留），无法确认参照行为时把“返回后再启动的页面状态”写成待核验收项；编排派工不把经验的通用结论写成“源 Activity 默认 = …”的源码事实。

## 可选检查

- 冷启动后按一次返回：应用退到桌面且进程与静态局面保留，再次进入时页面实例态与参照设备一致（finish 时回到初值）；出现空白页或应用仍在前台，说明返回链路漏接。

来源支持：6 张卡 · 已知 5 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

## 来源（按需复核）

- [case-16af2a52e0c933739747](../../../../store/cases/case-16af2a52e0c933739747/2a5a5bcaf0c0812c31c352d077fdaf3b6913f4571f19bb16d3d504653c42b430.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`2a5a5bcaf0c0812c31c352d077fdaf3b6913f4571f19bb16d3d504653c42b430`
- [case-2dea2d3dfbb240dc6663](../../../../store/cases/case-2dea2d3dfbb240dc6663/f6e355a491ce4d165ac7c526370af80f6d241439574e6e69459df64f160be522.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`f6e355a491ce4d165ac7c526370af80f6d241439574e6e69459df64f160be522`
- [case-4da27202d292222a1bb5](../../../../store/cases/case-4da27202d292222a1bb5/e82a37077450bd57911412b40790db6808175045df4248bd4866fe7339f08832.json) · 结论：diagnosis, recommendation:4
  卡片版本：`e82a37077450bd57911412b40790db6808175045df4248bd4866fe7339f08832`
- [case-65b537ef55556598f2ee](../../../../store/cases/case-65b537ef55556598f2ee/772f49bfd5471f4be4d1fb7a712193bef0c1a54c47b09028031a48125aa956d1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`772f49bfd5471f4be4d1fb7a712193bef0c1a54c47b09028031a48125aa956d1`
- [case-e8db862eb02b52da96d0](../../../../store/cases/case-e8db862eb02b52da96d0/b8f43470f7d63435c8faada49b1d83b8b2f07b44e4f52ab25a7e7977f954a15f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b8f43470f7d63435c8faada49b1d83b8b2f07b44e4f52ab25a7e7977f954a15f`
- [case-f80e125586e1709cf157](../../../../store/cases/case-f80e125586e1709cf157/213dbeacfd60bb5f0c91a23b5ba6f284d4b64605bc2d5f38fa0e527c9bf921ec.json) · 结论：diagnosis, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`213dbeacfd60bb5f0c91a23b5ba6f284d4b64605bc2d5f38fa0e527c9bf921ec`
