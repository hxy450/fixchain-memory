# onClick 与长按手势同挂一个组件时，长按成功不再回调点击：不加忽略点击标志

## 何时使用

界面实现与审查阶段，把同时带点击与长按回调的控件转成 onClick 加长按手势时

## 适用情境

源端同一控件既有点击回调又有返回 true 的 setOnLongClickListener；目标在同一组件上写 onClick 和 .gesture(LongPressGesture(...))，写者担心长按松手后还会触发一次点击。

## 例外与边界

- 两个手势用 parallelGesture 绑定成并行时不在此列

## 原因

不存在并行手势时，一个手势成功后本次操作里其他手势不再有成功机会（OpenHarmony 手势交互指南“手势响应规则”），长按后没有补发的点击；为它预置的“忽略下一次点击”标志一直留着，吃掉用户下一次真实点击。

## 做法

1. 直接写 onClick 加 .gesture(LongPressGesture().onAction(...))，onClick 里只放原点击动作，不加“忽略下一次点击”的标志。组件本身可拖出（如 Image，draggable 自 API 11 起默认 true）时，默认 500ms 的长按会输给拖拽：另设 .draggable(false)，或把 LongPressGesture 的 duration 设成小于 500（安卓长按时长取系统设置，AOSP 出厂值 400ms，Android 7.0 及以前 500ms）。
2. 代码里出现“某事件里置位、等下一次点击才清掉”的抑制标志时，按“长按后松手，再正常点一次”走一遍；清标志的点击不是由同一次按压产生的，就判为缺陷删掉，不以“再点一次就好”放过。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码 AOSP android-16.0.0_r1（长按缺省时长另比对 8.1.0 至 13 各版标签）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕OnLongClickListener 返回 true 时抬手不再触发 OnClickListener（控件的触感反馈没有另设关闭时，还带一次长按触感反馈）；返回 false 且该控件没有上下文菜单或 tooltip 接手时，长按回调执行过后抬手仍照常 performClick，两个回调都发生
- 〔适用情境〕安卓长按时长取系统设置 long_press_timeout（用户或厂商可改），到时手指还按着就回调 onLongClick。AOSP 写进系统设置的出厂值：Android 7.0 及以前 500ms，7.1 起（含 8 及以后）400ms。代码里的兜底常量 DEFAULT_LONG_PRESS_TIMEOUT 在 Android 10 及以前仍写 500、Android 11 起为 400，只在系统设置没有值时用到
- 〔原因〕ArkUI 手势响应规则：不同条件的手势先达成者先响应；不存在并行手势时，一个手势成功后本次操作里其他手势都不会再成功
- 〔原因〕onClick 虽叫事件，实际是基本手势（等同 count 为 1 的 TapGesture），同样参与命中测试、响应链收集和手势竞争
- 〔原因〕同一组件上写 onClick 和 .gesture(LongPressGesture(…))（非并行绑定）时，设备上长按成功后本次松手不触发 onClick；长按回调里置位、靠下一次 onClick 清掉的标志会让下一次真实点击被丢弃
- 〔做法第 1 步〕LongPressGesture 默认单指、duration 500ms、repeat false；onAction 在长按识别成功时（手指仍按着）回调，onActionEnd 在识别成功后最后一根手指抬起时回调
- 〔做法第 1 步〕Text、TextInput、TextArea、Hyperlink、Image、RichEditor 等默认支持拖拽的组件上长按与拖拽冲突：长按时长小于 500ms 时长按优先，达到或超过 500ms 时拖拽优先
- 〔例外与边界〕parallelGesture 是并行绑定方法：它绑定的手势与同类型的子组件手势可以同时成功，不受“一个成功其他失败”的限制
