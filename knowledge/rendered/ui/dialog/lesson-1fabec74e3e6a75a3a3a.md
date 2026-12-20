# 源端许可页用 AboutLibraries（15.0.0 以前）的 LibrariesContainer 且未传条目点击时，有正文的条目点开对话框而非行内展开

## 何时使用

规格提取与页面实现阶段，迁移基于 AboutLibraries 的开源许可列表、确定条目点击行为和许可正文数据来源时

## 适用情境

源页面调用 AboutLibraries Compose 的 LibrariesContainer，用 produceLibraries() 读取打包时生成的库元数据，没有传自定义的条目点击处理；库条目以许可标识（SPDX 键）关联元数据顶层 licenses 表里的许可正文与 URL。

## 例外与边界

- 源端传了自定义的条目点击处理时，按它的实现迁移；源端 AboutLibraries 是 15.0.0 及以后时，LibrariesContainer 默认（detailMode 为 Inline）点条目是在该行下方展开、再点收起，默认样式下展开处是来源、网站、赞助、查看许可几个操作按钮，点查看许可时首个许可有 URL 就打开 URL、没有 URL 才打开许可正文对话框；这时按这套默认迁移，不套本条的对话框分流；源端显式传了 detailMode 的按它的取值迁移

## 原因

条目点击的分流写在库组件内部，只看调用点看不到：库（15.0.0 以前，已核 10.10.0–14.2.1）默认在条目首个许可的正文非空时打开独立的许可对话框，规格照调用点写成列表内折叠，就丢掉了正文；元数据里正文在 licenses 表的 content 字段，按别的属性名统计会误以为没有正文。

## 做法

