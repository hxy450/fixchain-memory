# 网络计划已有必配权限或模块清单只落了局部草稿时，给权限配置指定写者并补齐

ID：`lesson-cebe26d6cd3c0dfe89c9` · 版本：1

[本主题](index.md)

## 何时使用

源合并清单有 INTERNET 或 ACCESS_NETWORK_STATE，目标规格已写网络权限，计划只派 HTTP 封装或网络状态能力。模块清单由另一任务写，或首次创建 requestPermissions 只抄了当前切片的草稿。

## 适用情境

用于拆分和接线 Stage 工程的系统授权网络权限，按实际发请求、加载网络页或读网络状态的能力安排配置。

## 例外与边界

- 请求明确只读本地资源且实现无网络调用时，沿用本地路径。多 HAP 场景中权限已由同一应用的 HAP 声明时沿用。

## 原因

清单承载的是运行时授权。网络代码落盘或构建成功也可能缺权限，设备上会拒绝发送、读取或监听。

## 做法

1. 从合并清单和权限段把目标权限挂到实际网络任务和 module.json5 写者，任务输入写权限段及对应能力，输出写 module.requestPermissions。HTTP 封装、联网 ArkUI Web 对应 ohos.permission.INTERNET，读取默认网络句柄、能力或订阅网络状态对应 ohos.permission.GET_NETWORK_INFO。
2. 网络任务不能写清单时，把具体模块、权限名称、使用点和清单变更交给能写的任务，在返回交接明确是否已落盘。配置任务从全部已安排的网络能力合并同一个 requestPermissions 数组，按 name 去重。
3. 在 module.json5 的 module.requestPermissions 用 { name: 'ohos.permission.INTERNET' }、{ name: 'ohos.permission.GET_NETWORK_INFO' } 分别声明确实使用的权限。这两项为 system_grant，只需按系统授权声明。

## 可选检查

- 首次创建或更换 requestPermissions 时，对照已计划及已出现的 http.request、联网 Web 和网络状态调用，只核有使用而漏声明或漏交接的项。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-63a0f0066a7a0376735f](../../../store/cases/case-63a0f0066a7a0376735f/d718ff4dd50ba6ac13049e17f074d2fa7d8124a2edcae8d67f27b8ce3f13b014.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d718ff4dd50ba6ac13049e17f074d2fa7d8124a2edcae8d67f27b8ce3f13b014`
