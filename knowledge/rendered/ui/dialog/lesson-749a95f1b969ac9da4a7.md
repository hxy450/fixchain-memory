# 源端是 ExposedDropdownMenu 或联想输入下拉时，用 bindPopup 画同宽无箭头列表，不套默认系统菜单

## 何时使用

界面实现阶段，为 Material 下拉选择框或联想输入下拉确定 ArkUI 弹出容器、宽度、外观与条目内容时

## 适用情境

源端用 TextInputLayout.ExposedDropdownMenu 或 MaterialAutoCompleteTextView，配自定义行布局或 ArrayAdapter，行内可能有 ?attr 着色图标；目标准备用 bindMenu(MenuElement[])，或不设箭头与宽度的 bindPopup。

## 原因

系统菜单和默认气泡的箭头、宽度、底色与行距跟库下拉不同，MenuElement 的图标只收资源、不能在使用处指定填充色。自定义适配器的过滤字段只决定匹配哪些项，不决定条目显示什么。

## 做法

1. 用 bindPopup 自绘列表并显式写 enableArrow:false（默认带箭头）、width 取锚点输入框实测宽、targetSpace:0、mask:false；popupColor、圆角按源弹层外观显式写（CustomPopupOptions 默认值为透明加模糊、圆角 20vp），写 popupColor 的同时写 backgroundBlurStyle: BlurStyle.NONE 去掉模糊填充；锚点组件底部含辅助或错误行占位时用 offset 抵掉。
2. 条目按源行布局画：ArrayAdapter<对象> 没有重写 getView 时显示对象的 toString()；行内 ?attr 着色图标在 Image 上写 fillColor。
3. 下拉选择框展开时画聚焦描边并翻转末端箭头，行高对照原版。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 平台资源 android-36；material 1.5.0、1.14.0；appcompat 1.7.0、1.8.0（起点另查 material 1.6.0 源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕AutoCompleteTextView 的 android:completionThreshold 平台默认样式为 2（应用样式、布局和代码都没另设时，键入到 2 个字符才自动弹建议）；套在 endIconMode 为 dropdown_menu 的 TextInputLayout（ExposedDropdownMenu 样式）里时，material 在接上输入框时调 setThreshold(0)（框架按 1 处理），布局里写的值也被盖掉、之后代码再设的以代码为准，并且点输入框或末端箭头由库直接调 showDropDown 弹出。
- 〔原因 / 做法第 2 步〕应用没有重写 getView 时，ArrayAdapter 对每个数据对象调 Object.toString() 并把结果放进 TextView；要显示别的内容靠重写 getView。
- 〔原因 / 做法第 2 步〕点选下拉项后回填输入框的文字，由 AutoCompleteTextView.convertSelectionToString 从所选对象转出（受保护方法，子类可改写）；过滤器基类 Filter.convertResultToString 的默认实现是：null 返回空串，其他对象返回它的默认字符串表示。
- 〔做法第 1 步〕AutoCompleteTextView 下拉层默认 dropDownWidth 为 wrap_content，即按锚点视图的宽度；没设 dropDownAnchor 时锚点就是输入框本身，不含 TextInputLayout 框下的辅助/错误行。
- 〔做法第 1 步〕MaterialComponents / Material3 的 ExposedDropdownMenu 下拉层与输入框的纵向偏移 dropDownVerticalOffset 为 mtrl_exposed_dropdown_menu_popup_vertical_offset：material 1.5.0（API 21 起）和 1.14.0 都是 1dp。
- 〔做法第 1 步〕material 1.5.0 的描边 ExposedDropdownMenu 弹层：表面色（深色主题带抬升叠色）、四角圆角 4dp、上下内边距 8dp、阴影高度 8dp。
- 〔做法第 1 步〕material 1.14.0：Material3 的描边 ExposedDropdownMenu 弹层底色 dropDownBackgroundTint 取 ?attr/colorSurfaceContainer、popupElevation 3dp；MaterialComponents 主题下 popupElevation 为 8dp；圆角 4dp、上下内边距 8dp 与 1.5.0 相同。应用另设时以应用的为准。
- 〔做法第 1 步〕material 1.14.0 基线主题的 colorSurfaceContainer：Theme.Material3.Light 为 #FFF3EDF7，Theme.Material3.Dark 为 #FF211F26；应用主题另设或启用动态取色时以实际主题为准，目标侧用随深浅色切换的资源承载。
- 〔做法第 1 步〕接口：bindPopup(show: boolean, popup: PopupOptions | CustomPopupOptions)，CustomPopupOptions.builder: CustomBuilder 必填；enableArrow 默认 true；placement 默认 Placement.Bottom；width（API 11 起，单位 vp）没设时按内容自适应；offset 为 {x, y}（vp，默认 0）。
- 〔做法第 1 步〕CustomPopupOptions.targetSpace（气泡与宿主间距）默认 8vp。
- 〔做法第 1 步〕CustomPopupOptions.mask 默认 true，即有一层透明遮罩；false 为没有遮罩层；传 { color } 为带色遮罩。
- 〔做法第 1 步〕CustomPopupOptions.popupColor 自 API 11 起默认透明色加 BlurStyle.COMPONENT_ULTRA_THICK 模糊填充，要去掉模糊须设 backgroundBlurStyle: BlurStyle.NONE；radius 默认 20vp；shadow 默认 ShadowStyle.OUTER_DEFAULT_MD。
- 〔做法第 1 步〕autoCancel 默认 true，页面有操作时气泡自动关闭，关闭状态经 onStateChange(event.isVisible) 回调；focusable 默认 false，气泡弹出不抢焦点。
- 〔做法第 1 步〕气泡最大高度为窗口高度减上下安全区再减 80vp；placement 处放不下时自动调整位置，默认 avoidTarget（API 20 起）为 AvoidanceMode.COVER_TARGET，空间不足时盖住宿主组件，AVOID_AROUND_TARGET 则压缩气泡（内容需配 Scroll）。
- 〔做法第 1 步〕CustomPopupOptions.keyboardAvoidMode（API 15 起）默认 KeyboardAvoidMode.NONE，气泡不避让软键盘；KeyboardAvoidMode.DEFAULT 为避让并在到达极限高度后压缩。
- 〔做法第 1 步〕组件尺寸可用 onSizeChange((oldValue: SizeOptions, newValue: SizeOptions) => void) 取得，布局使尺寸变化时回调。
- 〔做法第 1 步〕在设备上，含 builder 的 CustomPopupOptions 放进组件私有方法里返回再交给 bindPopup 时，出现过运行时 TypeError（Cannot read property observeComponentCreation2 of undefined）；options 字面量直接写在 bindPopup 调用处时正常（builder 的引用写法卡里没记录）。
- 〔原因〕bindMenu 接收 Array<MenuElement> 或 CustomBuilder；MenuElement 字段是 value、icon?: ResourceStr、symbolIcon?: SymbolGlyphModifier、enabled、action，没有图标填充色字段；设了 symbolIcon 时 icon 不显示。
- 〔原因〕在设备上（深色主题），bindMenu(Array<MenuElement>) 不另设样式时是系统样式菜单：灰色大圆角、项间有分隔线，行距明显大于原版的 Material 下拉层；黑色底稿的 SVG 图标按黑色显示，几乎看不见。
- 〔做法第 2 步〕Image.fillColor(value: ResourceColor) 只对 SVG 图源生效，替换图中可绘制元素的填充色；PNG 图源要换色用 colorFilter。
- 〔做法第 3 步〕Material 的 ExposedDropdownMenu 文本框样式自带 endIconMode=dropdown_menu 末端箭头：弹层收起时朝下，展开时朝上。
- 〔做法第 3 步〕应用没另设 boxStrokeWidth、boxStrokeWidthFocused、boxStrokeColor 时，描边框聚焦描边宽 2dp、取 ?attr/colorPrimary，未聚焦 1dp。colorPrimary 是主题色：基线主题浅色 / 深色在 Material3 为 #6750A4 / #D0BCFF，MaterialComponents 为 #6200EE / #BA86FC；应用主题另设时以应用的为准，目标侧用随深浅色切换的主题色资源承载。
- 〔做法第 3 步〕库自带的下拉条目布局（material 1.6.0 起，用 setSimpleItems 或 app:simpleItems 时）：左右内边距 16dp、上下 13dp、单行省略，字样 textAppearanceSubtitle1（MaterialComponents）或 textAppearanceBodyLarge（Material3），行高随内容；自定义行布局的行高由该布局自己决定。
