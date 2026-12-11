# 离屏 Web 将应用自产 HTML 导成 PDF 时，按本次文档地址确认加载并写出成品

ID：`lesson-ec79f9b48f311c9adc99` · 版本：1

[本主题](index.md)

## 何时使用

源用 WebView 装载内存 HTML、等 onPageFinished 后打印。目标把原始 HTML 送入 about:blank 的 loadData，靠假地址或 ID 子串认定加载完成，或保存选择器出现空 PDF。

## 适用情境

用于 Stage API 14 起，真实挂载的离屏 ArkUI Web 将应用生成且可离线装载的 HTML（包括内嵌图片）导成 PDF。

## 例外与边界

- 现有装载能在真实 Web 中交付同一目标文档、正确隔离任务并写出可打开的 PDF 时沿用。外部网页或必须访问远端资源的 HTML 使用已有的网络加载契约。低于 API 14 时由当前支持范围决定替代通道。

## 原因

控制器附着只表示有 Web 宿主。空白文档与目标 HTML 的加载信号彼此独立，选择器创建的文件只有在实际 PDF 字节写入后才是成品。

## 做法

1. 看到 about:blank 导航、靠虚拟 baseUrl 包含任务 ID 才出 PDF，或只模拟加载回调时，用本次文档唯一地址驱动真实挂载的 Web。先把自产 HTML 写成沙箱 cacheDir 下的唯一文件，以其完整 file:// 地址作为 Web src。
2. 对仅用内嵌资源的这类文件显式设置 fileAccess(true) 和 blockNetwork(true)。在 onLoadIntercept 比较 event.data.getRequestUrl()，仅允许本次文件地址的导航（false），其余导航取消（true）。需要本地相对资源时按实际资源打包或内嵌后再走该分支。
3. 在本次 Web 的 onPageEnd 收到完全相同的 URL 时只启动一次 PDF 生成。调用关联控制器的 createPdf(config)，使用 pdfArrayBuffer() 取得字节。onErrorReceive 仅将本次任务的主框架加载错误送到失败出口，另用超时结束没有收到终态的任务。
4. 确认有 PDF 字节并完整写入获授权目标后才报告导出成功。文件关闭和临时 HTML 删除放在各自拥有者的清理路径，成功、失败和超时都能收尾。

## 可选检查

- 验证本次导出拿到本次文件地址、PDF 文件非空且有 %PDF- 文件头，并能在系统查看器看到预期正文。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-4f0fec60fb2b28a1aa85](../../../store/cases/case-4f0fec60fb2b28a1aa85/4530b7123ea59c380e10a7653289b1d31a9575d0cded6789f44428ad76702595.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4530b7123ea59c380e10a7653289b1d31a9575d0cded6789f44428ad76702595`
