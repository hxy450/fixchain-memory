# 源端应用版本（BuildConfig.VERSION_NAME/CODE 或注入的 getVersionName()）迁为运行时读取包信息，不写成字面量或复制 app.json5 的值

## 何时使用

接线阶段闭合“显示版本号”“按版本码判断更新提示”这类占位时；实现阶段为 Server 头、User-Agent、设备信息版本等对外协议字段填写应用版本时

## 适用情境

源页面用 BuildConfig.VERSION_NAME/VERSION_CODE 显示版本或比较更新提示；目标 app.json5 已写有 versionName/versionCode，页面留有“由服务提供版本”的前向占位。也包括源端协议栈以构造参数接收 appVersion，拼进 Server 头、User-Agent 或 ONVIF FirmwareVersion，上游服务用 getVersionName()（读 PackageManager 包信息）赋值。只处理源端取自 BuildConfig 或运行时包信息的版本值；源端本来就写死在代码里的版本数字（更新日志条目、数据迁移的版本阈值、和服务端比较的固定版本）照源端保留，不因和 app.json5 的值相同而改成运行时读取。

## 原因

复制成页面常量后版本号有两份来源，发版只改 app.json5 时关于页和更新提示就会失准。来源中接手者推理写明“从 AppScope 取版本码、加常量”，随后在两个页面写死版本字面量并删掉占位标记。构造参数注入的值在调用点只露出参数名，不追到赋值点就会按参数名猜一个字面量，对外协议一律报出错误版本。

## 做法

1. 读取 bundleManager.getBundleInfoForSelfSync(bundleManager.BundleFlag.GET_BUNDLE_INFO_DEFAULT) 的 versionName / versionCode。
2. 源端版本值经构造参数注入时，先在源端追到赋值点：赋值来自 BuildConfig 或 PackageManager 包信息的，按上一步读取后传入（可复用工程已有的包信息门面），读取失败才回退；源端赋值本就是常量的照常量保留。
3. 删除占位标记后 grep 页面代码，确认没有与 app.json5 相同的版本字面量。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；平台 API 版本表 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕用 BundleFlag.GET_BUNDLE_INFO_DEFAULT 取到的 BundleInfo 不含 signatureInfo、applicationInfo、hapModuleInfo、ability、extensionAbility 和 permission 信息，但版本字段 versionCode、versionName 在内
- 〔原因 / 做法第 1 步〕BundleInfo.versionCode 是应用包的版本号、versionName 是版本文本描述，分别对应 app.json5 里配置的 versionCode、versionName 字段
- 〔做法第 1、2 步〕bundleManager.getBundleInfoForSelfSync(bundleFlags: number): BundleInfo（首段 @since 10）同步取当前应用的 BundleInfo，异步版 getBundleInfoForSelf(bundleFlags: number): Promise<BundleInfo>（首段 @since 9）另有 callback 重载；从 '@kit.AbilityKit' 导入 bundleManager，bundleFlags 传 bundleManager.BundleFlag 的值；声明和文档对这两个接口列出的错误码只有 401（必填参数没给或参数类型不对）
- 〔适用情境 / 做法第 2 步〕安卓 PackageManager.getPackageInfo(packageName, flags) 返回的 PackageInfo.versionName 是清单 <manifest> 的 versionName 属性，清单没写时为 null；PackageInfo.versionCode（int）已废弃（API 28 起），getLongVersionCode()（API 28 起）返回把 versionCodeMajor 放在高 32 位、versionCode 放在低 32 位合成的 long；没有这个包或它对调用方不可用时 getPackageInfo 抛 NameNotFoundException，API 33 起另有接收 PackageInfoFlags 的重载
