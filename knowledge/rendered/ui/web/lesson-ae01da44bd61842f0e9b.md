# loadDataWithBaseURL 迁 ArkWeb：本地 HTML 先编码再注入，不带 baseUrl 的 loadData 在 # 处截断

## 何时使用

界面实现阶段，把源端 WebView 加载本地 HTML 字符串迁到 ArkWeb Web 组件、决定内容注入方式与时机时；规格提取阶段写这类映射时

## 适用情境

源端用 WebView.loadDataWithBaseURL（带 baseUrl）渲染格式化后的 HTML，内联 CSS 颜色或锚点链接含 #；目标 Web 在异步取到 HTML 后才条件创建。

## 原因

ArkWeb loadData 的 baseUrl 与 historyUrl 都为空时，data 要求 base64 或 URL 编码，原始 HTML 里的 # 被当作内容结尾，正文从第一个色值处被截断、说明区空白；用 about:blank 占位再定时调用 loadData，注入时机也不确定。

## 做法

1. HTML 在 Web 创建前已就绪时在创建时给内容：src 用 'data:text/html;charset=utf-8,' + encodeURIComponent(html)；需要创建后注入时，src 给空字符串，在 onControllerAttached 回调里或之后调用不带 baseUrl、historyUrl 的 loadData，data 传 encodeURIComponent 编码后的 HTML（encoding 填 'UTF-8'）或 base64 编码后的 HTML（encoding 填 'base64'），不用 about:blank 占位加 setTimeout；创建后 HTML 又变了，调用 loadData 或 loadUrl 重新加载，不改 src 绑定的状态变量。
2. 源端的延时属于 WebView 的创建时机（如给对话框让路），按创建时机迁移，不改成创建后等待再注入；规格写清源端带 baseUrl 以及 HTML 含 # 时的编码要求。

## 可选检查

- 对正文是否显示有疑问时，上机看控件树里 Web 不停在 about:blank、截图有正文。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（android.webkit.WebView）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕WebviewController.loadData(data: string, mimeType: string, encoding: string, baseUrl?: string, historyUrl?: string): void（import { webview } from '@kit.ArkWeb'；首段 @since 9；错误码 401 参数错误、17100001 控制器未关联 Web 组件，文档另列的 17100002 只适用于 API 9–10）。文档：baseUrl 与 historyUrl 同时为空时，encoding 不是 'base64'（包括空值）就假定 data 对安全 URL 字符范围内的八位字节用 ASCII、对范围外的用 %xx 十六进制编码；data 必须 base64 编码或把内容里的每个 # 编成 %23，否则 # 被当作内容结尾，其后的文本被当作文档片段标识符。
- 〔原因〕loadData 的 baseUrl 取 http、https 或 data 协议的 URL，由 Web 组件赋给 window.origin（文档写加载大量 html 时设为 "data"）；historyUrl 非空时历史记录按它管理，baseUrl 为空时 historyUrl 无效；两者传 undefined 或 null 都抛 401。文档的编码要求只写在两者同时为空这一支；带 baseUrl 的文档示例（baseUrl 给一个 https 地址、historyUrl 给 'about:blank'）直接传原文 HTML；文档没写传了 baseUrl 时编码后的 data 会不会被解码。同一节的「说明」另写：加载本地图片时 baseUrl 与 historyUrl 不能同时为空（可给任一个赋空格）；HTML 富文本带 # 等特殊字符时建议把两者都设为空格；加载文字时要主动设置 <meta name="viewport" content="width=device-width, initial-scale=1.0" charset="utf-8">，避免文本字体大小不一致。
- 〔原因 / 做法第 1 步〕卡里的工程以 HarmonyOS 6.1.0（API 23）为目标 SDK 和兼容 SDK 构建（设备的系统版本卡里没写），装机后：HTML 里有 #（CSS 色值）、Web 以 src 'about:blank' 创建时：定时调用不带 baseUrl、historyUrl 的 loadData 注入未编码的 HTML，控件树里 Web 节点只有 about:blank、正文区域空白；在 onControllerAttached 回调里调用 loadData（先不带、后带空格 baseUrl 与 historyUrl，data 是否编码卡里没写），装机后控件树仍是 about:blank、截图空白。Web 创建时 src 直接给 'data:text/html;charset=utf-8,' + encodeURIComponent(html)，控件树里 Web 为 data:text/html URL、正文可见。onControllerAttached 里那两版为何空白、是否与 src 'about:blank' 的加载先后有关，卡里没有核清。
- 〔做法第 1 步〕WebOptions.src: string | Resource（首段 @since 8）是网页资源地址，本地资源用 resource 协议或 $rawfile；src 不能通过状态变量（如 @State）动态更改地址，要换内容得调 WebviewController.loadUrl(url: string | Resource, headers?: Array<WebHeader>): void（首段 @since 9；错误码 401、17100001、17100002 URL 无效、17100003 资源路径或文件类型无效）重新加载。
- 〔做法第 1 步〕文档：Web 组件可以通过 data url 直接加载 HTML 字符串，示例为 Web({ src: 'data:text/html, <html>…</html>', controller })，在组件创建时加载；示例里的 data URL 没有编码、内容不含 #，文档没写 data URL 里的 # 和非 ASCII 字符要怎么处理。
- 〔做法第 1 步〕onControllerAttached(callback: () => void): WebAttribute（首段 @since 10）：Controller（必须是 WebviewController）成功绑定到 Web 组件时触发；在这个回调之前调用 Web 组件相关的接口会抛 js-error 异常；回调时网页还未加载，不能用 zoomIn、zoomOut 等操作网页的接口，可以用 loadUrl、getWebId 等与操作网页无关的接口；文档示例为 Web({ src: '', controller }) 并在这个回调里调 loadUrl($rawfile('index.html'))。
- 〔适用情境 / 做法第 2 步〕Android WebView.loadDataWithBaseURL(baseUrl, data, mimeType, encoding, historyUrl)：baseUrl 用 data 以外的协议时，data 作为普通字符串载入（不是 data URL 的一部分），其中 URL 编码的实体不解码，内容里的 # 不用编码；baseUrl 用 data 协议时等同于 loadData，historyUrl 被忽略，内容须 URL 编码或 base64；baseUrl、historyUrl 为 null 时都按 'about:blank'；只有 baseUrl 用 http、https、ftp、ftps、about、javascript 以外的协议时，内容才能经 file 协议 URL 访问本机文件；调用方给 mimeType 传 null 时按 text/html 处理。
- 〔适用情境 / 做法第 2 步〕Android WebView.loadData(data, mimeType, encoding)：encoding 为 'base64' 时 data 按 base64 解；为其他值（含 null）时假定安全 URL 字符用 ASCII、范围外的用 %xx 十六进制编码；javadoc 写 targetSdk 为 Android 10（API 29）或更高的应用必须用 base64 或把内容里的 # 编成 %23，否则 # 被当作内容结尾、其后的文本当作文档片段标识符（更低的 targetSdk 怎样处理 javadoc 没写）；它组成的 data URL 用 US-ASCII 字符集，要别的字符集得自己拼带 charset 参数的 data URL 再调 loadUrl，data URL 的 mediatype 里的 charset 总是覆盖 HTML 文档里声明的；这样载入的内容 window.origin 为 "null"。
