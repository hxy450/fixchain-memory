# 点击事件挂在源端真正持有点击的节点上：源端只绑整栏就挂外层，只绑行内子 View 就只挂该子控件；带文字的 CheckBox/RadioButton 拆成勾选控件加 Text 时整体可点、命中区按源宽度

## 何时使用

界面实现与返修阶段，为由多个子控件拼成的搜索栏、入口条或设置行决定 onClick 挂在哪一层，或清理、重写其中的点击绑定时；把带文字的 CheckBox/RadioButton 拆成 ArkUI 勾选控件加 Text 时

## 适用情境

源布局只在整条容器上绑定点击（如 LinearLayout 的 onClick 或 DataBinding 点击），内部图标、提示文字、“搜索”字样只负责展示；目标用 Row + Image + Text 模拟占位搜索框（不是 TextInput），点击后压栈进入目标页。也包括源端 Java 只对行内某个子 View（如右侧值文本）setOnClickListener，同页其他行绑定整行 layout；目标用 Row 承载这些设置行。也包括带文字的 CheckBox/RadioButton（XML 声明或代码动态创建，宽度来自 wrap_content、match_parent、alignParentLeft 加 toLeftOf 两端锚定或父容器默认 LayoutParams），目标 Checkbox/Radio 不带文字、需另配 Text；为折行给 Text 加 layoutWeight(1) 时连同点击挂在整行上。 也包括子菜单里带标题的可勾选 MenuItem（checkable，点整项切换），目标展开成 Text 加 Checkbox 的 Row，只有 Checkbox 挂了切换。

## 例外与边界

- 删的只是子控件上和外层重复的同一动作：源端子 View 自己另有 setOnClickListener、做的是别的动作（如栏内的清除、语音图标）时，这个子控件的 onClick 保留；源端可点的子 View 先消费点击，目标端父子都挂点击时子组件优先触发，两边一致。

## 原因

给子控件额外挂同一回调会形成重复绑定；返修若按“重复绑定会重复压栈”的推测删掉外层容器的事件，整栏就只剩子控件可点，点中间提示区没有反应。来源中生成期写者正确绑定了整栏，又给“搜索”文字多挂了同一回调；返修者没查源布局也没复现，就删了整栏事件、保留文字事件，用户随即报告搜索框点击没反应。另一应用中返修者读到源端只给手机号行右侧的值文本绑定点击，上下文压缩后摘要只剩“四个点击入口”，重写该行时仍把 onClick 挂在整行 Row 上，后续审计才收窄到值文本。Android 复合按钮的框与文字是一个可点控件，命中区等于它的测量宽度；拆开后文字不挂点击就只剩方框可点，为折行加的 layoutWeight(1) 又会把命中区撑满整行。

## 做法

1. onClick 按源布局里持有点击的节点挂：源端只有外层容器可点时只给外层 Row 绑定，不给文字、图标子控件再挂同一跳转。
2. 清理重复点击时先查源布局的点击持有者和视觉点击区域，保留覆盖整栏的外层事件、删除子控件事件；“重复压栈”一类推测先用日志或设备复现确认再改。
3. 以 Java 中 setOnClickListener 实际绑定的 View 为准：只绑定行内子 TextView 时只给对应 Text 加 onClick，整行 layout 被绑定时才给 Row 加；重写行块时检查 onClick 的挂载位置与注释是否一致。
4. 带文字的勾选控件把框与文字作为一个可点控件：外层容器统一 onClick，内层勾选控件 hitTestBehavior(HitTestMode.None) 避免双触发；命中区按源宽度，wrap_content 只覆盖框和文字，match_parent 或两端锚定才撑到右侧边界，为折行加的 layoutWeight(1) 不同时扩大可点范围。
5. 代码动态创建的复合按钮按父容器默认 LayoutParams 判断宽度：RadioGroup.addView 默认 WRAP_CONTENT，竖向 LinearLayout.addView 默认 MATCH_PARENT 宽；显式 setLayoutParams 以其为准。

## 可选检查

- 改完点搜索栏中间的提示区，确认外层节点 clickable=true，且只进入一次目标页。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码与平台资源；androidx.appcompat:appcompat 1.1.0、1.8.0 的 aar 资源。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓选项菜单和子菜单弹出列表里 checkable 的 MenuItem 显示成一整行（ListMenuItemView：标题加 CheckBox；用 setGroupCheckable(groupId, true, true) 或菜单 XML 的 group android:checkableBehavior="single" 设成互斥组时为 RadioButton）；行里的 CheckBox、RadioButton 布局为 focusable=false、clickable=false、duplicateParentState=true，只显示勾选状态、不单独接收点击，启用的项点这一行任何位置（标题或框）都是选中这一项，停用（enabled=false）的项点了不触发（AppCompat 1.1.0、1.8.0 的 abc_list_menu_item_checkbox、abc_list_menu_item_radio 相同）。选中时 MenuItemImpl.invoke 依次交给 OnMenuItemClickListener、菜单回调（Activity 的 onOptionsItemSelected 等），勾选状态不会自动切换，由回调里的 setChecked 改；不带子菜单、不带可折叠操作视图的项选中后整个菜单随即关闭
- 〔适用情境〕ArkUI Checkbox（API 8 起）没有子组件、自身不带文字：select(value: boolean) 设是否选中，默认 false（API 10 起支持 $$、API 18 起支持 !! 双向绑定）；onChange(callback: (value: boolean) => void) 在选中状态变化时回调，value 为 true 表示已选中；用户点 Checkbox 本身时切换选中并触发 onChange。同一 Row 里放的 Text 是另一个组件，点它不会改 Checkbox 的选中、不触发 onChange。应用没另设 margin 时，Checkbox 四边各有 14px 的默认 margin
- 〔原因 / 做法第 3 步〕View.setOnClickListener 只让被调用的那个 View 变为可点（原本不可点时 setClickable(true)），不改父布局或兄弟 View 的 clickable
- 〔做法第 4 步〕HitTestMode.None：组件自身不响应触摸测试，也不阻塞子节点、兄弟节点和祖先节点的触摸测试，点击落到外层容器
- 〔做法第 4 步〕width / height 传 LayoutPolicy.wrapContent（API 20 起）时，组件大小与子组件（内容）相等，并受父组件内容区大小约束
- 〔做法第 5 步〕应用 addView 没传 LayoutParams、也没另调 setLayoutParams 时，LinearLayout 给子项的默认 LayoutParams：竖向为 MATCH_PARENT 宽、WRAP_CONTENT 高，横向为 WRAP_CONTENT 宽高
- 〔做法第 5 步〕应用 addView 没传 LayoutParams、也没另调 setLayoutParams 时，RadioGroup 给子项的默认 LayoutParams 是 WRAP_CONTENT 宽、WRAP_CONTENT 高（不随方向变）
