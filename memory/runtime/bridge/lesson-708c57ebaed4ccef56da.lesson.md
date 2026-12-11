# 源复制图片以授权 URI 交给其他应用时，向剪贴板交可粘贴的图像数据

ID：`lesson-708c57ebaed4ccef56da` · 版本：1

[本主题](index.md)

## 何时使用

源 FileProvider 或内容提供器把图像放入剪贴板并供外部应用粘贴，目标只写 MIMETYPE_TEXT_URI 且 URI 指向本应用私有缓存。

## 适用情境

用于交付图片内容的复制动作。源请求复制网页地址或文本时使用相应文本 MIME。

## 例外与边界

- 已用接收端能读取且有效期符合源合同的受授权媒体 URI 时沿用。目标接收端只接受 URI 类型的情形需要配套授权。

## 原因

文本 URI 记录携带的是定位信息，目标应用无法访问无授权的私有路径，用户复制后无法取得图片。

## 做法

1. 在规格确认消费端要的是图像内容还是链接。图像内容且实际接收端支持 PixelMap 时，从下载完成的文件解码 PixelMap，用贴板图像类型交付。
2. API 9 起从 @kit.BasicServicesKit 使用 pasteboard.createData(pasteboard.MIMETYPE_PIXELMAP, pixelMap)，await pasteboard.getSystemPasteboard().setData(data)。源复制需可见反馈且目标交互未给提示时，成功后给本地化反馈，解码或写入失败走源失败出口。

## 可选检查

- 在约定的另一个接收应用粘贴，核取得图像而非沙箱 URI。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-149fd657e7134bf86261](../../../store/cases/case-149fd657e7134bf86261/76fbb9c3cf5c8c90f368c676283ddd9f80585443f0d66eee63ccee0b2aaaf3b2.json) · 结论：diagnosis, recommendation:4
  卡片版本：`76fbb9c3cf5c8c90f368c676283ddd9f80585443f0d66eee63ccee0b2aaaf3b2`
