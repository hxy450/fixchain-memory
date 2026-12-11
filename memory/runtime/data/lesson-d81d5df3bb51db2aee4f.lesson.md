# 拍照回调把原生字节交给后台或后处理替换位图时，先复制再释放并交接成品

ID：`lesson-d81d5df3bb51db2aee4f` · 版本：1

[本主题](index.md)

## 何时使用

源从 Image 复制 JPEG 再 close，或 postProcess 返回的 Bitmap 继续用于编码和缩略图，目标先 release Photo 再把 component.byteBuffer 入队，或缩略图仍读原图且调用方和处理方重复 release。

## 适用情境

用于 PhotoOutput.photoAvailable／Image 组件缓冲的后台交付，以及 PixelMap 的输入、后处理成品和独立缩略图拥有期。

## 例外与边界

- 目标只消费独立 PhotoAsset 时走实际资产接口的拥有期。已拥有独立拷贝，或所有读取都在被借用图仍有效的同步范围内时沿该合同。
- 后处理声明仅借用输入或返回同一实例时，按实际归属释放各独立对象。共享消费者还持有对象时由拥有方在最后消费完成后释放。

## 原因

借来的缓冲随原生对象拥有期使用，队列要独立拥有字节。后处理可能替换当前位图，继续读旧对象会用错缩略图或访问已释放资源，重复释放也丢失有效所有者。

## 做法

1. 按回调类型确定持有者。API 11 起 photoAvailable 交 camera.Photo，用 `photo.main.getComponent(image.ComponentType.JPEG)` 取得 JPEG 组件后，先把 component.byteBuffer.slice(0) 的独立副本交给异步队列，再在 Photo 持有方的 finally 释放。无消费者或取组件失败也由持有方回收。
2. 明确 PixelMap 后处理的转移契约。处理消费且释放被替换输入时，把处理返回值写回当前位图，所有编码和缩略图使用该成品，最后等待完整消费再由持有方 release 一次。未消费输入且返回新对象的流程为两个对象分别安排释放，保留同一实例与异常分支的所有权。
3. 调用方已把所有权交给保存函数时删掉再次 release。缩略图若要脱离保存拥有期，先产生独立对象再发布，API 18 起可用 cloneSync。

## 可选检查

- 模拟后台晚于 Photo 释放才消费，检查副本字节。对后处理返回原图和新图、编码失败及发布独立缩略图，核缩略图来源和每个对象只释放一次。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-b49b06a3f59e5828d836](../../../store/cases/case-b49b06a3f59e5828d836/b0c21a9a161e7ed16138409305b66db0fde6ae1b4f424aef58675d54daf54e71.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`b0c21a9a161e7ed16138409305b66db0fde6ae1b4f424aef58675d54daf54e71`
