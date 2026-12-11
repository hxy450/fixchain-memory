# ArkUI Web 带整页失败和重试时，只让主框架错误切换页面级状态

ID：`lesson-52e867c99feb5e8f6a0d` · 版本：1

[本主题](index.md)

## 何时使用

ArkUI Web 承载 H5 并有加载进度或整页失败卡。onErrorReceive 用无参模板，或没有判断请求是否为主框架就关闭进度和盖失败层。

## 适用情境

用于 Web 自管的整页状态，含资源加载错误和已约定为整页失败的 HTTP 错误。

## 例外与边界

- 源约定了资源级提示或错误占位时，在受影响的资源或子视图内保留反馈。现有整页状态已按同等范围分派时沿用。

## 原因

资源回调也会报图片、脚本和内嵌框架错误。把它们写入页面级状态会遮住仍可操作的主文档。

## 做法

1. 只在 onErrorReceive((event) => …) 的 event?.request?.isMainFrame() 为 true 时结束本次主页面加载并显示整页失败及重试。子资源与无法确认归属的错误走资源级记录或既有局部反馈，保持页面级状态。
2. 既有契约也把某些 HTTP 状态当整页失败时，在 onHttpErrorReceive 同样按 event.request.isMainFrame() 守卫，再按契约匹配状态。按需在主页面 onPageBegin 重置新一轮状态，保留失败结果直至用户重试或发起新的主页面导航。
3. 源通过外部包装器打开 URL 而错误页契约未给出时，以已知入口行为为范围，仅在目标确定需要整页失败 UI 时接上述守卫。

## 可选检查

- 在真机分别触发可用主页面的子资源失败和主文档加载失败，核前者主内容仍可用，后者出现失败卡并可重新加载。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-5824acb4fd986e7cbbcc](../../../store/cases/case-5824acb4fd986e7cbbcc/28eed4d80ee5f137c1bb4eb9b2a778384751d8d50275ffe63e687d33e9281832.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`28eed4d80ee5f137c1bb4eb9b2a778384751d8d50275ffe63e687d33e9281832`
