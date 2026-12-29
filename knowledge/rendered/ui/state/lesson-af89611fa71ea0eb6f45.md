# 在回调中设置的状态连同时机移植（含初始化赋值触发的首次回调），并补齐源控件自带的前置过滤

## 何时使用

界面实现阶段，把 Android 回调中的命令式状态（尾部按钮、进度、空态）和控件监听映射为 ArkUI 声明式条件与事件时

## 适用情境

源在搜索执行等回调里才设置尾部按钮与进度条；SearchView 只在去空白后非空时回调 onQueryTextSubmit，映射参考只给出监听名到事件名的对应。也包括源页面先注册表单数据变更监听（监听里控制工具栏按钮显隐），之后的初始化语句还对输入控件赋值、setter 同步回调监听。

## 例外与边界

- 补上的过滤只判断去掉首尾空白后是否为空；SearchView 交给 onQueryTextSubmit 的是输入框里的原文，不是去空白后的文本，目标过滤后仍把原文交给后续处理，源端监听里自己 trim 的才 trim。androidx.appcompat 的 SearchView 提交前同样有这道去空白判空。

## 原因

改写成仅由参数派生的静态条件会让元素提前出现；漏掉框架自带过滤、并在提前 return 时不复位加载标志，会无限转圈。

## 做法

1. 用只在该回调执行后才置位的状态门控条件渲染。由监听控制显隐或启用的按钮，初值不取 XML 或控件构造默认值：按源端初始化语句顺序走到底，监听注册之后的每条控件赋值（units、value、text、checked 等）追进 setter 看是否回调监听，会回调时首显状态就是监听对当时数据算出的结果（监听注册后一次回调都没有、代码也没直接设显隐时，才是 XML 或控件构造的默认值；有的 setter 值没变就不回调）；目标把赋值挪到监听注册之前时，在初始化末尾显式调用一次同一个刷新函数。
2. 映射控件监听前先核对 Android 控件的前置过滤（如空提交不回调）并在目标事件里补上；凡置了加载标志的路径，提前 return 时都复位。

来源支持：4 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码（框架控件与 android.widget.SearchView）；com.google.android.material:material 1.14.0（源码包）；androidx.appcompat:appcompat 1.8.0。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 2 步〕SearchView 提交时只在查询文本去掉首尾空白后非空才回调 onQueryTextSubmit，空白查询直接不提交（框架 android.widget.SearchView）
- 〔做法第 2 步〕onQueryTextSubmit 返回 true 表示监听者已处理；返回 false 由 SearchView 自己处理提交（发出关联的搜索 intent）
- 〔做法第 2 步〕Search.onSubmit 在点击搜索图标、搜索按钮或按下软键盘搜索键时触发，回调参数是当前文本；文档和声明都没有写会过滤空文本
- 〔原因 / 做法第 2 步〕设备上 Search 输入框为空时按下回车，onSubmit 照样回调
- 〔适用情境 / 做法第 1 步〕代码调 TextView/EditText.setText 时，已经用 addTextChangedListener 注册的 TextWatcher 在这次调用里同步收到回调，新旧文本相同也回调；调用之后才注册的监听收不到这一次。SearchView.setQuery 改动了文本时同样回调 onQueryTextChange，文本和 SearchView 记着的上一次相同时不回调（刚建好、文本还没变过时记着的是空值，第一次设值即使是空串也回调）
- 〔做法第 1 步〕代码设值时只在值变化时同步回调的控件：CompoundButton.setChecked（CheckBox、Switch、RadioButton、ToggleButton 等）、RadioGroup.check（id 与当前选中相同时直接返回；check(-1) 即 clearCheck 例外，本来没选中也回调一次监听）、SeekBar.setProgress（onProgressChanged 的 fromUser=false）、RatingBar.setRating（fromUser=false）；NumberPicker.setValue 从不回调 OnValueChangeListener
- 〔做法第 1 步〕Spinner.setSelection(position) 只请求重新布局，onItemSelected 不在调用里同步触发，而是到之后的布局时、选中项相对上次通知过的有变化才回调；刚设好适配器的 Spinner 首次布局相对『无选中』也算变化，会回调一次
- 〔做法第 1 步〕Material 的 Slider/RangeSlider 代码调 setValue、setValues 且值有变化时，addOnChangeListener 注册的监听同步回调（fromUser=false）；值相同直接返回
- 〔做法第 1 步〕ArkUI 状态变量第一次初始化不算变化：@Watch 装饰的方法不会被调用（@Monitor 的初始化赋值同样不触发回调），只有之后状态改变时才回调
