# 源端写首启默认偏好后靠新建主界面 Activity 生效时，目标换页不重跑启动代码，要显式重跑

## 何时使用

规格决策与启动接线阶段，把首启写默认值、引导页结束后新建主界面的流程迁成路由时

## 适用情境

源入口在首启分支写默认偏好后打开引导页并 finish()，引导完成时重新启动主界面 Activity，由它的 onCreate 按新偏好设主题等；目标准备用返回或替换页面回到主页。

## 例外与边界

- 依赖这些偏好的步骤本来就订阅偏好变化、写入后即时生效

## 原因

源端靠新建 Activity 让启动链按新偏好再跑一遍；目标路由返回或替换页面不会重跑 EntryAbility 的启动代码，首启仍停在写入前的状态。

## 做法

1. 写入首启默认值后（或引导结束时）显式重跑依赖这些偏好的步骤，如主题解析与色板下发；规格写流程时把源端的 finish() 与重新启动主界面一并写出。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1（Activity、Context）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Context.setTheme 要在该 Context 实例化任何视图之前调用（例如 setContentView、LayoutInflater.inflate 之前）
- 〔原因〕UIAbility 的 onCreate 只在首次创建该实例时触发；冷启动依次走 onCreate、onWindowStageCreate、onForeground，从后台回到前台走 onNewWant、onForeground。同一窗口内用页面路由换页不创建 UIAbility 实例，这两个启动回调不会再执行
- 〔原因〕router 的 back 返回上一页时目标页面不会重新构建：它的 aboutToAppear 不重跑，只在再次显示时触发 onPageShow
- 〔原因〕router 的 replaceUrl 销毁当前页并装入目标页；目标页是新建的实例，它自己的 aboutToAppear 会执行，但 UIAbility 里的启动代码不会因此重跑
- 〔做法第 1 步〕ApplicationContext.setColorMode(colorMode: ConfigurationConstant.ColorMode): void（API 11 起，仅主线程）可在运行中设置应用深浅色，要在 loadContent 装载页面之后调用；ConfigurationConstant 从 @kit.AbilityKit 导入
- 〔做法第 1 步〕AppStorage 里某个 key 的值一变，绑定它的 @StorageLink、@StorageProp 变量都同步修改并刷新 UI；用 AppStorage.get 一类接口读出的普通变量不带刷新能力
- 〔例外与边界〕preferences 的 on('change', callback: Callback<string>) 在默认的 XML 存储模式下，要在值变更并执行 flush() 之后才回调；GSKV 模式（API 18 起可选）变更后无需 flush 即回调
