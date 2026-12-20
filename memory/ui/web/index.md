# ui/web

Web 组件承载 H5：加载错误回调的范围与整页失败态，宿主原生标题栏与 H5 自带导航栏按页面状态的显隐，整页滚动中 wrap_content WebView 的测高与锁定自身滚动，导航拦截区分用户导航与程序装载、loadData 的挂接时机，WebSettings 排版（viewport）的显式落实，未设 WebViewClient 时链接的默认外部打开，未做设置的 WebView 按 Android 默认值对齐；WebViewClient 拦截供给的私有目录媒体与依赖包网页的来源映射（onInterceptRequest 与虚拟源 baseUrl）；规格把源端 assets 网页映射到 rawfile 时以源 HTML 为底稿移植

[上一级](../index.md)

## 本级经验

- [ArkWeb 导航拦截按请求属性区分用户导航，loadData 在控制器挂接后调用](lesson-f095b7b87fbc8d8ed03d.lesson.md)
  - 时机：实现阶段，把 WebView.shouldOverrideUrlLoading 与 loadDataWithBaseURL 迁移为 Web 组件、onLoadIntercept 与 controller.loadData 时
  - 情境：源 shouldOverrideUrlLoading 只处理用户点开的链接，不为程序装载回调；目标 onLoadIntercept 对初始装载同样回调。
  - 例外：先判 isRequestGesture() 的前提是源端拦截只针对用户点开的链接。安卓 shouldOverrideUrlLoading 除用户点击外，也为网页脚本发起的导航和 HTTP 重定向回调（只是不为应用自己 loadUrl 的装载回调）；源端靠它把这类非点击导航也分发出去时，不能只处理手势请求，其余主框架导航按源端的 URL 规则判断，规则对照打印出的真实 getRequestUrl() 来写。
- [Web 的首次 loadData 放在 onPageEnd 里发起时，用每个节点一次性的标志判定，不按 url 是否为 about:blank 识别初始文档](lesson-4676443eb4d6e93f97e6.lesson.md)
  - 时机：界面实现或真机调试阶段，为 ArkWeb Web 组件安排正文 loadData、loadUrl 的首次装载时机，并决定 onPageEnd 等页面回调里做什么时
  - 情境：源端在 WebView 创建或 AndroidView 的 update 中调用一次 loadDataWithBaseURL，onPageFinished 只注入脚本；目标 Web 以 src 'about:blank' 或空串创建，准备在 onPageEnd 里按 getUrl() 或 event.url 是否为 about:blank、是否为空来决定要不要装载正文。
  - 例外：首次装载在 onControllerAttached 里或之后由状态变化显式发起（见 lesson-f095b7b87fbc8d8ed03d 做法第 2 步），onPageEnd 只做脚本注入等后续处理时，不涉及本条的判定；本条只管从页面回调里发起装载的写法
- [Web 组件的 onErrorReceive 也报告子资源错误：只在主框架出错时切换整页失败态](lesson-051f8984f21058916bd9.lesson.md)
  - 时机：WebView 页面实现阶段，为 Web 组件的加载错误回调决定是否切换整页失败/重试状态时
  - 情境：目标页用 Web 组件加载线上第三方 H5，自带加载进度与覆盖 Web 区域的失败重试卡片，在 onErrorReceive 中处理加载错误；参考模板可能把该回调写成无参形式。
  - 例外：主文档返回 HTTP 4xx、5xx 不走 onErrorReceive，而由 onHttpErrorReceive 回调；源端对主页面的 HTTP 错误也显示失败态时，在 onHttpErrorReceive 里同样先判 event.request.isMainFrame() 再切换，不要因为只改了 onErrorReceive 就丢掉这一路。；源端错误处理可见时以源端为准：安卓旧版 onReceivedError(view, errorCode, description, failingUrl) 本来只报告主页面错误，对应目标加 isMainFrame() 判断；新版 onReceivedError(view, request, error) 对任何资源都回调，源端在里面按 request.isForMainFrame() 区分的，照搬同样的区分。
