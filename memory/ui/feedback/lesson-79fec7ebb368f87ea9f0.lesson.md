# 源端失败处理把异常交给日志、界面错误字段取本地化资源时，目标不把 Error.message 当界面文案：原始异常只进 hilog

ID：`lesson-79fec7ebb368f87ea9f0` · 版本：1

[本主题](index.md)

## 何时使用

功能实现阶段，迁移服务或 ViewModel 的 catch 与失败处理（fail、onError 一类），决定写进界面状态的错误文案与日志内容时

## 适用情境

源端 catch 把异常交给 Log.e 等诊断日志，界面状态的 error 字段取字符串资源（如“播放失败”），取消一类异常另行重抛或忽略；目标播放条、提示行直接渲染状态里的错误文本；目标 catch 准备优先用非空的 Error.message，资源文案只作兜底。

## 原因

异常消息是写给开发者的技术文本，没有本地化，内容随底层实现变化（如文件描述符错误显示成 Bad file descriptor）；写进界面状态后用户看到原始异常，源端的本地化失败提示只在消息为空时才出现。

## 做法

1. 沿源端 catch 到失败处理分别核对两个去向：日志参数收原始异常（按工程的 hilog 约定记录 String(error)，或 BusinessError 的 code 与 message），界面错误字段取与源端同一个字符串资源（代码内取值传 $r('app.string.x').id）；不写“Error.message 优先、资源兜底”。
2. 保留源端的分流：取消一类异常照源端重抛或提前返回，过期请求不改当前状态，只有当前请求的失败才写失败状态。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-3a2458024a9bfdc9f396](../../../store/cases/case-3a2458024a9bfdc9f396/7313252925f3351fbd29bb469dbf3c42117a1a29836f36670aeccaea01a41c2d.json) · 结论：diagnosis, recommendation:1
  卡片版本：`7313252925f3351fbd29bb469dbf3c42117a1a29836f36670aeccaea01a41c2d`
