# 隐藏 Web 生成 PDF：HTML 写进沙箱文件用 file:// 作 src 加载，onPageEnd 对上该地址再 createPdf，主框架失败立即报错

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 源码 android-36.1（android.webkit.WebView）；平台资源、依赖库不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 WebView.loadDataWithBaseURL(baseUrl, data, mimeType, encoding, historyUrl)：baseUrl 为 null 时页面基址取 'about:blank'，historyUrl 为 null 时历史条目也取 'about:blank'；mimeType 为 null 时按 'text/html'；baseUrl 不是 data 协议时 data 按普通字符串装入，不要求 URL 编码或 base64，其中的 %xx 也不解码；baseUrl 是 data 协议时等同 loadData，historyUrl 被忽略，内容必须 URL 编码或 base64；只有 baseUrl 的协议不是 http、https、ftp、ftps、about、javascript 时，内容才能经 file 协议访问本地文件（baseUrl 为 null 即按 about:blank，也不能）；baseUrl 不是有效的 http、https 地址时，页面的 window.origin 为 'null'
- 〔原因〕隐藏的 ArkWeb Web 组件 src 为 'about:blank'、fileAccess(false) 时，在 onControllerAttached 里调用 loadData(HTML 字符串, 'text/html', 'UTF-8', https 占位地址)，再加传 historyUrl，或改在 about:blank 的 onPageEnd 之后调用，设备上 ArkWeb 日志都只有 about:blank 的导航：目标文档没有加载，onPageEnd 收不到目标文档地址，等这个地址才调用的 createPdf 不会执行，系统保存选择器先建好的文件留成 0 字节
- 〔原因 / 做法第 1、2 步〕隐藏 Web 的 src 为应用沙箱 cacheDir 下 HTML 文件的 file:// 地址、开 fileAccess(true)，同时设 blockNetwork(true)、onLoadIntercept 只对这个地址返回 false 时，设备上这份文档能加载，onPageEnd 收到的 url 与这个 file:// 地址逐字相等；在这次 onPageEnd 里调用 createPdf，得到非空的 PDF 数据，写入选择器所建文件后系统查看器能打开
- 〔做法第 1 步〕Web 组件的 WebOptions.src 类型为 string | Resource：本地资源文件用 $rawfile 或 resource 协议；应用包外沙箱路径下的本地文件（支持 html、txt 类型）用 file:// 加沙箱路径，文档示例写作 'file://' + filesDir + '/index.html' 并对 Web 开 fileAccess(true)；src 不能通过 @State 等状态变量动态改地址，要换页面得调用 WebviewController.loadUrl() 重新加载
- 〔做法第 1 步〕WebAttribute.fileAccess(fileAccess: boolean)（API 8 起）控制 Web 能否访问应用文件系统：API 11 及以前没有显式调用时默认开启、传 undefined 或 null 为 true；API 12 起没有显式调用时默认不开启、传 undefined 或 null 为 false；$rawfile 引用的文件不受它限制，fileAccess 为 false 时只读资源目录 /data/storage/el1/bundle/entry/resources/resfile 下的文件仍可经 file 协议访问
- 〔做法第 1 步〕WebAttribute.blockNetwork(block: boolean)（API 9 起）：传 true 时 Web 不从网络加载资源，传 false 时允许；没有显式调用、或传 undefined、null 时允许从网络加载
- 〔做法第 1 步〕WebAttribute.onLoadIntercept(callback: Callback<OnLoadInterceptEvent, boolean>)（API 10 起）在页面导航前同步触发，包括 iframe 导航，回调返回前这次导航挂起；回调返回 true 取消这次导航，返回 false、undefined 或 null 允许；event.data 是 WebResourceRequest，可取 getRequestUrl()、isMainFrame()；回调里不能直接调用 loadUrl()、refresh()、setCustomUserAgent() 等会发起新导航的接口，要等回调返回、用 setTimeout 等异步方式调用；这个回调拿不到完整的请求头
- 〔做法第 1 步〕Context.cacheDir（string，API 9 起）是应用沙箱里的缓存目录：从 ApplicationContext 取到的是应用级的 <路径前缀>/<加密等级>/base/cache，从 UIAbilityContext、AbilityStageContext、ExtensionContext 取到的是 Module 级的 <路径前缀>/<加密等级>/base/haps/<module-name>/cache；应用级路径下的文件随应用卸载删除，Module 级路径下的文件随所属 HAP/HSP 卸载删除
- 〔做法第 2 步〕WebAttribute.onPageEnd(callback: Callback<OnPageEndEvent>)（API 8 起）在网页加载完成时触发，只在主 frame 触发，iframe、frameset 的内容加载完成不触发；主 frame 每次导航都触发一次（加载完成前的自动重定向也各触发），片段跳转（#id）不触发；OnPageEndEvent 只有 url: string 一个字段
- 〔做法第 2 步〕WebAttribute.onErrorReceive(callback: Callback<OnErrorReceiveEvent>)（API 8 起）在网页加载遇到错误时触发，主资源和子资源出错都会回调，无网络时也会触发；OnErrorReceiveEvent 有 request: WebResourceRequest 和 error: WebResourceError 两个字段，event.request.isMainFrame() 为 true 表示是主 frame 的请求，event.error.getErrorCode()、getErrorInfo() 取错误码和说明；文档建议这个回调里只做简单逻辑
- 〔做法第 2 步〕WebviewController.createPdf（从 '@kit.ArkWeb' 导入 webview，API 14 起）把当前网页渲染成 PDF，有两种写法：createPdf(configuration: webview.PdfConfiguration, callback: AsyncCallback<webview.PdfData>): void 和 createPdf(configuration: webview.PdfConfiguration): Promise<webview.PdfData>；控制器没有关联 Web 组件时抛 17100001，参数不合法抛 401；声明注释写 Promise 版在生成失败或没有返回值时返回空值；PdfData.pdfArrayBuffer() 返回 Uint8Array；PdfConfiguration 的 width、height、marginTop、marginBottom、marginLeft、marginRight 必填、单位英寸（像素 = 96 × 英寸，A4 推荐 8.27 × 11.69），宽高小于 0 按 0、边距不在 [0, 页面宽或高的一半) 内按 0；scale 可选、取值 [0.0, 2.0]、默认 1.0；shouldPrintBackground 可选、默认 false（不打印背景色）
- 〔做法第 3 步〕WebviewController.loadData(data: string, mimeType: string, encoding: string, baseUrl?: string, historyUrl?: string)（API 9 起）：控制器没有关联 Web 组件时抛 17100001；baseUrl、historyUrl 传 undefined 或 null 抛 401；baseUrl 取 http、https 或 data 协议的 URL，由 Web 赋给 window.origin，文档写加载大量 HTML 时要把 baseUrl 设为 'data'；historyUrl 在 baseUrl 为空时无效；baseUrl 与 historyUrl 都为空时，encoding 不是 base64 的 data 按 ASCII 加 %xx 编码解读，data 必须 base64 编码或把其中的 # 编成 %23，否则 # 之后被当成片段标识符；加载本地图片时 baseUrl 和 historyUrl 不能同时为空（文档示例给其中一个传空格）；参数表把 encoding 写作 'base64' 或 'URL'，文档示例和声明注释示例传的是 'UTF-8'
- 〔做法第 3 步〕WebAttribute.onControllerAttached(callback: () => void)（API 10 起）在 WebviewController 成功绑定到 Web 组件时触发；在这个回调之前调用 Web 组件相关接口会抛 js-error；回调时网页还没加载，不能用 zoomIn、zoomOut 这类操作网页的接口，可以用 loadUrl、getWebId 这类与操作网页无关的接口
