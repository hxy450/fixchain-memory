# loadDataWithBaseURL 迁 ArkWeb：本地 HTML 先编码再注入，不带 baseUrl 的 loadData 在 # 处截断

ID：`lesson-ae01da44bd61842f0e9b` · 版本：4

[本主题](index.md)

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

## 来源（按需复核）

- [case-52eeaf34db06cf768e53](../../../store/cases/case-52eeaf34db06cf768e53/90f73a54eaf74849a38b6de8cb51e63b11f662082641d6c04e120318b94edde6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`90f73a54eaf74849a38b6de8cb51e63b11f662082641d6c04e120318b94edde6`
