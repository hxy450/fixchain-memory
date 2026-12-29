# 源页面的变暗遮罩是独立 View、其后还声明底部栏时，并进公共组件要让出这些区域，不铺满整页放最上层

## 何时使用

公共组件抽取阶段把页面布局里的遮罩并入悬浮菜单等公共组件，以及页面套用自带遮罩的组件、摆放它与底部栏的层级时

## 适用情境

Android 页面布局把变暗遮罩写成独立的全屏 View（点击收起菜单），遮罩之后还声明了播放栏等底部控件，它们画在遮罩之上、菜单展开时仍可见可点；目标用自带遮罩的公共组件叠在整页 Stack 最后一层。

## 原因

遮罩实际盖住什么由它在页面布局里的兄弟顺序决定；组件把遮罩与按钮打包放到页面最上层，原本画在遮罩之上的控件被压暗，点击先被遮罩接走。

## 做法

1. 抽组件前逐个读用到它的布局，列出遮罩之后声明（或 elevation 更高）的控件；组件提供让出这些区域的参数（如底部让出高度），或把遮罩与按钮分开挂载，并写进用法文档与示例。
2. 页面接线时对照本页 XML 里的先后顺序，不照抄组件示例的层级；底栏画在遮罩之上时把底栏实测高度传给组件，组件不支持就补参数或向组件责任方提出。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-30/33/35/37.2；源码 android-36.1；appcompat 1.8.0、material 1.14.0、cardview 1.0.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕Android 同一父容器里 Z 值相同（都没有 elevation、translationZ）且没有自定义绘制顺序时，子 View 按声明顺序绘制，后声明的在上层，触摸从最上层的子 View 开始找能接收的那个
- 〔做法第 1 步〕Android 兄弟 View 先按 Z（elevation + translationZ）排序：Z 大的画在上层并先收到触摸，即使它声明在遮罩之前；Z 相同才按声明顺序；比较只发生在同一父容器的直接子 View 之间
- 〔做法第 1 步〕应用主题和控件没有另设 style、stateListAnimator 时，按钮静止状态自带 Z：Theme.Material 的 Button 和 AppCompat Button（API 21 起）为 2dp（按下另加 4dp，禁用时 0），MaterialComponents 的 Button 为 2dp，Material3 默认的实心 Button 为 0dp
- 〔做法第 1 步〕控件没有另设 elevation 类属性时的默认 elevation：FloatingActionButton 6dp（material 1.14.0 的 MaterialComponents 与 Material3 相同）；BottomNavigationView 在 MaterialComponents 为 8dp、Material3 为 3dp；CardView 为 2dp（cardview 1.0.0），MaterialCardView 在 MaterialComponents 和 Material3 Elevated 样式为 1dp、Material3 Outlined 与 Filled 样式为 0dp
- 〔原因 / 做法第 2 步〕Android 的遮罩设了 OnClickListener（setOnClickListener 会把 clickable 置为 true）或 android:clickable="true" 时消费触摸，它下层的兄弟控件点不到；clickable、longClickable 等点击类标志都没开、也没有触摸监听的 View 不挡触摸，事件落到下层
- 〔原因 / 做法第 2 步〕ArkUI Stack 的子组件按声明顺序层叠，后声明的覆盖先声明的
- 〔做法第 1、2 步〕ArkUI zIndex 只决定同一容器内兄弟组件的层级：值大的盖住值小的，相等时按声明顺序；不同容器里的组件不能靠 zIndex 改变跨容器的层级
- 〔原因 / 做法第 2 步〕ArkUI 组件不设 hitTestBehavior 时为 HitTestMode.Default：自身被命中就阻塞下层兄弟组件（不阻塞子组件），铺满 Stack 的上层遮罩使下面的底栏收不到点击；HitTestMode.Transparent 自身参与触摸测试且不阻塞兄弟，HitTestMode.None 自身不接收、也不阻塞兄弟和子组件
- 〔做法第 2 步〕ArkUI onSizeChange（API 12 起）在布局引起组件尺寸变化时回调，给出变化前后的宽高；onAreaChange 回调的 Area 含组件宽高（单位 vp）及相对父元素、相对窗口的位置
