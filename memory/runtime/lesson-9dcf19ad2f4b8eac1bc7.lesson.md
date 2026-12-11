# 安卓前台服务迁到 Stage 时，按后台行为选承载方式，并把扩展基类和清单类型成对落地

ID：`lesson-9dcf19ad2f4b8eac1bc7` · 版本：1

[本主题](index.md)

## 何时使用

源 Service 用 startForeground 保持任务运行，目标方案或代码写了 ServiceExtensionAbility、extensionAbilities.type: "service"，或更换扩展基类后仍沿用旧 type 和注册说明。把 backgroundModes 写进扩展条目时也适用。

## 适用情境

用于为三方 Stage 应用确定后台任务的承载方式，以及实现、集成时写扩展注册。要区分应用后台服务、UIAbility 长时任务和由系统择机触发的延迟任务。

## 例外与边界

- 已具备对应设备和权限条件，且项目 SDK 导出、继承类、srcEntry、type 及注册说明一致时，沿用已有注册。
- 安装成功只确认该设备接受这份包。需要后台持续运行、启动或连接服务时，验收仍以目标设备执行相应业务路径为准。

## 原因

Stage 安装器按清单 type 判定扩展类型及特权，编译器按 SDK 和代码的继承关系检查，两处可以分别通过或失败。字段放错层会直接挡住构建，type 指向受限扩展会让用户无法安装。

## 做法

1. 看到源 startForeground 或扩展基类被替换时，把实际后台行为、目标设备/API、SDK kit 导出和 module.json5 的登记项对到同一行。三方 Stage 的公共 SDK 没有 ServiceExtensionAbility 配对，后续承载方式按下面各自的条件选。
2. 业务可用 Stage 长时任务时，在发起申请的 UIAbility 对应 abilities[] 条目填 backgroundModes，并声明 ohos.permission.KEEP_BACKGROUND_RUNNING。实际为非托管上传下载才用 dataTransfer 并按要求更新通知进度；符合平台计算任务类别时，PC/2in1 可用 taskKeeping，其他设备须 API 21 起且获 ohos.permission.KEEP_BACKGROUND_RUNNING_SYSTEM，条件不满足时记录能力缺口或走获批回退。
3. 选定长时任务模式后，API 12 起可从 @kit.BackgroundTasksKit 导入 backgroundTaskManager，传该 UIAbility 的 context、模式字符串数组和 WantAgent 调用 startBackgroundRunning，按实际获准及通知结果更新状态。业务结束通过同一 context 调用 stopBackgroundRunning，若使用 API 21 起的多任务请求重载则按本次任务 ID 停止。
4. 独立应用后台服务在受支持的 API 20 起 PC/2in1 设备且应用已获对应 ACL 时，从 @kit.AbilityKit 继承 AppServiceExtensionAbility，在 extensionAbilities[] 设 type: "appService" 并用 srcEntry 指向该文件，该条目省略 backgroundModes。授权条件为已获 ohos.permission.SUPPORT_APP_SERVICE_EXTENSION，或 MDM 应用已获 ohos.permission.SUPPORT_APP_SERVICE_EXTENSION_ADVANCED；设备或授权条件不满足时按实际任务走受支持方式或记录缺口。
5. 任务允许由系统按条件延迟调度时，Stage API 9 起从 @kit.BackgroundTasksKit 继承 WorkSchedulerExtensionAbility，注册为 extensionAbilities[].type: "workScheduler"，srcEntry 指向该类文件。必须持续执行的任务按实际后台业务选择前两种受支持方案。
6. 改了继承类就一并更新 srcEntry、type 及源文件和交接里的注册说明，三方应用移除误留的特权 type: "service"。当轮不能编译或安装时，注册和设备可用性分别保留待验证状态。

## 可选检查

- 对当前产物核对 extends、kit 导出、srcEntry、type 和字段归属，构建后在目标设备执行 hdc install 并走所选服务或任务入口。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-b92afb07b8ec2465afcf](../../store/cases/case-b92afb07b8ec2465afcf/c8d26d6747e48807b681824264cd3f19b26ea236d1a5263de561413bea3c3489.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c8d26d6747e48807b681824264cd3f19b26ea236d1a5263de561413bea3c3489`
