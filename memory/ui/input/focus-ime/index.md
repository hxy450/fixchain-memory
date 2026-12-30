# ui/input/focus-ime

输入焦点与软键盘：首屏输入框按平台缺省获焦的时机（窗口获焦后再 requestFocus），对话框里 EditText 的焦点、软键盘与预填光标，会被子页覆盖再返回的页面里获焦来源的判别，只收键盘不清焦点的 IME 接口选择（hideTextInput 与需系统权限的接口）

[上一级](../index.md)

## 本级经验

- [会被子页覆盖再返回的页面里，TextInput 的获焦回调先判别是否由用户触摸引起再写业务状态](lesson-4c476a62732697c56c22.lesson.md)
  - 时机：界面实现阶段，把 TextInput 的焦点回调接到页面业务状态，且页面常驻 NavBar 或保活容器、会被 pushPath 覆盖，源端返回后该输入框不应处于聚焦状态时
  - 情境：页面用 focused 之类的业务字段决定显示分支（如建议列表与分类）；从子页系统返回后，框架可能把焦点交还该 TextInput。
  - 例外：源端返回后本来就保留输入框焦点（状态用 rememberSaveable 一类可保存的方式保存，或返回时会重新聚焦并弹出键盘）的，照源端保留，不加本条的判别；用户用外接键盘或方向键走焦到输入框时没有 touch-down，这也是用户操作；目标需要支持按键走焦的，判别时把按键走焦一并算作用户来源，不能只认触摸
- [占位搜索框接力到搜索页：不在 onChange 里换页，占位框 enableKeyboardOnFocus(false)，聚焦即打开搜索页接管键盘](lesson-817186b67ccd18727a33.lesson.md)
  - 时机：界面实现阶段，移植列表页常驻搜索框“一输入就进入独立搜索页”的交互、决定由哪个输入框接收键盘时
  - 情境：源端多个列表页共用的搜索框在 doAfterTextChanged 收到首个非空字符时清空自身、把文字写入共享关键词并导航到搜索页，再由搜索页 EditText requestFocus/showKeyboard 接管；目标搜索页是另一个随页面切换出现、自动聚焦的 TextInput。
- [只收键盘不清焦点用 hideTextInput：show/hideSoftKeyboard 需系统权限，stopInputSession 会让输入框失焦](lesson-edae4e2795ec169255bb.lesson.md)
  - 时机：界面与服务实现阶段，把 InputMethodManager 的显示、隐藏软键盘调用迁到 IMEKit 或 ArkUI 输入组件时
  - 情境：源端用 InputMethodManager.hideSoftInputFromWindow 只收键盘、焦点仍留在输入框，或用 showSoftInput 弹键盘；规格写“inputMethodController，具体方法实现期核实”；目标是三方应用，调用方可能依赖输入框的焦点态。
  - 例外：源端收键盘时同时 clearFocus：此时结束编辑并失焦正是源端语义
- [对话框里的 EditText 把焦点、软键盘与预填光标分三项迁移：只获焦不弹键盘时 TextInput/TextArea 设 enableKeyboardOnFocus(false)，setText 预填后光标置于开头](lesson-b8d75f1de6a5d144f6fc.lesson.md)
  - 时机：规格提取阶段为源端对话框内 EditText 写打开时的焦点、软键盘与预填光标契约时；弹层内容组件实现与宿主接线阶段落实这些初始状态时
  - 情境：源端 AlertDialog/DialogFragment 用 setView 承载 EditText，靠布局 &lt;requestFocus/&gt; 或首个可获焦视图获焦，onCreateDialog 里 setText 预填；源码与 manifest 都没有 showSoftInput、setSoftInputMode 或 windowSoftInputMode。目标以 openCustomDialog 承载 TextInput/TextArea 内容组件，用 defaultFocus 或宿主 requestFocus 获焦。
  - 例外：源码显式请求输入法（showSoftInput，setSoftInputMode 为 STATE_VISIBLE/ALWAYS_VISIBLE，或 DialogPreference/EditTextPreference 打开时请求输入法）：按源端打开即弹键盘；光标在开头只是 setText 后没有另设选区时的默认：源码在 setText 之后自己调了 setSelection（如放到末尾或全选）或换了 movementMethod 的，按源码的选区实现，不一律 caretPosition(0)
