<!-- lesson-ca790b1f49ce32a1145c · 由 lesson-a58ebfe7a4c55b041b14 那组卡重新归并 · 新建 -->

# Compose 默认滚动或 View 的 overScrollMode 迁到 ArkUI 时，显式恢复对应边缘反馈

## 何时使用

将 Compose 的 verticalScroll、horizontalScroll、惰性列表或惰性网格，以及 Android 滚动 View 转为 ArkUI Scroll 时，源端有边缘反馈而目标保留了默认 None。

## 适用情境

源代码未传 Compose overscrollEffect、未将 LocalOverscrollFactory 或旧版 LocalOverscrollConfiguration 提供为 null，或 Android View 使用 IF_CONTENT_SCROLLS/ALWAYS。目标可滚动区域只写了基础 Scroll 属性。

## 例外与边界

- 源明确禁用边缘效果时保留 EdgeEffect.None。当目标是底部 FIT_CONTENT 且长内容拖不动时，先核对范围与命中，再按源的可滚与无反馈契约单独处理。
- 源提供非默认的 OverscrollEffect 时按其渲染、惯性与可触发条件实现。Spring 是 Android 12 起拉伸反馈在 ArkUI 的近似映射。

## 原因

源端即使省略效果配置也可以由库或 View 默认产生边缘反馈，目标 Scroll 默认关闭该效果。FIT_CONTENT 的特定设备场景还可能暴露出拖动不可达。

## 做法

1. 从源滚动声明识别默认效果和显式覆盖。Compose 默认重载、惰性列表或惰性网格在已核版本且使用默认 factory 时，Android 12 起用 Spring、较旧的发光反馈用 Fade。均设 alwaysEnabled:false，使短内容不额外回弹。Compose 明确关闭时写 None。
2. 源 View 的 OVER_SCROLL_IF_CONTENT_SCROLLS 或未覆写的默认用 alwaysEnabled:false，OVER_SCROLL_ALWAYS 用 alwaysEnabled:true，OVER_SCROLL_NEVER 用 None。效果类型按源的拉伸或发光对应 Spring 或 Fade。
3. 目标是底部 FIT_CONTENT、内容超过弹层上限，而且源 Compose 在 Android 12 及以上使用默认拉伸反馈时，在内容 Scroll 上显式配置 Spring 和 alwaysEnabled:false。用短内容确认无多余回弹，用可超高的长内容确认末项可达。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；androidx.compose.foundation:foundation-android 1.8.0、1.12.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 例外与边界 / 做法第 1 步〕在已比对的 Compose foundation-android 1.8.0 和 1.12.1，省略 overscrollEffect 的 verticalScroll、horizontalScroll 读取 LocalOverscrollFactory，LazyColumn、LazyRow 及 LazyVerticalGrid、LazyHorizontalGrid 的默认 overscrollEffect 由 rememberOverscrollEffect() 取得，同一 composition local 为 null 时没有默认效果。
- 〔例外与边界 / 做法第 1 步〕Compose foundation-android 1.8.0 和 1.12.1 在应用未另设越界工厂、使用平台默认工厂时，以 Android 12 为界创建拉伸节点，之前采用发光节点。显式 overscrollEffect 重载按调用者传值执行，包括 null。
- 〔做法第 2 步〕Android View 初始模式为 OVER_SCROLL_IF_CONTENT_SCROLLS，ScrollView 在 ALWAYS 或在 IF_CONTENT_SCROLLS 且 range 大于 0 时处理边缘反馈，NEVER 跳过该反馈。平台 EdgeEffect 在 Android 12 的标准渲染路径用拉伸，较旧路径为发光。
- 〔原因 / 做法第 1 步 / 做法第 2 步 / 做法第 3 步〕ScrollAttribute.edgeEffect(edgeEffect: EdgeEffect, options?: EdgeEffectOptions): ScrollAttribute 自 API 7 可用，默认 EdgeEffect.None，Spring 表示弹性回弹，Fade 表示阴影边缘效果。API 11 起 { alwaysEnabled: true } 为默认，显式 false 时内容能放下便不开启效果。
- 〔例外与边界 / 做法第 3 步〕HarmonyOS 6.1.0 的底部 FIT_CONTENT 半模态中，长内容 Scroll 缺省 None 时在实测场景拖不动，相同尺寸配置采用 Spring 和 alwaysEnabled:false 时末项可达。
