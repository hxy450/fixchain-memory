<!-- lesson-40fc63b124b4a44e7a9f · 由 lesson-b3bb0bc33f4caded78a2 那组卡重新归并 · 改写库里的 lesson-40fc63b124b4a44e7a9f -->

# 源端开关受控或逐行翻转，目标回调给出新值时，原样写回对应字段或 setter

## 何时使用

把源端受控或逐行翻转的开关接到表单模型或 ViewModel，目标原生控件或复用组件已经在回调中给出新值时。

## 适用情境

源端开关给出自身新状态或在点击中翻转并保存该行状态，目标复用组件用 @Param isOn 和 @Event onToggleChange(nextState) 传值，却在页面里丢掉入参、调用按旧值取反的接口。另一种写法是目标原生 Toggle 直接用 $$ 绑定普通 DTO 的嵌套布尔字段，表单其后从 DTO 组装保存请求。

## 例外与边界

- 与源端逐行取反一致的 ViewModel.toggleX() 可保留给约定取反的入口，持久化键和各行独立绑定照源保留。
- 目标已用可观察字段双向绑定且覆盖程序回填和提交，或已按回调新值正确写回时，保留现有写法。

## 原因

从页面副本或 ViewModel 的旧值取反会丢掉控制器给出的新值。普通 DTO 的字段赋值也缺少驱动 V2 界面更新的观察能力，导致界面状态与提交模型可能分离。

## 做法

1. 源端开关按回调值更新或逐行翻转，而目标把带值的 @Event 接成无参取反，或把 Toggle 的 isOn 用 $$ 绑到普通 DTO 嵌套字段时，把回调传来的新值原样交给该行 setter 或显式写进对应 DTO 字段。
2. 复用组件接 ViewModel 时，调用对应 setX(nextState)，缺少 setter 时补上。该行本地状态与即时持久化使用同一个值，继续使用该行自己的持久化键。
3. 普通 DTO 接原生开关时，让 Toggle 的 isOn 读取当前布尔值并保留对应 type，由 onChange((isOn: boolean) => …) 显式写回 DTO，保存从同一字段组装请求。若 UI 还要随程序载入或回填刷新，可用页面 @Local 布尔值在载入和回调时同步，或用 new 创建 @ObservedV2 表单模型并对该字段加 @Trace。
4. 替换源端整行可点的开关时保留整行点击区域和源端无障碍分组。

## 可选检查

- 逐一操作相邻开关并回读各自状态，表单保存前核对请求体的开关字段与最后一次用户选择相同。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 做法第 1、2 步〕V2 自定义组件在 API 12 起可用 @Param、@Event 接收输入及回传事件，回调同步赋值时父组件的值立即更新，变化回传到子组件的 @Param 是异步的，事件调用刚结束时子组件读到的仍可能是旧值。
- 〔例外与边界 / 原因 / 做法第 1、3 步〕系统组件的 $$ 从 API 10 起支持 Toggle.isOn 的布尔双向同步，界面刷新还依赖数据源具备状态观察能力，V2 普通 DTO 的未观察成员原位赋值本身不会触发绑定该成员的组件刷新。
- 〔标题 / 做法第 1、3 步〕Toggle 的 isOn?: boolean 与 onChange(callback: (isOn: boolean) => void): ToggleAttribute 从 API 8 起可用，ToggleType.Switch、ToggleType.Checkbox 和 ToggleType.Button 共用该状态接口，状态切换时回调值 true 表示变为开、false 表示变为关，创建时未指定 isOn 则为 false。
- 〔原因 / 做法第 3 步〕从 API 12 起，V2 的 @Local 布尔成员变化可刷新绑定 UI，由 new 实例化的 @ObservedV2 类也能通过 @Trace 观察布尔等字段变化并刷新对应 UI，未标记字段及直接由 JSON.parse 得到的对象没有这项类属性观察。
- 〔做法第 4 步〕Stage 下 accessibilityGroup(value: boolean): T 从 API 10 起可用，true 将该组件及其子节点作为一组供无障碍服务聚焦和朗读，子节点显式设置 accessibilityLevel('yes') 时仍可按读屏规则获得焦点，未设置时分组为 false。