- [插入行后聚焦新行：焦点目标落在尚未创建的行组件上时，在该行编辑器就绪回调里应用，不只靠 @Monitor](lesson-4c12eaff7cee2d6d2c83.lesson.md)
  - 时机：界面实现阶段，把源端“插入列表项后延后聚焦新行”转换为目标端按状态驱动的聚焦逻辑时
  - 情境：源端新增列表项后用 RecyclerView.post 等新 ViewHolder 出现再 focusEditText；目标用共享状态（焦点行位置）标记焦点目标，逐行组件的 @Monitor 按组件 id 调 requestFocus，行内编辑器（如 RichEditor）在 onReady 之后才可操作。
- [源端依赖焦点显隐的尾部按钮在收起键盘后仍可见时，不绑到 ArkUI 的 onFocus/onBlur 状态](lesson-099b11d43f955d63f995.lesson.md)
  - 时机：界面实现或复核修复阶段，把源端依赖输入框焦点的显隐条件（清除按钮、尾部图标）写成 ArkUI 状态时
  - 情境：源输入框由 TextInputLayout 的 endIconMode=clear_text（material 1.4.0 起有焦点且有文字才显示；1.2.0、1.3.0 只在焦点变化时要求焦点，改文字时有文字就显示；1.1.0 只看有没有文字，与焦点无关）或 hasFocus() 条件控制尾部元素；目标用 TextInput 加自绘按钮，准备按 onFocus/onBlur 记录的焦点决定显隐。
- [自定义弹窗打开前软键盘已收起时先 clearFocus，否则关闭后焦点归还输入框会重新弹出键盘](lesson-1ab8f5526cbe85ad4a60.lesson.md)
  - 时机：界面实现阶段，编写用 openCustomDialog 打开弹窗的公共宿主或封装、决定打开前如何处置页面焦点时
  - 情境：源端用 AlertDialog 一类对话框，页面有输入框，用户收起键盘（输入框仍持焦点）后点按打开对话框；目标以 openCustomDialog（经 uiContext.getPromptAction() 调用）承载，TextInput 保持 enableKeyboardOnFocus 缺省值。
  - 例外：源端关闭对话框后本来就要弹出键盘
- [进页即聚焦的输入框在 if/ForEach 动态挂载的组件里时，挂载后 requestFocus](lesson-0adc36aee758fa342481.lesson.md)
  - 时机：界面实现阶段，决定源页面“进页即聚焦输入框（并弹键盘）”在 ArkUI 里由什么触发时
  - 情境：源页面由代码对输入框调 requestFocus/showSoftInput（如仅新建态）；目标输入框位于自建路由栈、覆盖层等用 if/ForEach 挂到已显示页面上的自定义组件里，不是随 Page、NavDestination、弹窗这类层级页面首次展示。
  - 例外：输入框随新创建的层级页面（Page、NavDestination、弹窗等）首次展示时，用 defaultFocus 指定默认焦点即可
- [首屏输入框按源端平台缺省获焦时，在窗口获焦后再 requestFocus：冷启动窗口激活晚于首屏查询，提前请求不会拉起输入法](lesson-9d42548ee3c075de3330.lesson.md)
  - 时机：界面实现阶段，为首屏含输入框的页面落实冷启动初始焦点与软键盘时；源端声明隐藏键盘的 stateHidden 类时不拉起输入法
  - 情境：源端靠平台缺省给第一个可获焦的 EditText 焦点并自动弹键盘（源码没有 requestFocus/showSoftInput），获焦条件随数据分支变化（如列表为空时）；目标为 NavDestination 页 + TextInput，ArkUI 不会自动给输入框焦点。前提是源端 Activity 的 windowSoftInputMode 没有声明键盘状态（或为 stateUnspecified），系统才会在窗口获焦时自行决定弹出键盘；声明了 stateHidden 或 stateAlwaysHidden 时源端进入页面不弹键盘，这条的“拉起输入法”不适用，目标仍要给焦点时设 enableKeyboardOnFocus(false)。
