# 复用根节点带 layoutWeight 的 @Builder/子组件先看调用处父容器主轴：Row 里分宽，Column 里分高并挤走后续兄弟

ID：`lesson-71e8dbfa1562a7b3aeb2` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，抽出或复用根节点带 layoutWeight 的标题/说明 @Builder、子组件，把它放进上下排列的区块时

## 适用情境

ArkUI 页面抽出共享的标题+说明列（Column 根节点带 alignItems(HorizontalAlign.Start).layoutWeight(1)，供各设置行的 Row 里占剩余宽度），同一 builder 又作为纵向 Column 的首项使用，下面还有其他控件（如一排选择按钮）；区块常在按内容定高的半模态或面板里。

## 原因

layoutWeight 按直接父容器的主轴分配剩余空间。写给横向行的权重进了 Column 就变成分配高度：标题列吃掉剩余高度，面板被撑高，后面的兄弟控件被推出可视区；编译不报错。

## 做法

1. 调用前看直接父容器：只有横向 Row 里的调用点让它带 layoutWeight(1)。纵向调用点在 builder 外套 Row().width('100%')；或让 builder 根节点不带权重，在各横向调用处用 Column().layoutWeight(1) 包一层（标题列要靠起始侧时包裹列设 alignItems(HorizontalAlign.Start)：Column 默认 HorizontalAlign.Center，按内容定宽的标题列会在包裹列里水平居中）。
2. 给这个共享 builder 新增调用点时，按名称搜出全部调用点逐个核父容器主轴；源布局各项为 wrap_content 时，纵向上不应有子项吃剩余空间。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-b669119292c4b86a3210](../../../../store/cases/case-b669119292c4b86a3210/86ed3075755eca012416d6dba43655093525a296a307e140299685a000720507.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`86ed3075755eca012416d6dba43655093525a296a307e140299685a000720507`
