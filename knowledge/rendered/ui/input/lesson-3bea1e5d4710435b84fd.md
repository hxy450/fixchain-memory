# MaterialButtonToggleGroup 单选切换时只按新选中项改条件，不补一次清空请求

## 何时使用

界面实现阶段，翻译单选按钮组的 addOnButtonCheckedListener 时

## 适用情境

源端单选模式的 MaterialButtonToggleGroup 监听里有“!isChecked 且 checkedButtonId == NO_ID 时清除条件”一类分支，写者推断从 A 切到 B 会先经过“无选中”。

## 原因

库先更新选中集合再依次派发回调，A 的取消回调里 checkedButtonId 已是 B；按“先清空再选中”翻译会多发一次全量请求，和随后的请求竞争。

## 做法

1. 从 A 切到 B 只按 B 改条件；清除分支只用于点掉当前项、没有任何选中项的情形（material 1.5.0、1.13.0、1.14.0 源码同样如此；A 的取消回调与 B 的选中回调谁先到随库版本和按钮顺序不同，不要依赖先后）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 material 1.5.0、1.6.0、1.13.0、1.14.0（官方源码包）；平台资源与框架源码未用。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕MaterialButtonToggleGroup 的 singleSelection、selectionRequired 在布局和代码没有另设时都是 false；单选模式下 getCheckedButtonId() 返回选中项、没有选中项时为 View.NO_ID，多选模式下恒为 View.NO_ID
- 〔原因〕material 1.6.0 起（含 1.13.0、1.14.0）：先把选中集合整体换成新值，再按子按钮在组内的顺序逐个更新并只对选中状态变了的项派发回调；从 A 换到 B 时 (A,false) 与 (B,true) 谁先取决于谁排在前面，两条回调里 getCheckedButtonId() 都已是 B
- 〔原因〕material 1.5.0：点 B 时先把 checkedId 记成 B，再取消 A 并派发 (A,false)，最后派发 (B,true)，次序固定；A 的取消回调里 getCheckedButtonId() 同样已是 B
- 〔做法第 1 步〕单选且 selectionRequired=false 时点击当前已选项会取消选中，回调一次 (该项,false)，此时 getCheckedButtonId() 为 View.NO_ID；selectionRequired=true 时点当前项保持选中、不回调
- 〔做法第 1 步〕代码调 check(id) 改选中项时，已注册的 OnButtonCheckedListener 同样收到回调；对已经选中的 id 调 check 不回调
- 〔做法第 1 步〕clearChecked()：1.6.0 起只对原来选中的项回调 (id,false)；1.5.0 对组内每个按钮都回调 (id,false)，末尾还多回调一次 (View.NO_ID,true)
