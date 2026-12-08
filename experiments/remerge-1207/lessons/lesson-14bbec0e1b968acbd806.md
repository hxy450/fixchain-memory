<!-- lesson-14bbec0e1b968acbd806 · 由 lesson-f6b95d7d6d0159cb0436 那组卡重新归并 · 新建 -->

# 源端按系统栏或窗口量测布局时，目标把窗口矩形原始 px 写入数值布局前统一换成 vp

## 何时使用

迁移依赖窗口实际避让值或尺寸的布局，在 Stage 应用主窗向共享窗口模型发布数据，或接入同一窗口的尺寸及避让变化时。

## 适用情境

源端以系统栏量测值加布局间距，目标从 `getWindowAvoidArea` 取上下 Rect，并把高度原值直接写到供 `.padding` 消费的窗口模型。同一问题也会出现在把 `windowRect` 宽高当布局宽高，或更新回调绕开了初次换算的写法。

## 例外与边界

- 字段一直以 px 存储且仅传给 px 接口，或者在独立的 Length 消费点显式传带 px 后缀的值并且不与 vp 做数值运算时，保留其 px 契约。
- 供数值布局消费的字段已从同一窗口换算成 vp 时直接读取。API 低于 12 或窗口的 UIContext 尚未初始化时，原始量测留在 px 字段，等换算可用再发布 vp。

## 原因

窗口 Rect 与尺寸回调返回物理像素，ArkUI 数值内边距和宽高按 vp 解释。直接跨单位写入会使布局偏移或尺寸按窗口密度放大或缩小。

## 做法

1. 从源端量测跟到目标的实际布局消费者。看到窗口避让 Rect 的高度或窗口宽高原值进入供数值 `.padding`、`.margin`、`.width`、`.height` 消费的字段时，把 px 到 vp 的转换放在该窗口的写入入口。
2. Stage API 12 起，在主窗内容加载成功且 UIContext 就绪后，取同一个 `mainWindow.getUIContext()`。用 `px2vp` 转换当前实际使用的 `topRect.height` 和 `bottomRect.height`，把共享模型用于布局的 `getWindowProperties().windowRect.width` 和 `.height` 也转换成 vp 后一起发布。
3. 模型已经通过 `avoidAreaChange` 或 `windowSizeChange` 更新时，把回调的 px 矩形或宽高也送到同一换算入口。把源端另加的 dp 间距作为 vp 与换算后的避让值相加。
4. 借已有同窗 `px2vp` 写法对照初始化和回调两条路径。换算不可用时把原始字段标为 px 并报告未接通的 vp 布局，待同窗 UIContext 就绪且支持转换接口后发布 vp。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 做法第 1、2 步〕从 `@kit.ArkUI` 导入 `window` 后，`window.Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea` 自 API 9 支持，返回当前窗口各边的避让 Rect，Rect 的宽高为 px 整数，矩形值全为 0 表示区域为空；`window.AvoidAreaType.TYPE_SYSTEM` 自 API 7 表示状态栏与三键导航栏的系统区域。
- 〔适用情境 / 做法第 1、2 步〕从 `@kit.ArkUI` 导入 `window` 后，`window.Window.getWindowProperties(): WindowProperties` 自 API 9 支持；其 `windowRect: Rect` 字段自 API 7 支持，宽高为整个窗口的 px 整数，同一结构的 `drawableRect: Rect` 自 API 11 表示可绘制区，Stage 需加载页面内容后读取该可绘制区。
- 〔标题 / 原因 / 例外与边界 / 做法第 1、3 步〕ArkUI 通用尺寸属性 `padding(value: Padding | Length | LocalizedPadding): T`、`margin(value: Margin | Length | LocalizedMargin): T`、`width(value: Length): T`、`height(value: Length): T` 自 API 7 支持，LocalizedPadding/LocalizedMargin 自 API 12 可用，宽高自 API 15 另有 LayoutPolicy 重载；四者接收无单位数值时为 vp，Length 中显式标注 px 的字符串按物理像素解释。
- 〔例外与边界 / 做法第 2、4 步〕从 `@kit.ArkUI` 导入 `window` 与 `UIContext` 后，`window.Window.getUIContext(): UIContext` 自 API 10 可取得该窗口的 UIContext；Stage 下 `UIContext.px2vp(value: number): number` 自 API 12 按当前窗口生效的密度计算 px ÷ 密度，窗口内容加载完成前 UIContext 未初始化时不能保证转换准确。
- 〔适用情境 / 做法第 3、4 步〕从 `@kit.ArkUI` 导入 `window` 后，`window.Window.on(type: 'avoidAreaChange', callback: Callback<AvoidAreaOptions>): void` 自 API 9 支持，回调包含避让类型与当前区域，该区的 Rect 尺寸仍为 px；`AvoidAreaOptions` 命名类型自 API 12 声明。
- 〔适用情境 / 做法第 3、4 步〕从 `@kit.ArkUI` 导入 `window` 后，`window.Window.on(type: 'windowSizeChange', callback: Callback<Size>): void` 自 API 7 支持，须在主线程调用，回调 `Size.width`、`Size.height` 是当前窗口的 px 整数；拖动或拖拽缩放后即使尺寸未变也会通知。
- 〔适用情境 / 做法第 3 步〕Android `TypedValue.applyDimension` 将 dp 乘以显示密度得到 px；ArkUI 的 vp 同样是以密度换算物理像素的布局单位，px 与 vp 的比值随屏幕像素密度变化。
