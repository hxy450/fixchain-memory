# 沙箱图片文件交给 Image 字符串 src 前用 fileUri.getUriFromPath 转成 file:// URI；文件读写与 fd 消费者用原路径

ID：`lesson-d0495954eccb70a8f5fb` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把图片服务下载或缓存到应用沙箱的文件交给 Image 组件显示时；编写图片服务交给界面的结果契约时

## 适用情境

图片由应用自己下载、缓存在 context.cacheDir 或 filesDir 下，服务结果携带原始文件系统路径（/data/storage/… 形式，如 localPath 字段）；界面以 Image(字符串) 渲染并在 onError 回退占位图；同一文件可能另有 fileIo.open 或文件描述符消费者（如服务卡片的 formImages）。

## 例外与边界

- src 已是 file:// URI、网络 URL、$r/$rawfile 资源或 PixelMap 时原样传入，不再转换

## 原因

Image 用字符串加载应用沙箱文件时要 file:// 形式的 URI；把原始路径直接交给它会加载失败、进入 onError，占位图让问题看起来像下载失败。契约只写“原始路径”而不写由谁转换时，复制已有组件的加载片段会把同一写法带到其他组件。

## 做法

1. 在交给 Image 的边界转换：加载成功时 src = fileUri.getUriFromPath(localPath)（@kit.CoreFileKit），失败时回到占位；fileIo.open、文件描述符、formImages 等文件消费者继续使用原路径。
2. 图片服务契约分开写“文件系统路径”与“可直接给 Image 的 URI”，并写明由哪一层转换；从已有组件复制图片源表达式时按同一规则核对。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-d2e77b61388b88aa387b](../../../store/cases/case-d2e77b61388b88aa387b/ba0e3442e4fee119ba59365f6090eb7c1b99cb4c468c66ab4b8354d74508907d.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`ba0e3442e4fee119ba59365f6090eb7c1b99cb4c468c66ab4b8354d74508907d`