- [Web 设 layoutMode(FIT_CONTENT) 且正文可能超过 7680px 时，创建时指定 RenderMode.SYNC_RENDER](lesson-89c736125adbf0957c62.lesson.md)
  - 时机：界面实现或真机修复阶段，为承载整篇文章、详情正文的 ArkWeb Web 选择高度自适应方式（layoutMode FIT_CONTENT）与渲染模式时
  - 情境：源端在整页滚动容器（ScrollView、Compose verticalScroll 列）里用 WebView 承载整篇正文，高度随内容展开、与标题一起滚动；目标准备给 Web 设 layoutMode(WebLayoutMode.FIT_CONTENT) 放进外层 Scroll，构造参数没写 renderMode（默认 RenderMode.ASYNC_RENDER），长正文的高度可能远超 web.d.ts 中 layoutMode 说明给出的 7680px 上限。
- [WebView 排版与缩放按源端 WebSettings（未做设置时取 Android WebView 默认值）在 ArkWeb 中显式落实：HTML 声明 viewport，缩放与 JS 逐项对齐](lesson-65ebab594a9dabe77ac2.lesson.md)
  - 时机：规格映射、页面实现与 HTML 产出阶段，把 WebView（含未调用任何 WebSettings 的 WebView）迁移到 ArkWeb、确定 Web 属性时
  - 情境：源 WebView 通过设置按设备宽排版；目标 HTML 由独立服务产出，可能没有 viewport 声明。也包括源 Activity 只 loadUrl 本地 asset HTML、未修改任何 WebSettings，本地 HTML 没有 viewport meta；写者提出“对齐 Android 默认值”，只落实了 JS 一项。
  - 例外：HTML 已有 viewport meta 的保留原样（包括其中的 width、initial-scale、user-scalable 等），只给没有声明的输出路径补，不要统一覆盖成 width=device-width, initial-scale=1。；补的 viewport meta 只在 Web 解析它时起作用：在 2in1 上不管怎么设都不解析；工程改过 User-Agent、其中没有 Mobile 字段时默认也不解析，这时要显式写 metaViewport(true)，“保持默认解析”不够。
