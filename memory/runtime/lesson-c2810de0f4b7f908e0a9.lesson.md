# 源通知 Builder 有默认小图标和大图标时，在发布请求保留各自的资源选择

ID：`lesson-c2810de0f4b7f908e0a9` · 版本：1

[本主题](index.md)

## 何时使用

源 Notification.Builder 或兼容封装每次 setSmallIcon，并给 setLargeIcon 默认值、允许附件缩略图覆盖。目标 NotificationRequest 漏 smallIcon，只有调用者显式供图才填 largeIcon。

## 适用情境

用于 notificationManager 发布、更新或回退到本地通知时写图标字段，按通知内容类型及设备显示条件验收。

## 例外与边界

- 源该槽没有自定义图标时保留平台默认。NotificationPictureContent 下 largeIcon 不生效，图片按其内容槽呈现，设备布局差异以同机实际显示为准。

## 原因

通知的小标识和右侧图片是独立的显示槽。漏填时平台可用默认小图标，但自定义小标识和默认大图常随之丢失。

## 做法

1. 源 Builder 有固定小图与大图覆盖条件时，按实际通知分支写出两个资源来源。目标有显式大图才填字段时，把源默认大图接进同一发布封装。
2. 本地通知的 NotificationRequest.smallIcon 填源适配的小图 PixelMap，largeIcon 填指定缩略图或源默认大图 PixelMap。用户触发的更新沿相同选择规则。当用 NotificationPictureContent 时按图片内容承载，大小像素缓冲各不超过 192 KB。

## 可选检查

- 实际发布一条无附件和一条有缩略图的普通通知，核小图、默认大图、覆盖和图片内容类型。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-97530cfa88ec30cb186c](../../store/cases/case-97530cfa88ec30cb186c/e9a66b9b0d513325b2858b3d811641c06df59f79e8673e56184c2c01be9d3376.json) · 结论：diagnosis, recommendation:3
  卡片版本：`e9a66b9b0d513325b2858b3d811641c06df59f79e8673e56184c2c01be9d3376`
