# 对话框请求 EditText 首焦或预填时，分开初始焦点、软键盘和光标

ID：`lesson-794a579f2ffc6b6c874f` · 版本：4

[本主题](index.md)

## 何时使用

源 Activity 有 EditText、未设置 windowSoftInputMode 的 state 半段，也未显式指定初始焦点或显示输入法。输入框前只有可能为空的列表等候选项。规格写默认弹出，或目标在数据未决、窗口未激活时就请求 TextInput 焦点。 源对话框首显停在非编辑候选，目标映射后自动给 TextInput 焦点、弹出键盘或提前触发错误气泡时也适用。 源 setView 中有 requestFocus 或只有一个可获焦 EditText，目标规格把首焦写成自动弹键盘，或 openCustomDialog 预填后停在文本尾、默认焦点未兑现时也命中。

## 适用情境

用于首屏 Stage NavDestination 以及 setView 对应的同窗自定义弹层。分别落实首焦字段、打开和点按时的 IME、键盘避让与预填光标。

## 例外与边界

- 源显式指定焦点、已有可恢复焦点或设 IME state 时按其实际分支。源列表在触摸模式不可获焦、显式声明空视图、过滤模式或有其它更先获焦项时，按当前有效焦点顺序得出结果。已有等效焦点与键盘行为时沿用。
- 源显式移动光标、选区、保留编辑状态或有自己的滚动恢复时，按该路径保留。仅以实际的 setView 普通弹窗现象定无 IME 分支；EditTextPreference 等实际请求输入法的入口按独立请求处理。

## 原因

首焦由窗口和候选节点决定，IME 可见由独立的输入法规则决定，首填位置又取决于选区与光标。把三者合为“打开即编辑”会错弹键盘、漏焦或在末尾输入。

## 做法

1. 规格从首批数据已装入的 Android 显示树推导默认焦点，按可见、可聚焦、触摸模式、指定焦点及后代顺序分支。先出现的 ListView 有记录、可获焦且源选择了它时，让该列表获焦。当列表为空且因 AdapterView 缺省不可获焦、EditText 成为首个候选时，让输入框获焦。 弹窗首显按实际源窗口、首焦候选及窗内顺序登记，若源首显焦点落在非编辑节点，保留该初始分支。 setView 的布局 requestFocus 或唯一可获焦编辑框指明候选时，把该字段写入首焦契约，另列打开时 IME 和预填起点。
2. 单独写 IME 状态和避让。stateUnspecified 下，前进到窗口且焦点是编辑器、源已满足自动弹出条件时安排自动弹键盘，例如有效 adjustResize 或足够大的屏幕。有可见且已登记的滚动容器使 adjustUnspecified 选择 adjustResize 时，目标承载页设 KeyboardAvoidMode.RESIZE。其余依实际 adjust 路径。无编辑焦点时保留不自动弹出的分支，验收分别记录焦点和可见键盘。 手机普通对话框实际为 stateUnspecified＋adjustPan、没有显式 IME 请求且参照机反复打开只获焦时，规格写“打开获焦，点按弹键盘”。实际有 showSoftInput、窗口 stateVisible／stateAlwaysVisible 或偏好组件自己的输入法请求时按有效窗口与编辑状态填写；未能确定时在源窗核 dumpsys input_method 的 show 请求和实际可见性。
3. 在 Stage API 12 起，首批数据和节点均就绪后，用承载页 FocusController.requestFocus(id) 落实对应候选。输入框初始获焦时按源 IME 分支设置 enableKeyboardOnFocus(true 或 false)，再用承载 Window 的 isFocused() 门控该次请求，尚未获焦时等 windowEvent 的 WINDOW_ACTIVE。
4. 把初始请求限于本次页面创建。可获取窗口后注册回调并检查当前获焦状态，避免错过先到的激活。执行一次或该页失效时以原回调注销。普通子页返回若源沿用焦点，不重跑首屏流程。
5. 源弹窗等待用户点击才进入输入框时，在实际弹层内选与源等效且可获焦的非编辑候选，API 9 起可用 focusable(true).defaultFocus(true)，把初始焦点交给该候选。用户进入编辑框以后按原焦点和编辑动作工作。
6. 同窗 openCustomDialog 内指定输入框 ID 和初始焦点。源只需获焦时，Stage API 10 起给 TextInput/TextArea 设 enableKeyboardOnFocus(false)，覆盖可能被程序选中的输入框，保留点按；源要求程序获焦即拉键盘时设 true。
7. API 12 起的同窗 openCustomDialog 若仅 defaultFocus 未让节点获焦，由实际宿主在本次打开 Promise 完成、目标已上树可聚焦时，用同一 UIContext.getFocusController().requestFocus(id) 补一次。弹层关闭或已获焦时结束该次请求。
8. 源新建编辑框预填后实得光标 0、长文本从首行显示时，给 TextInput 或 TextArea 绑定对应 controller，首次 onFocus 用 caretPosition(0)，每次新开独立记录，后续输入与再获焦沿正常选区。

## 可选检查

- 核首批数据为空、有记录两种创建路径及未重建的子页返回，分别断言当前控件焦点和键盘显示。
- 连开弹层数次，逐次看哪一框获焦、软键盘是否可见及预填首行；再点按输入并检查插入位置和关闭路径。

来源支持：4 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

## 来源（按需复核）

- [case-1446bd8a3fc8a14b0a94](../../../store/cases/case-1446bd8a3fc8a14b0a94/fb6e49bb5629713c24983914208eda2fefbcb3374a3527d8ea29e518d7f15e63.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`fb6e49bb5629713c24983914208eda2fefbcb3374a3527d8ea29e518d7f15e63`
- [case-1b03af761b99c891e236](../../../store/cases/case-1b03af761b99c891e236/d25c19688c8b9de99ca7f74859821e8e30e81052b97268686628491ed8614154.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d25c19688c8b9de99ca7f74859821e8e30e81052b97268686628491ed8614154`
- [case-9174c62c22f8d979372e](../../../store/cases/case-9174c62c22f8d979372e/eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa.json) · 结论：diagnosis, recommendation:2
  卡片版本：`eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa`
- [case-9d195db79dc4cccc7d1a](../../../store/cases/case-9d195db79dc4cccc7d1a/3ef58b6e05f43ead616304c92324166e074aa81e33e4c6ecad7b4910b60126e9.json) · 结论：diagnosis
  卡片版本：`3ef58b6e05f43ead616304c92324166e074aa81e33e4c6ecad7b4910b60126e9`
