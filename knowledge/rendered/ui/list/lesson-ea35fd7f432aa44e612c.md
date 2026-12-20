# 按稳定 ID 跨刷新保持多选时，每次成功应用新列表后先把选中 ID 与新的可见 ID 取交集，再更新选择模式、批量栏计数与行标记

## 何时使用

列表服务实现阶段，确定过滤或刷新后的新列表与跨刷新选择状态的更新顺序时

## 适用情境

源端列表按稳定 ID 保存选中项，过滤后重建可见列表并去掉不再可见的选中项；目标把可见行、选中 ID 集与批量操作栏拆成独立状态，刷新成功的分支只按旧选择集给新行写标记。

## 原因

选择集不裁剪时，被过滤隐藏的项仍计入选中数；选中项全部隐藏后列表上没有选中行，批量栏仍显示，批量操作（归档、删除）会作用到用户看不见的项。

## 做法

1. 在刷新成功应用新列表的同一分支里依次做：选中集与新列表 ID 取交集 → 交集为空时退出选择模式 → 同步行标记与批量栏计数；已写好的裁剪方法要在这个分支里被调用。
2. 批量操作的参数取裁剪后的选中集。

## 可选检查

- 选中两项后分别让刷新隐藏其中一项与全部两项，核对剩余 ID、批量栏计数与显隐、行标记，以及批量操作收到的参数。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；kotlin-stdlib 2.3.20（源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕java.util.Collection#retainAll(c) 原地删掉本集合里不在 c 中的元素，本集合有变化时返回 true、没有变化时返回 false；它在 Collection 上是可选操作，不支持修改的集合（如 Collections.unmodifiableSet 包装的）调用时抛 UnsupportedOperationException。ArrayList 的实现按原来的先后次序保留剩下的元素，对每个元素调一次 c.contains；HashSet、LinkedHashSet 用 AbstractCollection 的实现，按迭代顺序对每个元素调 c.contains、不在 c 里的经迭代器删除，LinkedHashSet 剩下的元素仍按插入顺序
- 〔适用情境 / 做法第 1 步〕Kotlin 标准库（kotlin-stdlib 2.3.20）的 MutableCollection.retainAll(elements) 只保留本集合里也在 elements 中的元素，有元素被删时返回 true、集合没有变化时返回 false
- 〔做法第 1 步〕鸿蒙 SDK（API 23）的 ets-loader 自带的 TypeScript 4.9.5 标准库声明里，Set 只有 add、clear、delete、forEach、has、size 和遍历用的 values、keys、entries 与迭代器，没有 intersection、difference 一类集合运算；数组的 filter(predicate) 返回满足条件的元素组成的数组
- 〔做法第 1 步〕ArkUI 状态管理 V1：@State 装饰的数组能观察到整体赋值、数组元素赋值和 push、pop、shift、unshift、splice、copyWithin、fill、reverse、sort 调用，数组项里嵌套属性的赋值观察不到；@State 装饰的 class 对象能观察到自身赋值和它第一层属性的赋值，对嵌套对象属性的直接赋值观察不到、不刷新 UI；@State 装饰的 Set（API 11 起）能观察到整体赋值和 add、clear、delete。状态管理 V2：@ObservedV2 类里 @Trace 装饰的 Array 属性能观察到同一组数组方法，Set 属性能观察到 add、clear、delete
