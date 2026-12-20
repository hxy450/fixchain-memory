# 源端应用版本（BuildConfig.VERSION_NAME/CODE 或注入的 getVersionName()）迁为运行时读取包信息，不写成字面量或复制 app.json5 的值

ID：`lesson-a6ed8a9c6017ddb73beb` · 版本：3

[本主题](index.md)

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

## 来源（按需复核）

- [case-ce6c180aede0174fb974](../../../store/cases/case-ce6c180aede0174fb974/9be7ca3f7e90fec56b4b984c9e76647a3b8d7cbf23a52e39ca210e6eebc38516.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`9be7ca3f7e90fec56b4b984c9e76647a3b8d7cbf23a52e39ca210e6eebc38516`
- [case-f935850c669c48f05a00](../../../store/cases/case-f935850c669c48f05a00/94e03f50814a91c04a7cc992ec5f5dbeafc2c804bba38c24d0263ac5ba8b48d2.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`94e03f50814a91c04a7cc992ec5f5dbeafc2c804bba38c24d0263ac5ba8b48d2`
