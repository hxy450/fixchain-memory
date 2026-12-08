<!-- lesson-d5bc92e1daf885f43071 · 由 lesson-b714378f18d168bce81c 那组卡重新归并 · 新建 -->

# 源端深链把路径与 query 一起交给各目的页时，鸿蒙壳按每个接收页读的键构造参数再入栈

## 何时使用

实现从 Want.uri 到 Navigation 的深链分发时，源端目的页读取查询参数，目标壳却给对应路由传空参数或漏填查询字段。

## 适用情境

源端监听把 pathname + search 整体交给路由，目标页从 URLSearchParams 读查询键。也适用于源 Activity 用 Intent.data 的 URI 决定路径、从同一个层级 URI 的查询项喂给各目的页的分发器。鸿蒙壳已能匹配路由名，参数却没从解析器接到页面。

## 例外与边界

- 源端接收页不消费 query 的键由壳忽略。该页完全不需要入参时沿用空参数，另有路径参数时仍按该页契约传入。
- 已按每个目的页的契约传入 query 的分支照用。
- 有独立的深链返回栈语义时，沿用该入口已确定的栈操作，把构造好的参数交给目标页的那次入栈。

## 原因

路径匹配只能定下目的地。NavPathStack 的路由名与参数是两个输入，壳把带 query 的链接分发为空载荷时，目标页虽能打开，却只拿到空载荷或自身的缺省状态。

## 做法

1. 源端保留 pathname + search 或由同一 URI 取路径和 query，而目标壳有分支漏传查询值时，按每个已匹配的目的页补齐它实际读取的查询键。用它的参数契约构造 param，空参数只留给确实无入参的路由。
2. 沿用壳中已解析的 query。源端用 URLSearchParams 且壳拿到的是 search 字符串时，用 `new url.URLParams(search)` 的 `getAll` 取值。数组为空时走缺参处理，有值时按源端读法交付首项或完整数组。
3. 源端从 Android 层级 Uri 消费 query 且壳已有对应读取逻辑时，沿用该逻辑保留键和解码规则。读取不到必填值时走源端缺参处理，对明确传入的空值按源端语义处理。
4. 按已匹配的固定路由名入栈。目标 onReady 用 instanceof 时，import 它判型的参数类，按接收字段填入查询值后传给 pushPathByName，接收端在 pathInfo.param 取值并沿用自己的解析或转换。
5. 把路径、接收页消费的键与缺省值、参数类和字段列进壳层派工。写脚本核对分发表的带参分支，只复核查询键遗漏、载荷为空或无法静态解析的项。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境 / 做法第 1 步〕Stage 模型的 `Want` 可从 `@kit.AbilityKit` 导入，其 `uri?: string` 自 API 9 起可携带链接字符串，未填写 uri 的 Want 没有可从该字段读取的链接。
- 〔标题 / 适用情境 / 做法第 1、3 步〕Android 的 `Intent.getData(): Uri` 返回 Intent 携带的 URI，未设 data 时返回 null。对于层级 URI，`Uri.getEncodedQuery()` 返回路径之后的编码查询部分，未带 query 时为 null。
- 〔做法第 2 步〕从 `@kit.ArkTS` 导入 `url` 后，`new url.URLParams(init?: string[][] | Record<string, string> | string | url.URLParams)` 自 API 9 起可解析查询字符串，字符串可以带 `?` 前缀。`URLParams.getAll(name: string): string[]` 自 API 9 起返回该键的全部值，缺键返回空数组。
- 〔适用情境 / 例外与边界 / 做法第 3 步〕Android 层级 `Uri` 的 `getQueryParameter(String key)` 返回首个匹配值，缺键为 null，显式空值为空字符串，并把值中的未转义 `+` 解为空格。`getQueryParameters(String key)` 返回按出现顺序解出的所有匹配值，缺键为空列表，其值解码保留未转义的 `+`。
- 〔原因 / 做法第 1、4、5 步〕Stage 模型下，ArkUI 内建 `NavPathStack.pushPathByName(name: string, param: unknown, animated?: boolean): void` 自 API 10 起按 name 入栈并传入 param，API 11 起可用 animated 控制转场，未指定 animated 时支持转场。
- 〔做法第 4 步〕Stage 模型下，ArkUI 组件内建接口 `NavDestinationAttribute.onReady(callback: import('../api/@ohos.base').Callback<NavDestinationContext>): NavDestinationAttribute` 自 API 11 起在目的页构建子组件之前回调，`NavDestinationContext.pathInfo: NavPathInfo` 的 `param?: unknown` 是该页路由参数。
- 〔做法第 4 步〕当接收方用 `instanceof` 判断路由参数时，接收分支按运行时原型链匹配，其他无继承关系的参数类不会命中该分支。
- 〔原因 / 做法第 1、4、5 步〕在壳的分发器识别了带查询的链接、却给按参数类判断并从中初始化字段的目的页传入空载荷时，收尾功能验证中目的页打开后文本为空、日期数值为 NaN。
