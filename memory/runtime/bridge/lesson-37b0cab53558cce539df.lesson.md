# 源在系统相机前区分无能力、权限拒绝与取消时，按源顺序接到实际相机通道

ID：`lesson-37b0cab53558cce539df` · 版本：1

[本主题](index.md)

## 何时使用

源先测相机能力、申请权限再拉拍照或录像，目标直接 cameraPicker.pick 并用 catch 统一失败，或为出站拍摄增加本应用相机接收 skill。

## 适用情境

用于 Android 拍摄入口迁到 Stage 系统 CameraPicker 或应用直接控制相机的流程。无设备、用户拒绝访问、取消操作和拍摄成功分别交付。

## 例外与边界

- 源本就没有应用侧相机权限门、只用免权限 CameraPicker 时，直接按 Picker 条件进入。只有应用确实作为其他发送方的相机接收者才登记接收 skill。

## 原因

系统能力探测、应用授权、系统确认和结果回调各有不同可达条件。用一次异常处理替换它们会在源本应先拒绝时拉起相机或创建文件，也会误把本应用注册为接收端。

## 做法

1. 从源实际入口列出能力、授权、拉起、结果四段，分别绑定不可用提示、权限拒绝、取消和成功，缺一段按源补齐。已有相同可见顺序时沿用。
2. 先按 canIUse 检查 Camera.Core；源还按硬件或特定摄像头分支时，在有能力的设备按可获支持相机列表及目标模式判断，空列表或未找到指定能力时走源不可用出口。
3. 直接使用 Camera Kit 相机输入时，声明并动态取得 ohos.permission.CAMERA，检查该项授权后再开输入。用系统 CameraPicker 时平台可免此权限；参照入口明确要求在拉起前由应用请求相机权限且要求保留该用户门时，将 requestPermissionsFromUser 作为独立门并声明权限，拒绝时不创建拍摄文件。
4. 通过门后才调用 CameraPicker.pick 或直接相机流程。源用输出文件时只在门通过后准备，并对取消或失败清理未交付文件，成功才提交附件。仅出站拍摄不写相机接收 skill。

来源支持：2 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-29db923e9cadbe8ce53c](../../../store/cases/case-29db923e9cadbe8ce53c/aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761.json) · 结论：diagnosis, recommendation:1
  卡片版本：`aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761`
- [case-7b71b27d8bbbbbd73267](../../../store/cases/case-7b71b27d8bbbbbd73267/eae79498ed3c968868f59d3c0d5142443209228899494c6d32604f7e84767fc3.json) · 结论：diagnosis, recommendation:5
  卡片版本：`eae79498ed3c968868f59d3c0d5142443209228899494c6d32604f7e84767fc3`
