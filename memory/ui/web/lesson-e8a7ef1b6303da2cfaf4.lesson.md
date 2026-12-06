# 源端 WebView 内容由 WebViewClient 拦截供给时按来源映射：私有目录文件经 onInterceptRequest 返回，拿不到的网页改原生实现

ID：`lesson-e8a7ef1b6303da2cfaf4` · 版本：3

[本主题](index.md)

## 何时使用

规格提取与 Web 页面实现阶段，决定 ArkWeb 卡面或页面里的 HTML、图片、音频从哪里加载时

## 适用情境

源端以 loadDataWithBaseURL 或本地服务地址加载 HTML，WebViewClient.shouldInterceptRequest 按请求路径从应用私有目录读文件，或把页面请求转到依赖包内的网页资源（如后端包 assets 下的页面，不在源码树里）；目标用 ArkWeb Web 的 loadData 或 src 渲染，文件在沙箱 filesDir 下。

## 原因

只映射加载入口、不映射拦截供给时，相对路径的媒体与页面请求没有读取机制：file:// 沙箱目录作 baseUrl、Web 又没开 fileAccess（API 12 起不显式设置时默认不开）时读不到媒体（文档示例里加载沙箱图片要另设 fileAccess(true)），指向 rawfile 的本地页面文件从未产出，主内容加载失败，却能编译、能加载 URL。

## 做法

1. 规格提取时打开 WebViewClient 与本地服务代码，逐类写出请求来源（私有目录文件、包内 assets、依赖包、网络）和读取方式，确认文件在源码树或可取的依赖里。
2. 私有目录文件：用 https 虚拟源作 loadData 的 baseUrl，在每个渲染该内容的 Web 上挂 onInterceptRequest，按路径从沙箱目录读文件，返回带 MIME 与数据的 WebResourceResponse（文件名防越界），其他源返回 null 放行；不用 file:// 沙箱目录作 baseUrl。
3. 页面来自依赖包或已放弃的后端、目标拿不到网页或给网页供数据的后端时，用已迁的数据层原生实现页面主操作（导入、统计显示），或作为阻断缺口交回；写 resource://rawfile 地址前确认文件已在 rawfile 或计划有产出步骤，不登记指向自己的待补资源去接一个必然加载失败的页面。

## 可选检查

- 卡面破图或只显示替代文字、而沙箱里能找到该文件时，按读取机制未接通处理；主页面加载报 ERR_FILE_NOT_FOUND 按功能缺失处理，不归为平台降级

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-2be195d7b219d388b8c7](../../../store/cases/case-2be195d7b219d388b8c7/d233653b1804b01126bf80632fe2081cafa12ab175fe93484a96ee42a71dc9cb.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d233653b1804b01126bf80632fe2081cafa12ab175fe93484a96ee42a71dc9cb`
- [case-e725697ce788205a3398](../../../store/cases/case-e725697ce788205a3398/44ffaeb66ae946adfb4e1d8a3d5e4bd2d1f7fdcc97f03e033d7990610f86e71f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`44ffaeb66ae946adfb4e1d8a3d5e4bd2d1f7fdcc97f03e033d7990610f86e71f`
