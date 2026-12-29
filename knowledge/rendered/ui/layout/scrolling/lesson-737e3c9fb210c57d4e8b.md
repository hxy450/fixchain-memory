# 源控件自带 ScrollView、目标弹窗外壳已用 Scroll 包内容时，同一段内容只留一层竖向滚动

## 何时使用

界面实现阶段，移植放进对话框、自身带 ScrollView 的自定义控件，或向默认滚动的公共弹窗放入自带滚动的内容，决定由哪一层滚动时

## 适用情境

源自定义 View 内部用 ScrollView 包住内容、只作为对话框 contentView 使用；目标公共弹窗默认用 Scroll 包内容。

## 原因

两层同向 Scroll 嵌套时内层接走手指拖动；内层内容没有超出时它滚不动、外层也不跟手，超出弹窗的部分滚不到。

## 做法

1. 外壳默认滚动时，内容控件只写 Flex、Column 等不滚动的容器，去掉照搬来的 Scroll。
2. 要保留内容自己的 Scroll 或 List 时，给外壳传关闭滚动的开关（如 scrollContent: false），并给内容确定高度上限。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源与源码 android-36.1；appcompat 1.8.0、material 1.14.0 的对话框布局。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕Android 平台 AlertDialog（Material 主题）、AppCompat 1.8.0、material 1.14.0（Material3 与 MaterialComponents）的对话框布局里，标题和内容部分只有消息区包在 ScrollView / NestedScrollView 中（按钮条另有自己的一层 ScrollView）；setView 放进去的自定义内容区是不带滚动的 FrameLayout，这部分内容的滚动只来自控件自带的滚动容器。平台的手表版布局除外，它把整块内容包在 ScrollView 里。
- 〔原因〕ArkUI Scroll 只支持一个子组件，且只有内容在主轴方向大于 Scroll 自身时才能滚动
- 〔原因〕ArkUI 父子组件都有系统内置滑动手势时，子组件（内层）的手势优先级高，父组件（外层）的手势默认竞争不过它
- 〔原因 / 做法第 2 步〕ArkUI 滚动组件的 nestedScroll（API 10 起）默认 scrollForward、scrollBackward 都是 SELF_ONLY：只滚自己，不与父组件联动；SELF_FIRST 是自身滚到边缘后父组件接着滚，PARENT_FIRST 是父组件先滚，PARALLEL 是两者同时滚；Scroll 设了 enablePaging 或 scrollSnap 又设父组件优先时嵌套滚动不生效
- 〔原因〕弹窗内容区两层同向（竖向）Scroll 嵌套、内层没设 nestedScroll 时，设备上手指在内容区拖动列表滑不动，末行滚不到；只有外层一层 Scroll 时能滑到底
- 〔原因〕ArkUI Scroll 的 edgeEffect 默认 EdgeEffect.None；设了 Spring 等边缘效果时 options.alwaysEnabled 默认 true，内容小于 Scroll 自身也会响应拖动并出现边缘效果
- 〔做法第 2 步〕ArkUI constraintSize 的优先级高于 width、height，constraintSize({ maxHeight }) 给组件高度设上限，单位 vp
- 〔做法第 2 步〕ArkUI Scroll 的高度超出屏幕显示范围时（例如上下还有固定区域），设 layoutWeight 可让它只占父容器主轴的剩余空间
- 〔做法第 2 步〕ArkUI Scroll 里嵌套 List 时，List 不设宽高会默认把全部子项加载出来
