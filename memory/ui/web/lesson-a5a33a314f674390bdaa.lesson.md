# 隐藏 Web 生成 PDF：HTML 写进沙箱文件用 file:// 作 src 加载，onPageEnd 对上该地址再 createPdf，主框架失败立即报错

ID：`lesson-a5a33a314f674390bdaa` · 版本：2

[本主题](index.md)

## 何时使用

服务实现阶段，为 HTML→PDF 导出选择隐藏 ArkWeb Web 组件装载应用内生成 HTML 的方式，并确定 createPdf 的触发与失败判定时

## 适用情境

源端用 WebView.loadDataWithBaseURL 加载内存中的 HTML 字符串，在 onPageFinished 后打印；目标用不可见的 Web 组件加 WebviewController.createPdf，HTML 由应用生成（可能内嵌 base64 图片），结果写入经系统保存选择器新建的文件。

## 原因

设备观察中，隐藏 Web 在 onControllerAttached 内调用 loadData，或在 about:blank 的 onPageEnd 之后再调用，日志都只有 about:blank 导航，目标文档始终没加载，createPdf 不被触发，选择器已建的文件留成 0 字节；loadData 在这里失效的原因（数据编码、占位 baseUrl、数据体量或时机）未查明。宿主 mock 直接调用加载完成回调的测试覆盖不到装载这一步。

## 做法

1. 每个任务把 HTML 写进应用沙箱的唯一文件（如 context.cacheDir 下），Web 的 src 用该文件的 file:// 地址并开 fileAccess(true)（src 不会随状态变量改地址而重新加载：同一个 Web 要换成下一个任务的文件时，按任务重建 Web 组件，或在控制器挂接后调用 loadUrl 加载新地址），用 blockNetwork(true) 与 onLoadIntercept 只放行这份文档；任务结束（成功、失败或取消）时删除文件。
2. createPdf 只在 onPageEnd 的 url 与目标文档地址完全相等时触发；接 onErrorReceive，主框架（event.request.isMainFrame()）加载失败立即 reject，同时保留超时；写出前校验结果以 %PDF- 开头。
3. 仍想用 loadData 时，按 lesson-f095b7b87fbc8d8ed03d 在控制器挂接后调用，并先在设备上确认 onPageEnd 收到的就是目标文档地址再采用。

## 可选检查

- 在设备上实际导出一次，确认文件字节数大于 0、文件头为 %PDF- 且系统查看器能打开

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-4f0fec60fb2b28a1aa85](../../../store/cases/case-4f0fec60fb2b28a1aa85/4530b7123ea59c380e10a7653289b1d31a9575d0cded6789f44428ad76702595.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4530b7123ea59c380e10a7653289b1d31a9575d0cded6789f44428ad76702595`
