# 源版本显示、比较或更新详情需要当前安装包时，直接读取 BundleInfo 对应字段

ID：`lesson-a0d90edbd25875d08e72` · 版本：2

[本主题](index.md)

## 何时使用

源页面读 `BuildConfig.VERSION_NAME` 作显示或读 `BuildConfig.VERSION_CODE` 比较版本。目标已在 `AppScope/app.json5` 配版本，页面或服务却复制同一版本字面量，或用常量闭合版本提供方的标记。源更新入口还取当前 packageName，而目标按 Android 或 Want 的命名从 BundleInfo 读 bundleName 时也适用。

## 适用情境

用于 Stage 应用读取自己的包信息，为页面或 ViewModel 提供当前版本，包括关于页、更新提示和已确认版本比较。同一份包信息也可给已获批的应用详情入口提供当前包名。

## 例外与边界

- 源值指服务器协议、数据库架构或特定内容的版本时，按原版本的所有者读值。已有端口返回当前安装包元数据时沿用。

## 原因

构建元数据随安装包变化，页面副本可能停留在前一次构建，导致显示旧版本或重复展示、错误抑制更新提示。在 BundleInfo 中猜包名字段会让检查更新路径无法编译。

## 做法

1. 找出源版本读取的消费者。页面或服务中来自应用配置的版本副本改接同一个应用版本提供方，页面按原用途分别取得显示值和比较值。更新详情需要当前包名时，把这个消费者接到同一安装包信息源。
2. Stage API 10 起从 `@kit.AbilityKit` 导入 `bundleManager`，使用 `getBundleInfoForSelfSync(bundleManager.BundleFlag.GET_BUNDLE_INFO_DEFAULT)`。Stage API 9 的版本服务用异步 `getBundleInfoForSelf` 取同一 flag，只在结果可用后发布版本。
3. 向关于页提供 `versionName`，向版本比较与已确认版本记录提供数值 `versionCode`。按页面已有失败或未就绪路径处理读取失败。向需要本应用标识的更新详情传 BundleInfo.name。若目标 Want 或 URI 参数名叫 bundleName，仍把 info.name 作为其值。

## 可选检查

- 只改构建元数据重新安装，核页面显示和版本门槛一起更新，当前码仍以数值比较。
- 当前安装包名称与模板值不同时，核更新详情使用 BundleInfo.name，并让包含该读取的文件进入实际编译。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-5235937ddd5c78dbe0ed](../../store/cases/case-5235937ddd5c78dbe0ed/46e8691c9a380b7020a55b5bb495cfe4e5301c7d03dfaa4c5cfd4a2dac43ab17.json) · 结论：diagnosis, recommendation:6
  卡片版本：`46e8691c9a380b7020a55b5bb495cfe4e5301c7d03dfaa4c5cfd4a2dac43ab17`
- [case-f935850c669c48f05a00](../../store/cases/case-f935850c669c48f05a00/69dfa72ef88368edd0415d1e9f4e42348abeb6abd342525bb8b208074d2011a3.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`69dfa72ef88368edd0415d1e9f4e42348abeb6abd342525bb8b208074d2011a3`
