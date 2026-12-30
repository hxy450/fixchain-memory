# 单视图对父容器居中、兄弟向下或向末端单向悬挂时（ConstraintLayout 单向约束、RelativeLayout layout_below），用 RelativeContainer 或不占位的挂层复刻，不把两者整组居中

ID：`lesson-e607a28fcd91acd2b40f` · 版本：6

[本主题](index.md)

## 何时使用

规格提取阶段把 ConstraintLayout 约束翻译成容器与定位决策，或页面实现阶段落定容器时；转换 RelativeLayout 控件排（按钮 layout_centerVertical、标签 layout_below）时；标题单独居中、附属按钮挂在标题末端时

## 适用情境

源 ConstraintLayout 中一个子视图以 start/end/top/bottom 四向锚定 parent 自身居中，另一个兄弟只以 constraintTop_toBottomOf 等单向约束挂在它下方，兄弟之间没有双向约束。也包括 RelativeLayout 控件排：按钮 layout_centerVertical，标签以 layout_below 挂在各自按钮下方，兄弟之间有固定 margin。也包括横向悬挂：标题两侧约束 parent 单独居中，附属按钮只以 constraintStart_toEndOf 接在标题末端并与标题上下对齐，按钮按条件出现时标题位置不变。

## 例外与边界

- 兄弟之间有双向约束构成 chain 时，按 chain 语义（chainStyle）另行转换，不适用本条

## 原因

只有相邻视图互相双向约束才构成 chain；单向悬挂的兄弟不参与居中，被居中的只有锚定 parent 的那个视图。改成 Column 整组居中后，该视图中心会上移 (间距 + 兄弟高度) / 2。来源中规格把这种布局概括成“垂直居中链”：结构段写对了锚点，决策表却选了 Column 居中，项目级映射基线也写成“居中约束链 → Column 居中”，实现照做。另一应用中，城市卡的天气图标与描述块同时约束到 parent 的 start 与 end、在整卡中居中，转换者却把它放进 Row 里 Blank() 之后，天气信息被推到右侧、挨着温度。

## 做法

1. 规格提取时逐个子视图记下纵向锚点指向 parent 还是兄弟，再判断是否构成 chain；把决策写成“A 在容器内自身居中，B 以 top 锚 A 底部加间距”，写完与同文件的页面结构段对账；项目级映射基线里的笼统映射按同一规则改成按约束区分。
2. ArkUI 用 RelativeContainer：A 设 .alignRules({ middle: { anchor: '__container__', align: HorizontalAlign.Center }, center: { anchor: '__container__', align: VerticalAlign.Center } })；B 设 .alignRules({ middle: { anchor: '__container__', align: HorizontalAlign.Center }, top: { anchor: '<A 的 id>', align: VerticalAlign.Bottom } }).margin({ top: <源间距> })；被锚定的子组件要设 id。 兄弟挂在居中标题末端（constraintStart_toEndOf 标题、与标题上下对齐）时同用 RelativeContainer：标题按自身中心锚 __container__，按钮写 .alignRules({ left: { anchor: '<标题 id>', align: HorizontalAlign.End }, center: { anchor: '<标题 id>', align: VerticalAlign.Center } })（left 规则在 RTL 下不镜像；应用支持 RTL 时改用 API 12 起的本地化写法，水平方向写 start: { anchor: '<标题 id>', align: HorizontalAlign.End }）；RelativeContainer 不写高度等同 100%、会占满父容器高，写 'auto' 又因标题以 center 锚了 __container__ 而在竖直方向不生效，所以做标题行时给它写确定高度（按源标题行高，取标题与按钮中较高者）；不放进同一居中 Row（标题会偏移），也不在未设固定宽高的 Row/Column/Flex 上写 .position({ x: '100%' })（此时参照第一个设了固定宽高的祖先定位，按钮可能落到屏外）。
3. 实现阶段若规格给的是 Column 整组居中，先用源 XML 的 constraint 属性核对；与源约束冲突时按源约束实现，并在转换报告标出。
4. 列表项中同时约束到 parent 首尾的信息块在整卡居中：用 Stack 居中叠放或 RelativeContainer 居中对齐，不放进用 Blank() 分隔的横向 Row；贴 parent 末端的兄弟单独按末端锚定。
5. RelativeLayout 控件排中按钮保持源尺寸，由 Row alignItems(VerticalAlign.Center) 对齐；layout_below 的标签做成不占行高的下挂层（Stack 加 position，或 RelativeContainer alignRules），逐个兄弟补齐源 margin，不用统一的大槽位把图标和标签一起居中。

## 可选检查

- 对居中结果有疑问时，用布局 dump 比较被居中视图的中心与容器内容区中心，单视图居中时两者应重合；无需另起截图任务。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-06c7df8f8d85e13580ac](../../../../store/cases/case-06c7df8f8d85e13580ac/767f3bf7e0755cd31ebe0ca6d00afe404823b943afadfa0ba9709c674b9dfefa.json) · 结论：diagnosis, recommendation:1
  卡片版本：`767f3bf7e0755cd31ebe0ca6d00afe404823b943afadfa0ba9709c674b9dfefa`
- [case-302d000f2f3426382235](../../../../store/cases/case-302d000f2f3426382235/b8623cc122ef86be5b9eadb653b036e388ff607a07bc47721d5d1cafbd337f5d.json) · 结论：diagnosis, recommendation:1
  卡片版本：`b8623cc122ef86be5b9eadb653b036e388ff607a07bc47721d5d1cafbd337f5d`
- [case-5b7b00a1deb25ed0b8d3](../../../../store/cases/case-5b7b00a1deb25ed0b8d3/dd2543536cfc1d7f57010b789da37f6341b5b68b212ffe74c7d5a1e9b9c50b85.json) · 结论：recommendation:2
  卡片版本：`dd2543536cfc1d7f57010b789da37f6341b5b68b212ffe74c7d5a1e9b9c50b85`
- [case-6448a485599bfc0740c6](../../../../store/cases/case-6448a485599bfc0740c6/6a0c664b4b08e5af93142cada5ed1a65cd5c23d174419c3f0df2e98fbab947dd.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`6a0c664b4b08e5af93142cada5ed1a65cd5c23d174419c3f0df2e98fbab947dd`
