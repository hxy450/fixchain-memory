# 源拍照旋转已经含传感器角时，把设备方向交给 CameraKit 计算照片旋转

ID：`lesson-1c72c5073cd25da2ae5a` · 版本：1

[本主题](index.md)

## 何时使用

源从 SENSOR_ORIENTATION、镜头朝向和设备方向算 JPEG_ORIENTATION，并在拍照前设置。目标按前后摄常量写传感器角，单拍或序列拍漏掉设置，或把这个合成角直接写进 PhotoCaptureSetting.rotation。

## 适用情境

用于 Stage 普通拍照和前后摄切换。源另有预览旋转时，使用预览输出自己的坐标和旋转接口。

## 例外与边界

- 已有等效设备角到照片设置及源回退时沿用。源执行位图 EXIF 像素旋转的后处理时继续按该图像规则处理。API 12 以下走当前 SDK 确认的等效能力，缺失时登记边界。

## 原因

设备方向、镜头安装角、预览显示方向与照片旋转各自有坐标定义。遗漏拍摄前的旋转或将合成角送入另一套相机补偿，照片可能侧转。

## 做法

1. 源在拍摄本体、单拍或序列入口计算方向时，把该步骤接到每次相应的实际拍照请求。API 12 起传感器安装角取所选 CameraDevice.cameraOrientation，前后摄分支读所选镜头，保留源未知方向和定向模式的各自处理。
2. API 12 起用当前 PhotoOutput.getPhotoRotation(deviceDegree) 计算 PhotoCaptureSetting.rotation，输入设备方向而非已合成出的照片角。设备方向有效且只保留了按标准 Camera2 算式合成的结果 j 时，在同一传感器角 s 与方向约定下，以前摄 s−j、后摄 j−s 对 360 取非负余数恢复设备度数。
3. 源允许使用当前系统取向时，API 23 起可省略 deviceDegree。源锁定取向、使用指定设备角或不同于系统默认时继续传该值。计算失败走适用的源失败或显式回退路径。
4. 源独立修正预览显示时，API 12 起在 commitConfig 成功后把有效显示旋转的度数交给 PreviewOutput.getPreviewRotation，再用 setPreviewRotation 设置预览，Surface 锁向与 XComponent 保持一致。窗口显示旋转变化时重放该设置。

## 可选检查

- 本次用前后摄分别在横竖向走单拍与序列拍，对照角度来源和可见方向。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-ef167da8e80990c31714](../../../store/cases/case-ef167da8e80990c31714/b0741045842d4ef96db79c2bd8c9a99425324ad7612422a92bb274517b7f68a8.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`b0741045842d4ef96db79c2bd8c9a99425324ad7612422a92bb274517b7f68a8`
