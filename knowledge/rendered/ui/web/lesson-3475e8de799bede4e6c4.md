# 规格把源端 assets 网页映射到 rawfile 时以源 HTML 为底稿移植，只改路由与接口绑定：不按契约字段手写新页面

## 何时使用

数据层或资源实现阶段，为应用内置 HTTP 服务、WebView 或本地页面产出 rawfile 下的 HTML/JS/CSS 时；规格提取阶段列这类资产的源码锚点时

## 适用情境

源工程把浏览器观看页、帮助页等完整 HTML 放在 assets 下，由内置服务原样返回或由 WebView 加载；规格把它映射到 resources/rawfile 并要求字节原样，但 android_source_anchors 只列 Kotlin/Java 文件，页面含 viewport meta、密码输入等浏览器端属性。

## 原因

实现者只读锚点里的代码文件，就会按规格的网页契约字段自拟页面；head 里的 viewport（viewport-fit、是否禁止缩放）和表单控件属性（type=password）不在任何契约字段里，手写页会静默丢掉它们，带来密码明文回显、页面不能缩放或安全区外露出浏览器底色。

## 做法

1. 资产映射到 rawfile 时先打开源端该文件，以它为底稿复制，只改目标确需不同的路由路径或接口绑定，并在报告里逐项列出改动；规格要求字节原样时直接复制原文件。
2. 交付前把移植页与源页逐项比对 head 的 viewport meta 与表单控件属性（input 的 type、inputmode、autocomplete），每处差异都要有规格依据。
3. 规格提取时把应用对外提供或加载的网页资产文件列进源码锚点，与服务端代码一并交给实现者。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕鸿蒙 resources/rawfile 目录（可建多层子目录）里的文件直接打包进应用，不经过编译、不分配资源 ID，也不按设备状态匹配限定词目录；运行时用 resourceManager 的 getRawFileContentSync(path: string): Uint8Array（首段 @since 10）或 getRawFileContent(path: string): Promise<Uint8Array>（首段 @since 9）按相对 rawfile 的路径读出文件内容，路径无效时抛 9001005；resourceManager 从 '@kit.LocalizationKit' 导入，调用时取上下文的 resourceManager 对象
- 〔适用情境 / 做法第 1 步〕安卓 AssetManager.open(String fileName) 以 ACCESS_STREAMING 模式打开随应用打包、放在 assets 目录里的文件（文件名可以带子目录），返回读取其内容的 InputStream，文件不存在时抛 FileNotFoundException；AssetManager 按「随应用打包的原始文件、以简单字节流读取」提供这些文件
- 〔做法第 2 步〕页面由鸿蒙 Web 组件加载时：metaViewport(enabled: boolean)（API 12 起）没有显式调用时默认解析 meta 标签的 viewport 并按它布局，设 false 时不解析、按默认布局，传 null 或 undefined 按 true；默认开不开看 User-Agent 里有没有「Mobile」字段，不含时默认关闭、可显式设 true 打开；PC/2in1 设备上这个属性没有效果，Tablet 设备上不论设 true 还是 false 都解析 viewport-fit
- 〔原因 / 做法第 2 步〕页面由鸿蒙 Web 组件加载时：网页 meta viewport 写了 user-scalable=no 就不允许手势缩放；只有 Web 组件的 zoomAccess（没有显式调用时默认支持手势缩放，传 undefined 或 null 按 false）和 viewport 都允许缩放时才能手势缩放；viewport 的 minimum-scale、maximum-scale 另外限定缩放范围，两者相等时也不能缩放；PC/2in1 设备上 viewport 标签不生效，只能用 zoomAccess(false) 禁止；forceEnableZoom（API 21 起）设 true 时手势缩放不受 minimum-scale、maximum-scale 和 user-scalable=no 限制
- 〔原因 / 做法第 2 步〕页面由鸿蒙 Web 组件加载时：meta viewport 的 viewport-fit 默认 auto，与 contain 一样把网页内容放在安全区内；cover 让网页内容覆盖整个可视窗口、可能与非安全区（状态栏、挖孔区、导航栏）重叠，这时 ArkWeb 按 Web 组件与非安全区的重叠算出 env(safe-area-inset-top/right/bottom/left) 供网页避让，contain 时这些值为 0；Web 组件默认布局在安全区内，窗口经 setWindowLayoutFullScreen 设成全屏后才延伸到非安全区，此时 contain 的表现与 cover 相同（网页内容填满 Web 组件区域）
- 〔适用情境〕鸿蒙 Web 组件加载 rawfile 里的页面用 Web({ src: $rawfile('文件名.html'), controller }) 或 src、loadUrl 写 'resource://rawfile/<相对路径>'，页面里可以用 resource://rawfile/<相对路径> 引用 rawfile 里的 css 等文件；ArkWeb 禁止 file 协议和 resource 协议页面发起的跨域请求（文档示例是带 crossorigin 的 script），被拦时 DevTools 控制台报 CORS 错误；文档给出两种放行方式：一是换成自定义的 http 或 https 域名，在 onInterceptRequest 里返回本地资源；二是 WebviewController.setPathAllowingUniversalAccess(pathList: Array<string>): void（首段 @since 12）设路径列表后以 file 协议访问列表内的资源，列表里的路径只能是 Context.filesDir 的子目录、Context.resourceDir（resfile 安装后解压到的只读目录）及其子目录，文档另写 API 21 起加上 Context.cacheDir、Context.tempDir 及其子目录（路径不能含 cache/web；本机 SDK 声明注释只列前两类），任一路径不符合时抛 401、整个列表设置失败，rawfile 不在允许的目录之列，页面放在 rawfile 时走不了这一种；不论列表里放了哪些路径，只要设了非空列表，file 协议就只能访问列表内的资源，fileAccess 的行为被它覆盖，列表为空时 file 协议的可访问范围按 fileAccess；控制器还没关联 Web 组件时调用抛 17100001
