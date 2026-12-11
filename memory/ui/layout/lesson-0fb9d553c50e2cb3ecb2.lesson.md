# 外层滚动页内的 WebView 随文档撑高且自身不滚时，分别跟踪文档高度和锁住根滚动

ID：`lesson-0fb9d553c50e2cb3ecb2` · 版本：1

[本主题](index.md)

## 何时使用

源 ScrollView 的内容中有 wrap_content WebView，纵向滑动由整页消费。目标 Web 写了固定高度、只在一次 onPageEnd 量高，或仅用 nestedScroll 的 PARENT_FIRST 交出手势优先权。

## 适用情境

用于 Web 显示正常文档流、允许访问主文档并且源不要求网页根单独滚动的在线或本地 H5。准备实现和复核时分别认出 Web 高度与手势归属。

## 例外与边界

- 源需要独立滚动的 Web 视口、iframe 或内部滚动面板时，保留该滚动边界，根文档锁滚的做法只覆盖网页根。
- 无法访问主文档或页面按视口高度排版而没有可独立测量的内容高度时，保留源测量契约并标明尚缺的高度或滚动控制条件。
- Web 已完整露出文档，且整页是对应区域的唯一纵向滚动者时沿用。

## 原因

嵌套模式只分派滚动先后，父层到边界时 Web 仍能消耗剩余位移。单次测出的文档高度也只对应当时的内容，内容增高后底部会被截断或在 Web 区域内单独移动。

## 做法

1. 识别随内容撑高的 WebView 和外层唯一滚动契约后，以外层 Scroll 承担纵向视口及整页滚动，独立决定 Web 高度和根滚动约束。支持全量展开的普通文档按第 4 步用原生布局，采用普通 Web 的脚本方案按第 2、3 步实现；仅隐藏滚动条和只用 PARENT_FIRST 的实现都需要恢复这两项约束。
2. 允许执行脚本的页面在每次主文档加载完成后先给 html 和 body 设置 overflow: hidden，再量根文档的 scrollHeight。这个设置只针对网页根，源仍需要的内部滚动节点按各自约定保留。
3. API 10 起可在 onPageEnd 用控制器 runJavaScriptExt 读取测高结果，用已建立的网页 CSS 像素与 Web 布局尺寸的比例换成 vp。首测后对会延迟增高的文档在同一导航内安排有界复测，采用这轮有效测量的最大值并更新 Web.height。新导航作废旧回调和旧最大值，文档会主动收缩时按可独立测量的新内容高度更新。
4. 源是有限普通文档、宽度由外层决定、无需网页缩放或 RESIZE_CONTENT 键盘避让时，Stage API 11 起可用 layoutMode(WebLayoutMode.FIT_CONTENT)，外层仍用 Scroll，给 Web 设 overScrollMode(OverScrollMode.NEVER)。H5 使用与设备宽度匹配的 meta viewport。宽或高超过 7680 物理像素且两轴均不超过 500000 物理像素时，从 API 12 起在创建 Web 时指定 RenderMode.SYNC_RENDER；纯网页视口的内部滚动、瀑布流和依赖 vh 形成高度的文档沿用适合其布局的分支。

## 可选检查

- 从 Web 区域内滑动并经过外层边界，核文档末尾可达、只有外层位移。另覆盖图片晚到或重新导航，核高度更新和旧回调不会覆盖新页。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-a5865fd3dc0a3f9a028e](../../../store/cases/case-a5865fd3dc0a3f9a028e/cf0b7a96bcaebf83a4bce2e24faecced73414020d594df5e5c4be3b1640d3ba0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cf0b7a96bcaebf83a4bce2e24faecced73414020d594df5e5c4be3b1640d3ba0`
