# 相机照片或录像入图库且无受限写授权时，用拍摄输出交付的系统资产结算

ID：`lesson-7b664f9e00cc34d1cc25` · 版本：1

[本主题](index.md)

## 何时使用

源 MediaStore 插入相机照片或录制器写文件，目标默认把 JPEG 或 AVRecorder 接到 createAsset、createAssetRequest，而部署包无受限写权限的签名授权。

## 适用情境

用于决定相机产物入图库的通道，包含系统相机资产、调用方给的可写 URI 和应用生成的媒体。

## 例外与边界

- 已获受限签名与用户授权且路径等效时沿用。低于 API 12、设备缺相机资产通道时，选已有可写目标或显式的用户保存入口。
- 单资产管线只能承诺它能提交的格式与件数；底图、多输出或未验证的编码显示不可用。

## 原因

相机触发、写图库授权和公开资产是不同条件；直接创建被系统拒绝时快门可正常工作，图库却没有文件。

## 做法

1. 无受限签名的相机产物在 API 12 起走系统相机资产回调。应用生成图片走用户点击的 SaveButton 或已获准的确认入口，短时写入接口另需相应权限。
2. 在 commitConfig 前给实际 PhotoOutput 注册 photoAssetAvailable，单走资产交付。无需处理时在该资产调用 saveCameraPhoto 并 await applyChanges；需要处理且可读原字节时用 requestImageData 关联原资产，API 13 起在同一请求用 addResource(IMAGE_RESOURCE, data)、saveCameraPhoto(ImageFileType.JPEG)、applyChanges 提交所处理的 JPEG。API 12 的处理能力未验证时按已有等效通道或显式不可用处理。放弃的资产用 discardCameraPhoto 并提交。
3. 录像在 prepare 前订阅 AVRecorder.photoAssetAvailable，fileGenerationMode 用 AUTO_CREATE_CAMERA_SCENE。await stop 后等资产回调及 saveCameraPhoto 对应的 applyChanges 成功，才发布 URI 并释放；超时、取消和闲置资产走丢弃及释放。
4. 调用方给可写 URI 时用 APP_CREATE 打开并传 fd://。只对可读大小的实际 fd 轮询，续录另需下一可写目标。系统资产模式对文件大小限制和续录显示不可用。

## 可选检查

- 分别走无受限签名的照片、录像和调用方 fd，核真实 URI、失败时资产及可选格式和限额。

来源支持：3 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-58c3f872e3c907fb4b68](../../../store/cases/case-58c3f872e3c907fb4b68/8f81496786965152a90c44e6cfca277833ac24fc4296e7268a881109215d0a36.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5, recommendation:6
  卡片版本：`8f81496786965152a90c44e6cfca277833ac24fc4296e7268a881109215d0a36`
- [case-68b4a8d96f961e70b0c9](../../../store/cases/case-68b4a8d96f961e70b0c9/386ad956262b8b2f06c0b86906195cab8fc5c3e9421247edab32f5faea6bc8a2.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`386ad956262b8b2f06c0b86906195cab8fc5c3e9421247edab32f5faea6bc8a2`
- [case-be892688a05d8782271e](../../../store/cases/case-be892688a05d8782271e/0ae36d4e4a546c82b4b5f7f45cbb7e9843fceab665aabf81d810a3236c2985c6.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`0ae36d4e4a546c82b4b5f7f45cbb7e9843fceab665aabf81d810a3236c2985c6`
