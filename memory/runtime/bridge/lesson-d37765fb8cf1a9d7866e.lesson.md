# 最新媒体查看或分享迁到出站 Want 时，传实际媒体类型与 URI 授权并保留回落

ID：`lesson-d37765fb8cf1a9d7866e` · 版本：1

[本主题](index.md)

## 何时使用

源 VIEW／REVIEW 查看最新 MediaStore 项，或 ACTION_SEND 交媒体 URI；源无项时仍打开图库。目标只传 URI、硬编码 image/*、丢视频或 RAW 标志，或缺授权和无项分支。

## 适用情境

用于应用主动拉起外部查看器或向接收方分享媒体。入口记录的 URI、媒体种类及 MIME 经过同一出站契约。

## 例外与边界

- 已验证能按该 URI 打开真实类型且已授读时沿用。没有可分享的媒体时走源分享的空分支；图库回落用于查看入口。

## 原因

源查看器可以按 URI 解析类型，Android 分享还可能自动附授权。目标从不同项固定同一类型或没有授权会选错查看器、打开失败或交出无法读取的 URI。

## 做法

1. 追完源委托链，写出有媒体、RAW、视频及无媒体的实际出站分支。调用方从同一媒体记录交 URI、种类及精确 MIME；有未经检查的 image/* 或只交 URI 的接口时把类型跟着记录接到网关。
2. 查看用 ohos.want.action.viewData，系统 Want 交本条媒体的精确 type，例如 JPEG 为 image/jpeg，MP4 为 video/mp4；缺现成 MIME 时按实际扩展名或 UTD 解析。有源 RAW 专用处理时保留其另支；无媒体或查看跳转失败时按实际图库入口回落，采用 PhotoViewPicker 的迁移按业务所需选取范围打开。
3. 发媒体 Want 给其他应用读取或分享时，把 FLAG_AUTH_READ_URI_PERMISSION 合并到 flags，分享沿 ohos.want.action.sendData 及约定的 URI 载荷。只传可以授权的媒体 URI，并在真实接收方验证可读。

## 可选检查

- 分别用最新 JPEG、视频、RAW（源支持时）、无项或失败走查看，再用另一接收方打开分享 URI。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-3d6568f13ae09eb5090d](../../../store/cases/case-3d6568f13ae09eb5090d/5b4001738169878d739ff6bd72c53837c9acf050eccc463cd5ec04292cc96963.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5b4001738169878d739ff6bd72c53837c9acf050eccc463cd5ec04292cc96963`
