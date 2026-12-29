# 源端只在 onConfigurationChanged 里按方向改界面时，目标挂载时不补执行该动作

## 何时使用

界面实现阶段，把源端方向变化回调里改界面状态的逻辑接到目标监听、决定页面挂载时的初始状态时

## 适用情境

源 Activity 以 configChanges（含 orientation、screenSize）接管旋转，页面只在 onConfigurationChanged 里按新方向改控件状态（如横屏收起卡片），视图创建路径只按偏好或默认值初始化；目标用 mediaquery 或窗口尺寸变化监听实现。

## 例外与边界

- 源端视图创建路径本身读取方向，或有 layout-land 变体时，挂载时照源端按当前方向取初始状态

## 原因

该回调只在配置变化发生时执行；挂载时按当前方向补跑一次，事件动作就变成了进入页面的初始状态，盖过保存的偏好。

## 做法

1. 这段动作只放进方向或窗口变化监听；挂载时只按偏好或默认值初始化，不按当前 matches 补执行回调分支。
2. 规格和派工带触发时机写成两条验收（转到横屏时收起且不落盘、转回按偏好恢复；横屏下直接进入按偏好显示），不缩写成“横屏强制收起”。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1；平台资源 android-36。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕Activity#onConfigurationChanged 只在 Activity 运行中配置发生变化时回调、创建时不调：清单 configChanges 列出的变化走这个回调，没列出的变化销毁重建 Activity。两类例外没列出也不重建：不足以算显著的尺寸类变化（只走回调）；Android 8 起的 mcc、mnc 变化（清单用 recreateOnConfigChanges 列出时才重建）。
- 〔适用情境〕targetSdk 13 起旋转同时改变 screenSize，configChanges 要连 screenSize 一起列出才由应用接管旋转；targetSdk 低于 13 时 screenSize 变化总由应用自己处理。
- 〔适用情境〕回调不只因旋转触发：configChanges 列出的任一项变化（如 uiMode、keyboardHidden）都会调用它，newConfig.orientation 是当时的方向。
- 〔例外与边界〕由应用接管配置变化时系统不重建 Activity，已创建的视图不会自动换成 layout-land 的布局，要代码自己重新取资源和填充视图。
- 〔做法第 1 步〕this.getUIContext().getMediaQuery().matchMediaSync('(orientation: landscape)') 返回的 MediaQueryListener 带申请时的首次查询结果 matches（当时信息未初始化则为 false）；旧的 mediaquery.matchMediaSync 自 API 18 废弃。
- 〔做法第 1 步〕MediaQueryListener.on('change', callback) 在媒体属性变更时回调，开发指南写的是任一媒体特征改变都会触发、回调里带当时的匹配结果。
- 〔做法第 2 步〕module.json5 里 abilities 的 orientation 缺省为 unspecified（由系统判断显示方向）；要受系统旋转锁控制地随传感器旋转用 auto_rotation_restricted。
