<!-- lesson-5ffd8d2d6f0ebf1d5901 · 由 lesson-824031d5fddf81036b54 那组卡重新归并 · 新建 -->

# 源界面随系统栏显隐避让时，用同窗密度换算窗口数据并监听避让区变化

## 何时使用

把 Android 的窗口边距或窗口尺寸交给鸿蒙主窗口级可观察模型，并由页面用数字 padding 或宽高消费时。

## 适用情境

源界面从当前系统栏边距定位前景，横竖屏可能切换系统栏可见性。目标全屏主窗口把 AvoidArea 的边高或 WindowProperties.windowRect 的宽高直接写进 vp 模型，或只订阅 windowSizeChange。

## 例外与边界

- 以状态栏与三键导航栏的实际避让为输入时用 TYPE_SYSTEM。源端底部依赖手势指示条时取 TYPE_NAVIGATION_INDICATOR 对应的底部区。
- 仅在消费方是 vp 时换算一次，已有契约明确提供 vp 的字段直接记入 vp 模型。

## 原因

窗口矩形与避让区矩形按物理像素返回。ArkUI 数字布局参数按 vp 消费，且避让区与窗口尺寸由不同事件更新。

## 做法

1. 源前景跟随可见系统栏避让，且目标主窗口把 getWindowAvoidArea、getWindowProperties 或窗口尺寸回调的数值送到数字 padding、width 或 height 时，把共享模型的单位固定为 vp。源端按栏显隐变化时，从当前可见避让区取值。
2. 从承载页面的 WindowStage 取得主窗口。loadContent 成功后用该窗口的 getUIContext()，首次读取当前避让区和窗口矩形，把 topRect.height、bottomRect.height 及参与布局的 windowRect.width、windowRect.height 各用 uiContext.px2vp 换算一次再发布。
3. 同一主窗口同时注册 windowSizeChange 与 avoidAreaChange，尺寸变了或关心的栏类型变了都走同一个刷新方法，重读避让区与窗口宽高。横屏隐藏、回到竖屏重现系统栏时，按选定类型重读该边并覆写旧值，无矩形占用的边记为 0。
4. 用可观察模型把 vp 值交给实际消费边距的前景层。正常退场时在 onWindowStageWillDestroy 或主动解绑时用原回调引用注销两个监听，换窗口后重新绑定并取初值。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 做法第 1、2 步〕从 @kit.ArkUI 导入 window 后，Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea 自 API 9 起返回应用窗的当前避让矩形，各边 Rect.width 和 Rect.height 为整数 px，TYPE_SYSTEM = 0 包含状态栏和三键导航栏，TYPE_NAVIGATION_INDICATOR = 4 从 API 11 起表示底部导航避让区。
- 〔适用情境 / 做法第 2、3 步〕Window.getWindowProperties(): WindowProperties 自 API 9 起可取当前窗口属性，其 windowRect 是窗口相对屏幕的 px 矩形，windowSizeChange 回调的 Size.width、Size.height 也是整数 px。
- 〔原因 / 做法第 1、2 步〕ArkUI 的 height(value: Length): T 和 padding(value: Padding | Length | LocalizedPadding): T 均从 API 7 起支持数字 vp，固定尺寸组件的内容区是固定尺寸扣除 padding 和边框后的空间。
- 〔例外与边界 / 做法第 1、3 步〕Window.getWindowAvoidAreaIgnoringVisibility(type: AvoidAreaType): AvoidArea 自 API 22 起保留当前隐藏区域的避让几何，要求跟随系统栏显隐时与 getWindowAvoidArea 的当前查询语义不同。
- 〔做法第 2 步〕Stage 模型在主窗口 loadContent 完成并初始化 UI 后，通过 @kit.ArkUI 的 Window.getUIContext(): UIContext（API 10）获取与该窗对应的 UIContext，再调用 px2vp(value: number): number（API 12），其结果为物理像素除以当前窗口生效的像素密度。
- 〔原因 / 做法第 3、4 步〕Window.on(type: 'windowSizeChange', callback: Callback<Size>): void 和 off(type: 'windowSizeChange', callback?: Callback<Size>): void 自 API 7 起监听和注销窗口尺寸事件，注册在主线程进行，拖动和拖拽缩放也可触发。
- 〔原因 / 做法第 3、4 步〕Window.on(type: 'avoidAreaChange', callback: Callback<AvoidAreaOptions>): void 和 off(type: 'avoidAreaChange', callback?: Callback<AvoidAreaOptions>): void 自 API 9 起监听和注销避让区事件，回调带变化的 type 和 area，窗口旋转、显示模式切换和折叠状态变化可触发。
- 〔原因 / 做法第 3 步〕全屏主窗口转横屏时，系统隐藏状态栏产生的避让区变化晚于窗口尺寸回调，仅处理窗口尺寸回调时模型可保留旧的顶部避让值。
- 〔做法第 4 步〕从 @kit.AbilityKit 导入的 Stage UIAbility.onWindowStageWillDestroy(windowStage: window.WindowStage): void 自 API 12 起在 UIAbility 正常退出、WindowStage 即将销毁时触发，异常退出不触发。
