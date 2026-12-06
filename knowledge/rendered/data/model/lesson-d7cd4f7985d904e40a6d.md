# 写入记录的作答用时由数据层从载入时起计量，不取受显示开关控制的界面计时器

## 何时使用

规格提取与页面实现阶段，确定写入记录的耗时（作答用时、停留时长）由谁计量、填给接口的 millisecondsTaken 一类参数时

## 适用情境

源端在取卡或载入时由卡对象、调度器开始计时，提交时按上限截断写入记录（timeTaken/timeLimit 一类）；页面另有一个受设置开关控制、可整体隐藏的界面计时器；目标调度接口要求调用方传入用时。

## 原因

把界面计时器的读数当记录用时，计时器默认隐藏或未启动时记录写成 0，依赖该字段的学习时长等统计随之失真。

## 做法

1. 规格把“记录用时”（何时开始、何时截断、上限取自哪个配置）与“界面计时器”（显示开关、样式）写成两条独立契约；需求出现 timeTaken、timeLimit 等符号时读到定义再写锚点。
2. 实现时沿源端提交调用链查清用时由谁计量，从载入题面起计时，隐藏只影响显示；写入前按源端上限截断。

## 可选检查

- 用缺省配置（不显示计时器）提交一次，读回记录用时非 0 且不超过上限

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 未用安卓平台资源与源码；依赖库 io.github.david-allison:anki-android-backend 0.1.68-anki26.05（Anki 26.05 rslib），另比对 Anki 25.09.2、26.09.3。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 2 步〕Anki 调度后端 answer_card 写入前把调用方传入的 milliseconds_taken 截成 min(传入值, 预设 cap_answer_time_to_secs × 1000)，预设取卡片所在牌组的（卡在筛选牌组里时取原牌组的）；读预设时 cap_answer_time_to_secs 不在 1–9999 之内的（如存成 0）按 60 处理（即预设没有另设时的默认值），读不到预设时也按 60，所以截断上限总在 1–9999 秒之间。截过的毫秒数写进复习记录 revlog.time，并累加进卡片当前所在牌组（在筛选牌组里时是筛选牌组）及其各级父牌组当天的学习用时统计。后端自己不计时，写进去的用时只来自调用方传入的值
- 〔原因 / 做法第 1 步〕Anki 牌组预设没有另设时，show_timer 为 false（旧 JSON 键 timer 为 0，不显示答题计时器），cap_answer_time_to_secs 为 60（旧 JSON 键 maxTaken 为 60 秒）；预设里另设了的以预设为准，但读预设时 cap_answer_time_to_secs 不在 1–9999 之内的（如存成 0）按 60 处理。两项互不影响：不论是否显示计时器，后端都按 cap_answer_time_to_secs 截断用时
- 〔做法第 2 步〕systemDateTime（从 '@kit.BasicServicesKit' 导入）的 getUptime(timeType: TimeType, isNanoseconds?: boolean): number 同步返回自系统启动以来经过的时间，isNanoseconds 不传或为 false 时单位毫秒、为 true 时纳秒；TimeType.STARTUP（0）包含深度睡眠时间，TimeType.ACTIVE（1）不包含（首段 @since 10）
- 〔做法第 2 步〕ArkUI 通用属性 visibility(value: Visibility) 控制组件显示或隐藏，未设置时显示：Visibility.Visible 显示，Visibility.Hidden 隐藏但参与布局占位，Visibility.None 隐藏且不占位
- 〔做法第 2 步〕ArkUI if/else 条件渲染里，判断用的状态变量变化使分支改变时，移除此前分支构建的全部子组件，再执行新分支的构建函数；分支切换不更新、也不保留原有子组件的状态，新建的自定义组件实例的状态变量取初值
