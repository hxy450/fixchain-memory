# 源 WebView 拦截用户链接或交系统处理时，按来源分流并保留失败加载

ID：`lesson-9acc9678bcbc6277c07a` · 版本：2

[本主题](index.md)

## 何时使用

源 WebViewClient.shouldOverrideUrlLoading 处理用户链接，正文由 loadDataWithBaseURL 注入。目标 onLoadIntercept 只按主框架或猜测的 about:blank/baseUrl 拦截，或异步查询一返回就 loadData。源仅 loadUrl 本地 HTML、未设 WebViewClient，而目标用 Web 默认站内加载，或隐式 Want 缺 browsable 实体、打开失败后丢掉原导航时也适用。

## 适用情境

用于 ArkWeb 加载应用生成正文、相对链接及历史记录。包括直接显示的详情和初始隐藏、由标签首次显示的正文。

## 例外与边界

- 源还接管重定向、程序导航或子框架时，按对应分支保留其实际契约。手势主框架守卫用于只接管用户点击的入口。首帧已有正文且挂接后加载稳定时沿用初始入口。

## 原因

ArkWeb 的拦截会覆盖应用自己的正文导航，猜 URL 会误拦。控制器与 Web 各自创建、装载到达的顺序也不是由异步请求时长保证。

## 做法

1. 先区分源自定义 WebViewClient 与系统缺省。源只接管用户链接时，API 10 起用 onLoadIntercept 检查 event.data.isMainFrame() 和 isRequestGesture()，再按源规则识别时码和外链。由宿主消费的导航返回 true，其余返回 false，新导航放在回调返回之后。源未设客户端的本地正文按第 2 步处理。
2. 源无 WebViewClient 的受控本地正文，API 12 起在 onOverrideUrlLoading 识别外部主框架 HTTP(S) 导航。用带原 URI、ohos.want.action.viewData、entity.system.browsable 的 Want 请求系统处理，已接管返回 true。启动失败且仍是本次导航时，在拦截回调返回后用 WebviewController.loadUrl 继续原地址，到网页内可加载的路径为止。普通原生按钮只按其 ACTION_VIEW 失败合同处理。
3. 控制器来自 @kit.ArkWeb 的 webview.WebviewController。数据和 onControllerAttached 都就绪时调用 loadData(data, mimeType, encoding, baseUrl, historyUrl)，保留源实际媒体类型、编码、相对地址基准与历史值。按组件挂接和正文版本记录成功，先到的数据缓存，挂接后补发一次，异常允许重试。
4. 初始在隐藏的页内层且已遇到首开空白时，在真正首次选中才建 Web。需要可靠首帧时直接给 src 可呈现的正文 data URL，保留相对地址的 HTML base，并等当前初始页面 onPageEnd 后处理后续 loadData。首帧失败按实际错误处理。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-60d268b503cb75aa01a2](../../../store/cases/case-60d268b503cb75aa01a2/4c9e9c004967e82833493fa2cf9fa6df0cf9cf14bf3fab9df3ada7255951c08c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4c9e9c004967e82833493fa2cf9fa6df0cf9cf14bf3fab9df3ada7255951c08c`
- [case-68e0a1ed3d4f2117efdb](../../../store/cases/case-68e0a1ed3d4f2117efdb/aaeef50585350b84b245d01b7fa8c65456ad2bf20bc44821d926afd957f81720.json) · 结论：diagnosis, recommendation:4, recommendation:5
  卡片版本：`aaeef50585350b84b245d01b7fa8c65456ad2bf20bc44821d926afd957f81720`