- [loadDataWithBaseURL 迁 ArkWeb：本地 HTML 先编码再注入，不带 baseUrl 的 loadData 在 # 处截断](lesson-ae01da44bd61842f0e9b.lesson.md)
  - 时机：界面实现阶段，把源端 WebView 加载本地 HTML 字符串迁到 ArkWeb Web 组件、决定内容注入方式与时机时；规格提取阶段写这类映射时
  - 情境：源端用 WebView.loadDataWithBaseURL（带 baseUrl）渲染格式化后的 HTML，内联 CSS 颜色或锚点链接含 #；目标 Web 在异步取到 HTML 后才条件创建。
- [宿主原生标题栏与 H5 自带导航栏按 H5 当前状态双向决定显隐；单页 H5 的状态从页面内容判断](lesson-1a5fbc237ad071a62aaa.lesson.md)
  - 时机：WebView 页面实现与修复阶段，加载的第三方 H5 有的状态自带导航栏、有的没有，决定宿主原生返回/标题栏在 H5 各页面状态下是否显示时
  - 情境：目标页用 Web 加载第三方单页 H5，宿主自带返回与标题栏；H5 首页没有自己的导航栏，而结果、查单、选择城市等子状态自带返回栏，状态切换时 URL 可能不变。
  - 例外：runJavaScript 执行失败时结果是 null：探测拿不到结果时沿用上一次的显隐，不把 null 当成首页态或子状态去切换；“每次判定都给出显示或隐藏”只针对拿到了页面特征的那次判定。
- [整页 ScrollView 内的 wrap_content WebView 转 ArkWeb：分别实现“高度跟随文档”和“Web 自身不滚”，锁 H5 滚动并对后加载内容复测](lesson-fd2dd522fdb03b3e5385.lesson.md)
  - 时机：界面实现或对齐修复阶段，把整页滚动容器内的 wrap_content WebView 转换为 ArkWeb，确定 Web 高度与滚动归属时
  - 情境：安卓 WebView layout_height=wrap_content，位于整页 ScrollView 内，加载含图片等后续资源的远程 H5；目标用 Scroll 包裹 Web，要求滚动全部交给外层页面。
  - 例外：Web 已设 layoutMode(WebLayoutMode.FIT_CONTENT)（API 11 起，Web 高度按前端页面高度自适应）时，“高度跟随文档”这一半由平台完成，不要再叠加 onPageEnd 测高或改回手动设高（这种模式下改高度属性也不起作用）；“Web 自身不滚”仍按做法第 1 步确认。用这种模式时注意它的限制：创建后不能切换模式，宽或高超过 7680px 要在创建时指定 RenderMode.SYNC_RENDER，否则白屏；不支持下拉到底部加载更多的网页。
- [源 WebView 未设 WebViewClient 时链接按 Android 默认交给外部浏览器：拦截非本地 URL，用 viewData + entity.system.browsable 拉起，失败再由 Web 自行加载；页内锚点与本地资源放行](lesson-42cf412cacabb3c8c281.lesson.md)
  - 时机：界面实现阶段，把未设置 WebViewClient 的 Android WebView 迁移为 ArkWeb、确定链接点击的导航处理与外链打开写法时；复用其他页面已有的外链打开函数时
  - 情境：源 Activity 只 findViewById 后 loadUrl 本地 asset HTML，没有 setWebViewClient；HTML 含页内锚点与外部 http(s) 链接；目标拦截外链后用 startAbility 打开，工程其他页面可能照抄同一个外链函数。
  - 例外：源端设置了 WebViewClient 并覆写 shouldOverrideUrlLoading：按其逻辑实现；源端设置了 WebViewClient 但没有覆写 shouldOverrideUrlLoading：默认实现返回 false，链接照常在 WebView 内打开，不按本条把外链交给浏览器；应用自己用 loadUrl 发起的加载（含远程 http(s) 首页）在源端不经这一判定、照常在 WebView 里打开；本条只管页面内点击、脚本和重定向发起的导航，拦截时放行应用自己发起的加载
- [源端 WebView 内容由 WebViewClient 拦截供给时按来源映射：私有目录文件经 onInterceptRequest 返回，拿不到的网页改原生实现](lesson-e8a7ef1b6303da2cfaf4.lesson.md)
  - 时机：规格提取与 Web 页面实现阶段，决定 ArkWeb 卡面或页面里的 HTML、图片、音频从哪里加载时
  - 情境：源端以 loadDataWithBaseURL 或本地服务地址加载 HTML，WebViewClient.shouldInterceptRequest 按请求路径从应用私有目录读文件，或把页面请求转到依赖包内的网页资源（如后端包 assets 下的页面，不在源码树里）；目标用 ArkWeb Web 的 loadData 或 src 渲染，文件在沙箱 filesDir 下。
- [规格把源端 assets 网页映射到 rawfile 时以源 HTML 为底稿移植，只改路由与接口绑定：不按契约字段手写新页面](lesson-3475e8de799bede4e6c4.lesson.md)
  - 时机：数据层或资源实现阶段，为应用内置 HTTP 服务、WebView 或本地页面产出 rawfile 下的 HTML/JS/CSS 时；规格提取阶段列这类资产的源码锚点时
  - 情境：源工程把浏览器观看页、帮助页等完整 HTML 放在 assets 下，由内置服务原样返回或由 WebView 加载；规格把它映射到 resources/rawfile 并要求字节原样，但 android_source_anchors 只列 Kotlin/Java 文件，页面含 viewport meta、密码输入等浏览器端属性。
- [隐藏 Web 生成 PDF：HTML 写进沙箱文件用 file:// 作 src 加载，onPageEnd 对上该地址再 createPdf，主框架失败立即报错](lesson-a5a33a314f674390bdaa.lesson.md)
  - 时机：服务实现阶段，为 HTML→PDF 导出选择隐藏 ArkWeb Web 组件装载应用内生成 HTML 的方式，并确定 createPdf 的触发与失败判定时
  - 情境：源端用 WebView.loadDataWithBaseURL 加载内存中的 HTML 字符串，在 onPageFinished 后打印；目标用不可见的 Web 组件加 WebviewController.createPdf，HTML 由应用生成（可能内嵌 base64 图片），结果写入经系统保存选择器新建的文件。
