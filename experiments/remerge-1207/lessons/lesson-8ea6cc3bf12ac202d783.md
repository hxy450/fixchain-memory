<!-- lesson-8ea6cc3bf12ac202d783 · 由 lesson-8e0e9fe5373a2bbe47af 那组卡重新归并 · 新建 -->

# 页面消费所在窗口的系统避让值，或源端给 Activity 窗口设属性时，绑定对应主窗口并等它就绪

## 何时使用

全屏主窗口内的前景需要动态避让，或在 Stage 应用的启动链中同步系统栏、隐私窗状态。

## 适用情境

源端布局把前景放在系统栏外，或在 Activity 的 window 上配置栏外观及窗口属性。目标全屏页的已有主窗口安全区只被读成一次快照，页面另用 getLastWindow 读或监听，或初始化服务在 UIAbility.onCreate 就用 getLastWindow 写入窗口。

## 例外与边界

- 实际承载内容的是应用子窗时，布局读该子窗自己的避让区。系统栏属性使用应用主窗口。按页面可见性生效的窗口开关仍在页面显示与隐藏处成对处理。

## 原因

避让数据和窗口设置都绑定到具体窗口。窗口栈顶会随额外窗口变化，Ability 创建时也可能还没有主窗口。

## 做法

1. 源前景需要实际窗口的系统避让，或源代码对 Activity 自己的 window 写属性，而目标用 getLastWindow 或在 onCreate 提前写窗时，先沿宿主的 getMainWindowSync、getWindowAvoidArea、avoidAreaChange 定位当前页面对应的 WindowStage 和主窗口入口。
2. 全屏主窗口里的页面优先消费这个主窗口已经维护的响应式安全区。仅有快照且页面需随窗口变化时，在同一个主窗口上用 getWindowAvoidArea 取初值和 on('avoidAreaChange') 更新，自己注册的回调在脱离该窗口时用同一回调注销。
3. 可见系统栏按事件类型更新，状态栏和三键导航栏用 TYPE_SYSTEM，支持底部导航指示区的版本另读 TYPE_NAVIGATION_INDICATOR，同一底边的两区取较大值。页面加载且 UIContext 就绪后把矩形的 px 换成 vp 再用于布局。
4. 在 onCreate 保存系统栏颜色和隐私配置，待 onWindowStageCreate 用 windowStage.getMainWindowSync() 向服务注入窗口，再向主窗口写入系统栏属性。源端确有私密显示要求且已具备 PRIVACY_WINDOW 权限时，向承载该内容的窗口写 setWindowPrivacyMode，配置变化和窗口替换沿用同一应用入口。

## 可选检查

- 真机在额外应用窗口出现后重进目标页，确认顶部操作仍在状态栏下方且可点击。核对取初值、注册与注销监听用的是同一个 Window。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕Android Activity.getWindow() 返回这一 Activity 持有的 Window，该对象承载其窗口属性。
- 〔标题 / 原因 / 做法第 1 步〕从 @kit.ArkUI 导入 window 后，getLastWindow(ctx: BaseContext): Promise<Window> 和 getLastWindow(ctx: BaseContext, callback: AsyncCallback<Window>): void 自 API 9 可用，取当前应用中层级最高且已显示的子窗口。没有已显示的子窗时取主窗口，窗口为空或销毁可报 1300002。
- 〔原因 / 做法第 1、4 步〕Stage 模型中系统在 UIAbility 创建后才建立 WindowStage。API 9 起可在 UIAbility.onWindowStageCreate(windowStage: window.WindowStage): void 用 @kit.ArkUI 的 WindowStage.getMainWindowSync(): Window 同步取得该 Stage 主窗口。
- 〔原因 / 做法第 2 步〕在主窗口全屏详情页使用 getLastWindow 得到非主窗口并以其避让区布局时，真机上的顶部分享按钮与状态栏重叠且点击无响应。
- 〔例外与边界 / 做法第 2、3 步〕@kit.ArkUI 的 Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea 自 API 9 获取当前 Window 自己的避让区，应用子窗可就其内容查询，全零代表空。全局悬浮窗、模态窗或系统窗口需先启用系统避让区。
- 〔做法第 2 步〕@kit.ArkUI 的 Window.on(type: 'avoidAreaChange', callback: Callback<AvoidAreaOptions>): void 和 off(type: 'avoidAreaChange', callback?: Callback<AvoidAreaOptions>): void 自 API 9 开始支持。当前签名的 window.AvoidAreaOptions 自 API 12 提供 type 与 area。off 传原回调只移除对应监听，省略会移除此事件的全部监听。
- 〔做法第 3 步〕AvoidAreaType.TYPE_SYSTEM 自 API 7 表示状态栏及三键导航栏的系统区域，TYPE_NAVIGATION_INDICATOR 自 API 11 表示底部导航区域。两段从同一底边起算且一段覆盖另一段时，覆盖深度是两段中较大者，AvoidArea.topRect 和 bottomRect 的 height 单位为 px。
- 〔做法第 3 步〕Stage 模型中，@kit.ArkUI 的 Window.getUIContext(): UIContext 自 API 10 可用，UIContext.px2vp(value: number): number 自 API 12 用当前窗口生效的密度转换。窗口页面加载完成且 UIContext 初始化时结果才可靠。
- 〔例外与边界 / 做法第 4 步〕应用主窗口在全屏或最大化模式中，import { window } from '@kit.ArkUI' 后可用 Window.setWindowSystemBarProperties(systemBarProperties: SystemBarProperties): Promise<void>（API 9 起）设置状态栏和三键导航栏的属性。子窗口调用不生效。主窗口分屏等非全屏、非最大化模式下配置待进入全屏或最大化时生效。OpenHarmony 5.0.0 起处于自由窗口状态时调用不生效。
- 〔做法第 4 步〕@kit.ArkUI 的 Window.setWindowPrivacyMode(isPrivacyMode: boolean): Promise<void> 自 API 9 可用，需要 ohos.permission.PRIVACY_WINDOW。true 禁止截图与录屏并在退后台后的任务卡片上显示遮罩，false 关闭窗口隐私模式，未设置时默认关闭。
