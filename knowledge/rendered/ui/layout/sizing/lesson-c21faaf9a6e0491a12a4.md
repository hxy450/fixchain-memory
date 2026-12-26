# TextView 只写了 drawablePadding、没有复合图标时它不产生间距：不写成图标与文字的 margin

## 何时使用

规格提取与界面实现阶段，为独立 ImageView 图标与文字的并排行确定间距时

## 适用情境

图标是独立的 ImageView，与 TextView 并排或组成链；TextView 带 android:drawablePadding，但没有 drawableStart/End/Top/Bottom 一类复合图标。

## 原因

drawablePadding 只隔开 TextView 的文字与它自己的复合图标；照这个数值给独立图标和文字之间加 margin，会比源端多出一段空白。

## 做法

1. 先看这个 TextView 有没有复合图标（布局与 style 里的 drawableStart/Left/Top/End/Right/Bottom、drawableStartCompat，代码里的 setCompoundDrawables*）；都没有就忽略 drawablePadding，图标与文字的间距只按两者的 margin、padding 和约束写。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；appcompat 1.7.0、1.8.0；material 1.5.0、1.14.0；官方参考文档。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕android:drawablePadding（setCompoundDrawablePadding）是 TextView 的复合图标与文字之间的间距
- 〔原因 / 做法第 1 步〕TextView 的 getCompoundPaddingLeft、Top、Right、Bottom 返回的是自身该侧 padding，再加该侧复合图标占的空间（有图标时才加）
- 〔做法第 1 步〕复合图标的来源：android:drawableLeft、drawableTop、drawableRight、drawableBottom、drawableStart、drawableEnd，代码里的 setCompoundDrawables、setCompoundDrawablesRelative 及它们的 WithIntrinsicBounds 变体
- 〔做法第 1 步〕AppCompatTextView（appcompat 1.7.0、1.8.0）另认 app:drawableLeftCompat、drawableTopCompat、drawableRightCompat、drawableBottomCompat、drawableStartCompat、drawableEndCompat
- 〔做法第 1 步〕MaterialButton 的 app:icon 由库设成复合图标，库构造时用 app:iconPadding 调 setCompoundDrawablePadding（覆盖 android:drawablePadding）；iconPadding 在没有样式给值时为 0，Widget.MaterialComponents.Button、Widget.Material3.Button 给 8dp，两套的 TextButton 及以它为父的样式（含 OutlinedButton）给 4dp，其中 Widget.Material3.Button.IconButton 另覆盖为 0dp
- 〔原因〕独立 ImageView 图标与只写了 android:drawablePadding=16dp、没有任何复合图标的 TextView 并排时，安卓设备截图里两者间距明显小于另加 16vp 左边距的 ArkUI 画面，接近只计文字自身内边距的距离
