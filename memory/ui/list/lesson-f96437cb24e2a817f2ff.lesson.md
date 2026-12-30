# 源网格在代码里按屏宽算列数、余宽平分到左右内边距时，按实测宽算同样内边距，不用 Flex 居中

ID：`lesson-f96437cb24e2a817f2ff` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，把固定单元的 RecyclerView 网格迁成 ArkUI 换行布局、决定整行在容器内的水平位置时

## 适用情境

网格单元尺寸固定，列数与左右内边距不在 XML 里，而由 Fragment/ViewDelegate 代码按屏宽计算（设 spanCount 并 updatePadding）；目标准备用 Flex wrap 一类换行容器承载。

## 原因

只读单元 XML 看不到整行怎么摆：换行容器默认从起始边排，余宽全留在一侧；改用主轴居中又会让不满的末行也居中，而源端靠两侧内边距居中时末行仍靠左。

## 做法

1. 迁网格前，除单元 XML 外读持有该 RecyclerView 的 Fragment/ViewDelegate，取列数、LayoutManager 与 updatePadding 的计算式。
2. 源端是“列数＝可用宽整除单元整宽（单元宽加两侧间距）、左右内边距各为余宽一半”时，目标按实测容器宽 W 取 n=floor(W/单元整宽)、左右 padding=(W−n×单元整宽)/2，行内保持起始对齐：整行居中、末行靠左。
3. 不用 Flex 的 justifyContent: FlexAlign.Center 代替两侧内边距，它会把不满的末行也居中。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0d2695588251cfeeed23](../../../store/cases/case-0d2695588251cfeeed23/535ff5ae14efda1caf34cb3857f78300ce13310c44f50307e38d273fecb0dde4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`535ff5ae14efda1caf34cb3857f78300ce13310c44f50307e38d273fecb0dde4`
