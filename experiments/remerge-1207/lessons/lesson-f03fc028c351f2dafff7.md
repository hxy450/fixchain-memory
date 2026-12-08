<!-- lesson-f03fc028c351f2dafff7 · 由 lesson-a8452bfea5d42d3dcae3 那组卡重新归并 · 新建 -->

# 源端按浅色栏标志或主题切换图标深浅时，在主窗口就绪后由主题服务统一设置

## 何时使用

把 Android Activity 的系统栏前景颜色迁为 ArkUI 窗口属性，或把主题服务接入 EntryAbility 主窗时。

## 适用情境

源主题通过 windowLightStatusBar、windowLightNavigationBar 或 WindowInsetsController 的浅色栏外观控制背景上的图标极性。目标只设栏背景、同时在壳和主题服务写固定白色，或在 onCreate 启动主题服务时用 getLastWindow 获取还未创建的主窗。

## 例外与边界

- 没有运行时覆盖且已解析的源主题始终使用同一极性时，随源环境保持该常量，浅色主题也可以使用亮图标。
- navigationBarContentColor 用于三键导航栏，手势指示区域的背景和避让按该导航模式的窗口契约处理。

## 原因

浅色栏标志描述的是需要配深色前景的栏外观。壳层与主题服务都写属性会互相覆盖。主题在主窗创建前就绪时，状态已计算也还没有可应用的窗口。

## 做法

1. 先解析源端两条栏各自的主题与运行时标志。标志真取深色前景 #FF000000，假取亮色前景 #FFFFFFFF，整条源主题链都缺省且无代码覆盖时按假处理。浅色和深色主题按各自生效结果接到主题色资源，同一主题内的两条栏可取不同极性。
2. 在 onCreate 读取主题和窗口设置的期望值，在 onWindowStageCreate 用 windowStage.getMainWindowSync() 把所属主窗传给主题服务并应用当前值。新窗口重新绑定并应用，窗口销毁时清掉旧引用。
3. 由一个主题服务给主窗调用 setWindowSystemBarProperties，把状态栏前景写入 statusBarContentColor，有三键导航外观要求时独立写入 navigationBarContentColor。应用内主动切换时由主题状态更新触发，跟随系统时从 onConfigurationUpdate 接收变化并按有效值更新，入口壳移除重复的固定色写入。
4. 原来已有窗口隐私开关也由同一主窗接线承接其原设置。源需求为隐私模式且声明对应权限时，在主窗就绪后调用 setWindowPrivacyMode，开关关闭时传 false。

## 可选检查

- 在可设置系统栏属性的手机全屏主窗上，对照源端浅色、深色与主题切换后的系统栏前景。启动恢复主题时也检查首屏。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；Android 系统栏官方说明。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1 步〕安卓 PhoneWindow 建立 Decor 时分别从生效主题取 windowLightStatusBar 和 windowLightNavigationBar，属性在主题链均缺省时各自回落为 false，早期的平台主题写法与运行时窗口外观标志都可影响相应栏，true 请求浅色栏的深色前景，false 对应该栏亮色前景。
- 〔原因 / 做法第 2 步〕Stage 模型中 @kit.AbilityKit 的 UIAbility.onWindowStageCreate(windowStage: window.WindowStage): void（API 9）在 WindowStage 创建时回调，@kit.ArkUI 的 window.WindowStage.getMainWindowSync(): Window（API 9）同步取得该 Stage 的主窗口。
- 〔做法第 2 步〕Stage 模型下 @kit.AbilityKit 的 UIAbility.onWindowStageDestroy(): void（API 9）在该 Ability 的 WindowStage 销毁时通知。
- 〔做法第 3 步〕@kit.ArkUI 的 window.Window.setWindowSystemBarProperties(systemBarProperties: SystemBarProperties): Promise<void>（API 9）设置主窗状态栏和三键导航栏属性，在自由窗口及未处于全屏或最大化的模式有生效限制，子窗调用不生效。
- 〔例外与边界 / 做法第 3 步〕window.SystemBarProperties.statusBarContentColor?: string 和 navigationBarContentColor?: string（API 8）分别控制状态栏和三键导航栏前景，文档给出的未设置默认值均为 #E5FFFFFF，显式设置后对应 isStatusBarLightIcon 或 isNavigationBarLightIcon 不再起作用。
- 〔做法第 3 步〕Stage 模型下继承自 Ability 的 onConfigurationUpdate(newConfig: Configuration): void（API 9，UIAbility 与 Configuration 由 @kit.AbilityKit 导入）接收系统环境配置变化，包括生效的系统颜色模式。
- 〔做法第 4 步〕@kit.ArkUI 的 window.Window.setWindowPrivacyMode(isPrivacyMode: boolean): Promise<void>（API 9）需要 ohos.permission.PRIVACY_WINDOW 且窗口已创建，true 禁止窗口内容截屏录屏并在后台任务卡加蒙层，false 关闭隐私模式。
