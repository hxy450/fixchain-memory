# 源富文本按触点选择链接时，为每个链接范围绑定点按与长按

ID：`lesson-4e639636a8f46f9adb1e` · 版本：1

[本主题](index.md)

## 何时使用

源链接移动方法按坐标找当前 span，目标准备把它判为能力缺口，或整段 LongPressGesture 从首个 URL 取动作。

## 适用情境

用于 Stage ArkUI Text 中同一段有非链接文字、多个链接或链接跨行的路径。按源分别处理点按与长按。

## 例外与边界

- 源明确让整段内容共享一个动作时沿用整段手势。低于 API 12 或所用承载缺少等效范围手势时，保留具体缺失动作待裁决。

## 原因

链接动作归属于实际文字范围。用整段手势加首链接会让无链接处也弹出链接菜单，并把其他链接的动作交错。

## 做法

1. 发现源按触点找 span，而目标按整段找首链接时，Stage API 12 起先用真实 Text 的 StyledString 范围手势，已有集中坐标派发且 API 14 起可以按链接矩形命中。已记录平台缺能力但 SDK 具备该动作时，把声明与影响交回裁决。
2. Stage API 12 起，Text 用 StyledString 时给每个链接的 `StyledStringKey.GESTURE` 区间构造 GestureStyle，按源分别传 onClick、onLongPress，长按只派发该区间的 URL。普通文本没有链接回调。
3. 集中坐标派发使用 `TextController.getLayoutManager().getRectsForRange` 获取布局完成后的链接 UTF-16 区间矩形，宽高取 `text.RectWidthStyle.TIGHT`、`text.RectHeightStyle.TIGHT`。将触点换到同一组件原点和单位后逐矩形命中，跨行或空白按实际位置派发。API 12–13 用区间手势，接近触点的字符偏移本身不足以判命中。

## 可选检查

- 一段内放两个链接、跨行链接和前后空白，分别点按与长按第一、第二和空白处，核动作的目标及顺序。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-8b307e33adf3d2817a04](../../../store/cases/case-8b307e33adf3d2817a04/2585469b6f2560d0a8b4e6ced070f91257eea43766cb634ab5779774aabdcc80.json) · 结论：diagnosis, recommendation:2, recommendation:5
  卡片版本：`2585469b6f2560d0a8b4e6ced070f91257eea43766cb634ab5779774aabdcc80`