1. 规格和实现按库的默认分流写（下面是 15.0.0 以前的默认，已核 10.10.0–14.2.1；15.0.0 起见例外与边界）：条目首个许可的正文非空时，点击打开居中、可滚动的许可正文对话框；正文为空时按所用库版本的默认处理（10.10.0–14.2.1：首个许可的 URL 不为空就交给系统按 URI 打开该 URL，URL 也为空时点击没有反应）；不用列表内的展开状态承载正文。
2. 许可正文随包提供：从元数据顶层 licenses 表的 content 取正文，按条目的许可标识关联到条目；目标列表数据要真的填上正文字段，否则对话框分支不可达。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 com.mikepenz:aboutlibraries-compose-m3-android 10.10.0、11.6.3、12.0.0、12.0.1、12.1.0、12.1.2、12.2.0、12.2.4、13.2.1、14.0.1、14.2.0、14.2.1、15.0.0、15.0.1、15.3.0，aboutlibraries-compose-core-android 12.0.0、12.2.4、13.2.1、14.0.1、14.2.0、14.2.1、15.0.0、15.0.1、15.0.2、15.0.3、15.0.4、15.1.0、15.1.1、15.2.0、15.3.0，aboutlibraries-core-android 10.10.0、11.6.3、12.2.4、13.2.1、14.0.1、14.2.0、14.2.1、15.0.0、15.3.0，aboutlibraries-compose-android 10.10.0、11.6.3（均为 Maven Central 源码包）；androidx.compose.ui:ui 1.0.0、ui-android 1.11.2、1.13.1（Google Maven 源码包）；源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕AboutLibraries 的 Material 3 LibrariesContainer 在 10.10.0–14.2.1（已核 10.10.0、11.6.3、12.0.0、12.1.2、12.2.4、13.2.1、14.0.1、14.2.0、14.2.1）没传 onLibraryClick 时，点条目取 library.licenses.firstOrNull()：这个许可的正文（licenseContent，换行换成 <br />）不为空白就打开许可对话框；正文为空白、许可 URL 不为空白时用 Compose 的 LocalUriHandler.openUri 打开该 URL；两样都为空时点击没有反应。传了 onLibraryClick 时只调它，不弹对话框、也不打开 URL。对话框只在 licenseDialogBody 不为 null 时显示：12.0.0 起调用方没传 licenseDialogBody 时用库自带的正文组件；10.10.0–11.6.3 里安卓那个按 Context 读数据的重载会自己传正文组件，直接传 Libs（10.10.0 为 StableLibs）的那个重载在调用方没传 licenseDialogBody 时为 null，这时正文非空的条目点了既不弹对话框、也不打开 URL。条目的 licenses 来自解析时建的 HashSet，有多个许可的条目「首个」按集合的迭代顺序取，不一定是元数据里列的第一个
- 〔原因 / 做法第 1 步〕AboutLibraries 15.0.0 起（已核 15.0.0、15.0.1、15.3.0；14.2.1 还没有）Material 3 的 LibrariesContainer 多了 detailMode 参数，源端没传 detailMode 时为 LibraryDetailMode.Inline：这时没传 onLibraryClick、或它返回 false，点条目在该行下方展开、再点收起，同一时间只展开一条，没传 variant 时（Traditional 样式）展开处是来源、网站、赞助、查看许可几个操作按钮（各自有链接或许可时才出现）；点查看许可时首个许可的 URL 不为空就打开 URL，为空才打开许可正文对话框。detailMode 传 Sheet 时点条目打开底部弹出的详情面板，传 None 时点条目只调 onLibraryClick；Dialog（点条目直接打开许可对话框）自 15.0.1 起才有（15.0.0 没有；已核 15.0.1、15.0.2、15.0.3、15.0.4、15.1.0、15.1.1、15.2.0、15.3.0 都有）
- 〔做法第 1 步〕AboutLibraries 的许可对话框 LicenseDialog（10.10.0–15.3.0）是 Compose 的 Dialog：内容是一块 MaterialTheme.shapes.medium 圆角的 Surface，正文区可竖向滚动，下方右端一个确认文字按钮（调用方没传 licenseDialogConfirmText 时文字为 "OK"），点它关闭。对话框里的正文：10.10.0、11.6.3 只显示首个许可的正文（安卓那个按 Context 读数据的重载按 HTML 渲染）；12.0.0 起显示这个条目全部许可的正文，多个许可之间隔几个空行——12.2.0 起调用方没传 licenseDialogBody 时安卓上用 AnnotatedString.fromHtml 渲染，12.0.0–12.1.2 只有安卓那个按 Context 读数据的重载按 HTML 渲染，直接传 Libs 的重载显示把 <br /> 换回换行、不按 HTML 渲染的纯文本。尺寸：12.1.2 及以前 Surface 没有外边距，正文区是 weight(1f)（fill 为 true，占满 Column 收到的最大高度），对话框按窗口给的最大高度撑高；12.2.0–15.0.0 按平台对话框宽度（usePlatformDefaultWidth 为 true）、Surface 外边距 8dp，正文区 weight(1f, fill = false)，高度随正文；15.0.1 起 usePlatformDefaultWidth = false，宽度先限在 560dp 以内再撑满，左右 16dp、上下 8dp 外边距
- 〔原因 / 做法第 1 步〕Compose 的 Dialog（androidx.compose.ui.window.Dialog）在屏幕中央显示：ui-android 1.13.1 把对话框窗口设为 Gravity.CENTER、内容在窗口内居中；ui 1.0.0 窗口按内容大小、没有另设 gravity，平台对 gravity 为 0 的窗口水平、竖直都居中放置。DialogProperties 的 dismissOnBackPress、dismissOnClickOutside、usePlatformDefaultWidth 默认都是 true：按返回键或点对话框外会关闭
- 〔适用情境 / 原因 / 做法第 2 步〕AboutLibraries 打包时生成的元数据 JSON（14.2.0 安卓上 produceLibraries() 不传参数时读名为 aboutlibraries 的 raw 资源，produceLibraries(resId) 读指定的 raw 资源）顶层有 libraries 数组和 licenses 对象：每个库的 licenses 是许可键的数组，顶层 licenses 以同一许可键为键，值里有 name、url、year、spdxId 和正文 content；解析器把 content 读进 License.licenseContent，按许可键挂到库上，元数据 JSON 里没有 licenseContent 这个字段名（10.10.0、14.2.0、15.3.0 相同）
- 〔做法第 1 步〕UIContext.getPromptAction() 得到的 PromptAction 上，openCustomDialog<T extends Object>(dialogContent: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void>（自 API 12，ComponentContent 从 @kit.ArkUI 导入）弹出 dialogContent 的内容，样式完全按内容里设的显示，相当于 CustomDialog 设 customStyle 为 true 的效果；关闭用 closeCustomDialog(dialogContent)；同一个 ComponentContent 已弹出时再开报错 103302，内容不对报 103301。另有 openCustomDialog(options: promptAction.CustomDialogOptions): Promise<number>（自 API 12）返回弹窗 id，配 closeCustomDialog(dialogId: number)
- 〔做法第 1 步〕promptAction.BaseDialogOptions 的 alignment?: DialogAlignment（自 API 11）是弹窗在竖直方向上的对齐方式，默认 DialogAlignment.Default，文档只写「默认对齐」、没写落在竖直哪个位置；DialogAlignment.Center（值 1）为垂直居中对齐；autoCancel?: boolean（自 API 12）默认 true，点遮罩层关闭弹窗；注册了 onWillDismiss 时，点遮罩、侧滑、三键 back、键盘 ESC 都先进回调、不立刻关闭
