# 源列表开了 fastScrollEnabled 时，用绑定列表 Scroller 的 ScrollBar 组件做可拖动快速滚动条

ID：`lesson-a9f1b2bb7e0742cf2c88` · 版本：2

[本主题](index.md)

## 何时使用

规格提取与界面实现阶段，为启用快速滚动（fastScrollEnabled 加自定义 thumb/track）的列表决定目标控件时

## 适用情境

源 RecyclerView 设 app:fastScrollEnabled=true 与 thumb、track drawable，常同时写 scrollbarSize=0dp 隐藏系统滚动条；目标是 ArkUI List/Scroll，规格准备写“无等价接口”、只关掉系统滚动条或自绘细条。

## 原因

快速滚动条是独立于系统滚动条的可拖动控件，scrollbarSize=0dp 只隐藏后者；只写 BarState.Off 就丢了快速定位能力，自拟细条则样子与原版不同。

## 做法

1. 列表关掉系统滚动条（.scrollBar(BarState.Off)）的同时，在与列表叠放的层里接上 ScrollBar({ scroller }) 组件（与 List 传同一个 Scroller），子组件画滑块、轨道另画在其下，颜色取源 thumb、track drawable。
2. 规格把快速滚动条单列为控件要求：哪些页面有、何时出现、滑块与轨道颜色、可拖动；不以“登记差异”代替做法。
3. 多个页面共用同一套 thumb、track 时做成一个公共组件；粗细和长度照 AndroidX FastScroller 的算法取，不直接抄 drawable 里写的尺寸：应用没有覆盖 fastscroll_default_thickness 时，滑块和轨道的边界宽各是 8dp 与该 drawable 固有宽度中的较大者（drawable 写的宽小于 8dp 时边界仍是 8dp）；滑块长度是可见高度² ÷ 内容总高、不超过可见高度，drawable 里写的高度不参与，库里也没有最小长度，要给目标定最小长度时量原版截图，不自拟。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f2e8faaf9e8da3c51ee9](../../../../store/cases/case-f2e8faaf9e8da3c51ee9/fae5ab03f299eab982432e5b89442068c16d3c3bc98608097dd37b2f123bf6dc.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`fae5ab03f299eab982432e5b89442068c16d3c3bc98608097dd37b2f123bf6dc`
