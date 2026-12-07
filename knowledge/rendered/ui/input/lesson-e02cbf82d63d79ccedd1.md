# SeekBar 进度条迁 ArkUI Slider：非拖动时跟随父组件传入的位置，点按轨道（Click）与拖动松手（End）都提交定位

## 何时使用

界面实现阶段，把源端由播放状态驱动的 SeekBar 或进度控件转换为 ArkUI Slider，确定滑块数值来源与提交定位的事件时

## 适用情境

源端每次更新都把最新播放位置推给进度控件（只在拖动中忽略外部位置），onStopTrackingTouch 在点按轨道和拖动松手时都会提交定位；目标子组件用 @Param 接收位置，另设 @Local 保存拖动中的值。

## 原因

@Local 只在 aboutToAppear 从 @Param 拷贝一次时，父组件后续传入的位置不再进入界面，进度条和已播时间停在打开时的值；ArkUI Slider 点按轨道使滑块移动时报 SliderChangeMode.Click（拖动中值变化报 Moving，连贯拖动不报 Click）；文档也写 Begin、End 在点击时触发，但没有规定点按时 End 与 Click 的先后、End 带的是不是点按后的新值，只在 End 定位时点按轨道不一定定位。

## 做法

1. 滑块值在非拖动状态跟随 @Param：用 @Monitor 监听该 @Param 同步本地值，或直接绑定 @Param、只在拖动期间用本地值；Begin、Moving 只更新本地显示并标记拖动中。
2. onChange 里 SliderChangeMode.End 和 SliderChangeMode.Click 都调用定位，并清除拖动标记。

## 可选检查

- 检索 aboutToAppear 里 this.x = this.param 一类一次性赋值，确认父组件更新该 @Param 后界面是否需要跟随。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（android.widget.AbsSeekBar、SeekBar；AbsSeekBar 另比对 AOSP android11/12/13-release）；平台资源与依赖库不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 2 步〕Slider 的 onChange(callback: (value: number, mode: SliderChangeMode) => void): SliderAttribute（API 7 起）在拖动或点击时触发，value 的精度由 step 决定；SliderChangeMode 为 Begin = 0（手势或鼠标接触、按下滑块）、Moving = 1（拖动滑块过程中）、End = 2（手势或鼠标离开滑块，包含正常拖动结束；value 设得小于 min 或大于 max、异常值恢复成默认值时也触发）、Click = 3（API 8 起，点击滑动条使滑块移动）
- 〔原因 / 做法第 2 步〕Slider 的 onChange 说明（文档与声明的 NOTE 同文）：Begin 和 End 在点击时触发，Moving 和 Click 在 value 变化时触发，连贯的拖动动作不触发 Click；文档和声明都没有写点按轨道时 Click 与 End 的先后，也没有写 End 带的是点按前还是点按后的值
- 〔原因 / 做法第 2 步〕Slider 的 sliderInteractionMode(value: SliderInteraction)（API 12 起）设交互方式，不设时为 SliderInteraction.SLIDE_AND_CLICK（0，可拖滑块或点滑轨使滑块移动，按下即移动）；SLIDE_ONLY（1）禁止点滑轨移动滑块；SLIDE_AND_CLICK_UP（2）在抬起位置与按下位置一致时才在抬起时移动
- 〔适用情境〕android.widget.AbsSeekBar（SeekBar 的父类）的触摸处理：不在可滚动容器里时，按下即调 onStartTrackingTouch 并把进度跳到触点（onProgressChanged 的 fromUser 为 true），抬起时调 onStopTrackingTouch；在可滚动容器里（View.isInScrollingContainer()：某个祖先 ViewGroup 的 shouldDelayChildPressedState() 返回 true；ViewGroup 默认返回 true，FrameLayout、LinearLayout、RelativeLayout、AbsoluteLayout 覆写为 false，ScrollView、HorizontalScrollView 为 true）时按下只记下位置，移动超过 touch slop 才开始拖动，没超过就抬起时按点按定位依次调 onStartTrackingTouch、把进度跳到触点、调 onStopTrackingTouch；拖动中收到取消事件也调 onStopTrackingTouch。这两种情形下，按下点离滑块当前位置不超过 getThumbOffset()（没另设时为滑块图宽的一半）时进度都不跳到触点，保持按下时与滑块的偏移跟手（android-36.1 与 Android 11、12、13 发布分支相同，更早未核）。点按轨道和拖动松手都以一次 onStopTrackingTouch 结束；控件未启用时不处理触摸
- 〔原因 / 做法第 1 步〕@Param 装饰的变量不能在组件内直接修改（要在本地改可配 @Once，或经 @Event 改数据源）；父组件传入的数据源是状态变量（@Local 或 @Param）时，数据源变化会同步给子组件的 @Param，并刷新关联的组件。@Local 不能从外部初始化，必须在组件内部初始化
- 〔原因〕aboutToAppear 在创建自定义组件的新实例后、执行 build() 前调用，允许在其中修改状态变量，修改在随后的 build() 中生效；状态变量改变引起的重新渲染只刷新与它关联的组件，这一流程不调用 aboutToAppear
- 〔做法第 1 步〕@Monitor（API 12 起）在 @ComponentV2 组件里装饰成员方法，监听 @Local、@Param、@Provider、@Consumer、@Computed 装饰的变量，回调参数为 IMonitor；用严格相等（===）判断是否变化，一次事件里多次修改同一属性时用初始值和最终值比较；一个 @Monitor 可写多个路径（如 @Monitor('a', 'b')），同一事件里一起变化只回调一次；它在状态变量初始化完成之后生效、组件销毁时失效
- 〔做法第 1 步〕@Once 必须和 @Param 一起用：只在初始化时接受外部传入值，之后数据源的变化不同步给子组件，同时允许在本地修改这个 @Param
