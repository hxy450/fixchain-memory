# 源端控件 enabled 随运行态关闭时，目标写 .enabled(条件) 并在回调入口守卫：只降透明度不算禁用

## 何时使用

界面实现阶段，把源端卡片里的单选、开关、滑杆、下拉或可点击行转成 ArkUI，并决定它们在运行中、加载中是否可操作时

## 适用情境

源端父级把 isStreaming 一类运行态传入子卡，子卡把 enabled = isStreaming.not() 传给 selectable/RadioButton、toggleable/Switch、Slider 或可点击行；服务端在该状态下忽略这些设置变更；目标准备用 ArkUI Radio、Toggle、Slider 或带 onClick 的行实现同一设置。

## 例外与边界

- 源端禁用态只靠代码换背景、文字色固定（没有 state_enabled 选择器）时，不用 .enabled(false)，改用回调判态或 hitTestBehavior 拦截（HitTestMode.None 只让该组件自身不响应触摸，子组件照常响应；要连子组件一起拦用 HitTestMode.BLOCK_DESCENDANTS，API 20 起；这两种都不挡祖先节点，外层容器挂的点击照样会被触发；hitTestBehavior 影响的事件里没有按键和焦点事件，键盘操作仍要靠回调判态挡住）

## 原因

opacity 只改外观，控件仍响应点击与拨动，onChange 照样写回设置；服务端又在运行中忽略这类变更，界面显示的新值与实际生效值就不一致。同一张卡里各控件的 enabled 来源相同，只给其中几个加门控时，漏掉的控件看上去变暗却仍可操作。

## 做法

1. 父级把运行态传入子卡时，打开子卡源码列出把它用于 enabled 的每个控件（单选、开关、滑杆、下拉、可点击行），逐个落实，不只按规格的交互描述实现。
2. 源端 enabled 为假时，在同一 ArkUI 控件上写 .enabled(!isStreaming) 承接不可操作，并在 onChange/onClick 入口再判态返回；只写 opacity 不算禁用。禁用外观按源端：源端显式给了禁用色或透明度时照写，目标默认禁用透明度与源值不同时不依赖它。
3. 补齐一张卡的多个控件后逐项对照源端的 enabled 来源，确认每个都有门控再提交。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 2 步〕通用属性 enabled(value: boolean)（API 7 起，Radio、Toggle、Slider、带 onClick 的 Row 等所有组件都有）：组件没设 enabled 时默认可交互；enabled(false) 时不响应点击、触摸、拖拽、按键、焦点、鼠标、轴、悬浮、无障碍悬浮、手势、焦点轴和表冠事件
- 〔做法第 2 步〕enabled(false) 的组件及其子组件不参加触摸测试，按下时事件直接交给父组件继续触摸测试；禁用控制只在按下时生效，按下以后、交互过程中再改 enabled 不生效
- 〔做法第 2 步〕StateStyles 的 normal 是组件无状态时（不处在按下、获焦、禁用、选中等状态）的样式，pressed 是按下状态的样式，disabled 是禁用状态的样式；组件 enabled(false) 时处于禁用状态，用 disabled 样式（AttributeModifier 用 applyDisabledAttribute），文档示例都用 enabled 切换这种样式。enabled(false) 以后组件默认显示成什么样（是否降透明度、降多少），enabled 的文档和 Toggle、Radio、Slider、Button 的文档、声明都没写；文档的 enabled 示例在禁用的按钮上另写了 .opacity(0.4)
- 〔原因 / 做法第 2 步〕通用属性 opacity(value: number | Resource)（API 7 起；API 18 起另有 opacity(opacity: Optional<number | Resource>)，传 undefined 恢复为 1）：取值 [0, 1]，小于 0 按 0、大于 1 按 1，未设置时为 1；子组件继承父组件的不透明度并相乘（父 0.1、子 0.8 实际 0.08）；为 0 时隐藏但仍在布局中占位。opacity 的说明只讲显示、不讲交互；文档列出的改变触摸测试或交互的设置是 enabled、hitTestBehavior、onTouchIntercept 和触摸热区（responseRegion 等）
- 〔例外与边界〕通用属性 hitTestBehavior(value: HitTestMode)（API 9 起）：没设时为 HitTestMode.Default（自身和子节点响应，阻塞兄弟节点）；HitTestMode.None（值 3）自身不响应触摸测试，不阻塞子节点、兄弟节点和祖先节点，子组件照常响应；HitTestMode.BLOCK_DESCENDANTS（值 5，API 20 起）自身和全部后代都不响应触摸测试，不影响祖先节点；HitTestMode.Block（值 1）自身响应，阻塞子节点、兄弟节点和祖先节点。hitTestBehavior 影响的是点击、触摸、拖拽、鼠标、轴、悬浮、无障碍悬浮和手势事件的分发，不含 enabled(false) 会挡的按键事件和焦点事件。HitTestMode 是 component/enums.d.ts 里的全局枚举，.ets 里不用导入
- 〔做法第 2 步〕Toggle 的 onChange(callback: (isOn: boolean) => void) 在开关状态切换时触发，isOn 为切换后的状态；Radio 的 onChange(callback: (isChecked: boolean) => void) 在选中状态改变时触发，从未选中变选中传 true、从选中变未选中传 false；Slider 的 onChange(callback: (value: number, mode: SliderChangeMode) => void) 在拖动或点击时触发（Begin 按下滑块、Moving 拖动中、End 离开滑块、Click 点击滑轨使滑块移动）。Toggle 的 isOn、Radio 的 checked、Slider 的 value 支持 $$ 双向绑定（API 10 起）和 !! 双向绑定（API 18 起），$$ 让绑定的变量和组件内部状态保持同步
