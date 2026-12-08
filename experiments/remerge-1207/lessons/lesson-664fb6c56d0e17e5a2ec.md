<!-- lesson-664fb6c56d0e17e5a2ec · 由 lesson-0e1c846868f2683cc280 那组卡重新归并 · 新建 -->

# BottomSheetDialog 只展开状态且容器随内容时，用 FIT_CONTENT 并逐宿主还原关闭键、把手与外观

## 何时使用

规格、转换器或宿主把 Material BottomSheetDialog(Fragment) 迁成 bindSheet，目标却按辅助方法名定为全高、多档、给内容根写满高，或沿用另一宿主的缺省外壳时。

## 适用情境

源对话框的 onShow 可能只回填原布局参数并设置 STATE_EXPANDED，也可能保留库默认状态且内容本就装得下。内容根的 match_parent 可能仍受外层 wrap_content 约束，真实高度还由父容器、behavior 和内容共同决定。

## 例外与边界

- 源显式给容器改高、内容超过未修改的 collapsed 档、或可在两个实际不同的停留高度切换时，按实测的初始档及可达档位还原。单有 skipCollapsed 或只改 peekHeight 不等于全高。
- 源布局、主题或代码确实加了关闭按钮、拖拽把手、定制遮罩或底色时，保留其可见行为。控件由内容自绘时避免与宿主系统控件重叠。

## 原因

展开状态定义位置，不替布局测量内容高度。ArkUI 的底部面板在 detents 生效时会覆盖 height，宿主未写 showClose 还会显示源标准外壳没有的关闭图标。

## 做法

1. 只 setState(STATE_EXPANDED) 或根本未改 state/peek 且源全部内容可见、外层为 wrap_content 时，把它写成随内容展开的底部面板，bindSheet 使用 preferType: SheetType.BOTTOM、height: SheetSize.FIT_CONTENT，并移除人为加上的 MEDIUM/LARGE detents。
2. 内容根 Scroll 或 Column 按内容测量。源 match_parent 若包在 wrap_content 的 sheet 容器中仍按随内容处理，删掉 builder 根的 height('100%')，内容超过面板可用高度时保留内部滚动。
3. 源明确改高度或提供多个不同的停留高度时，按生效 LayoutParams、peekHeight、可达的 behavior 状态和参照机高度换算。只有一个实际定高用 height，多档用 detents，首档放源初始高度，源 skipCollapsed 的退出行为单独还原。
4. 源标准面板没有关闭键与把手时，每个宿主显式设 showClose: false、dragBar: false，内容组件的注释样例和同一项目的宿主都贯彻相同选项，批量时用脚本只列出漏项。
5. 宿主的 backgroundColor 与 maskColor 取源 sheet 的生效样式和 Dialog 遮罩并写成随主题的资源。Material3 1.11.0–1.14.0 的未覆写面板底色取 colorSurfaceContainerLow，浅色 #FFF7F2FA、深色 #FF1D1B20。样式不同或应用有覆写时按对应主题资源取值。
6. 贴屏底的目标 sheet 自身未留导航空间、而源使用库 inset 或由窗口让位时，将实测导航距加在 sheet 根的设计 padding 内，从宿主传 vp，保持 sheet 自己的底边背景。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 com.google.android.material:material 1.0.0、1.4.0、1.5.0、1.6.1–1.14.0 的所列正式版本（Google Maven），1.4.0、1.12.0、1.14.0 源码。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、2 步〕Material 1.0.0 与 1.14.0 包内 BottomSheetDialog 的 design_bottom_sheet_dialog.xml 把承载内容的 design_bottom_sheet 设为 wrap_content；标准布局不包含关闭图标或拖拽把手，应用另设内容或布局时由该设置决定。
- 〔原因 / 做法第 1、3 步〕Material 1.4.0、1.12.0 和 1.14.0 的 BottomSheetBehavior 在 fitToContents 默认开启且未覆写时计算 fitToContentsOffset = max(0, parentHeight - childHeight)，STATE_EXPANDED 取该 offset；collapsed 的可见高度受 peek 高度约束，auto peek 也可能只显示部分内容，skipCollapsed 参与允许隐藏时的状态选择。
- 〔做法第 1、2 步〕CommonMethod.bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T 自 API 10 起绑定半模态显示，API 11 起 SheetSize.FIT_CONTENT 以 builder 根节点测量内容高度，不能与根节点百分比高度相互依赖；底部面板的 SheetType.BOTTOM 自 API 11 起可选。
- 〔例外与边界 / 做法第 1、3 步〕SheetOptions.height?: SheetSize | Length 表示单一高度、未设时为 LARGE；API 11 起底部半模态设 detents 后以首档为初始高度并忽略 height；底部横屏从 API 12 起支持 detents，从 API 14 起按距状态栏或屏幕顶部 8vp 限制最大高度。
- 〔原因 / 做法第 4 步〕SheetOptions.showClose?: boolean | Resource 自 API 11 起控制半模态关闭图标，未设时为 true，全屏模态样式该项无效；dragBar?: boolean 的缺省选项为 true，底部面板实际有生效的多个不同 detents 才默认显示把手，显式 false 时隐藏。
- 〔做法第 5 步〕SheetOptions 继承 BindOptions.backgroundColor?: ResourceColor，缺省 Color.White，面板材质配置可能覆盖背板颜色；maskColor?: ResourceColor 未设默认使用系统遮罩资源，enableOutsideInteractive=true 时不显示蒙层且下层可交互。
- 〔做法第 5 步〕Material3 的 Widget.Material3.BottomSheet.Modal 继承 Widget.Material3.BottomSheet，未覆写 backgroundTint 且使用库浅深色板时，Material 1.11.0 至 1.14.0 经宏 m3_comp_sheet_bottom_docked_container_color → colorSurfaceContainerLow → neutral96/neutral10，浅 #FFF7F2FA、深 #FF1D1B20；1.8.0、1.9.0、1.10.0 的同一宏引用 colorSurface，主题覆写及动态配色按生效色板。
- 〔做法第 5 步〕Material 1.12.0 和 1.14.0 的 Base.V14.Theme.Material3.Light 与 Dark 缺省 android:backgroundDimAmount 引用 m3_comp_scrim_container_opacity = 0.32；仅在 Dialog 的生效主题继承该值且窗口启用 dim behind 时影响背景 dim，应用可通过主题或窗口属性覆盖。
- 〔做法第 6 步〕Material3 1.5.0 的 Base.V14.ThemeOverlay.Material3.BottomSheetDialog 设置 paddingBottomSystemWindowInsets=true，已核的 1.6.1 至 1.14.0 正式版本由 Widget.Material3.BottomSheet 提供；BottomSheetBehavior 开启该项且收到系统栏 inset 时会加在容器原有底部 padding 上。
