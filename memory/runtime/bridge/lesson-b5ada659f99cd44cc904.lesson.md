# 源等待分享选择器结果才提示时，用 Share Kit 的完成、关闭和失败信号结算一次

ID：`lesson-b5ada659f99cd44cc904` · 版本：1

[本主题](index.md)

## 何时使用

源分享调用以用户操作结果 resolve 或 reject，页面 await 后才给成功提示，取消或故障走另一分支。目标直接 await ShareController.show() 便提示已导出、发送或完成，或者把所有面板关闭视为成功时命中。

## 适用情境

用于 Stage 系统分享发送端，将面板启动、用户完成分享操作、面板关闭、业务确认及实际失败分别交给对应消费者。

## 例外与边界

- 源只承诺拉起分享面板时以 show 的结果交付启动状态。源要求接收方确认或附件真正送达时，按真实回执给成功。仅有关闭信号且不能辨别完成时，保留未确认或按已批准的替代路径交付。

## 原因

show 交付的是面板拉起，完成操作和关闭由独立回调发出。以拉起代替操作终态会使成功提示压在面板后，取消也到不了源失败出口。

## 做法

1. 看到源的成功提示受 chooser、activityResult 或分享终态控制，而目标只等 show 时，在目标服务给调用方返回代表本次操作的 Promise。以源插件原生回调定成功、取消、拉起故障和用户可见提示。源原本静默取消就保持静默分支。
2. 具备 Share Kit 且系统 API 18 起的设备，从 @kit.ShareKit 导入 systemShare，在 ShareController.show(context, options) 前注册本次 shareCompleted 和 dismiss 具名回调。源以完成分享操作为成功时让 shareCompleted 结算成功。show 抛错或拒绝时送到失败分支。
3. 目标通道已确认用户取消时只有关闭信号，且成功的完成信号会在取消判定之前到达时，按源取消规则以关闭结算。如源 chooser 明确拒绝并使用 Share canceled，则拒绝 Error('Share canceled')。事件先后无保证、完成可迟到或关闭也会发生在无法确认是否送达的路径时，让关闭进入待确认，按实际终态信号和批准的退出规则归口。
4. 每次分享仅结算一次，以本次标记防止回调和异常重复交付，结算时分别用原回调 off 并清掉本次等待。API 11–17 有 show 和 dismiss、缺少 shareCompleted 时，只兑现已证实的拉起或关闭结果，需要区分用户终态则走获准的替代承载。

## 可选检查

- 在实际通道逐项核面板拉起、完成、关闭、拉起失败和连续两次分享。若关闭与完成会同时到达，核事件顺序及实际只提示一次，再核未确认结果未报成功。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-096c031832b60ef8b78e](../../../store/cases/case-096c031832b60ef8b78e/967cefb2a48ad79bfbe217ca3d6a41739ab2037b412ffb6cc25fb1e06066bf03.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`967cefb2a48ad79bfbe217ca3d6a41739ab2037b412ffb6cc25fb1e06066bf03`
