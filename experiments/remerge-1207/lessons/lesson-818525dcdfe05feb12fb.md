<!-- lesson-818525dcdfe05feb12fb · 由 lesson-a58ebfe7a4c55b041b14 那组卡重新归并 · 新建 -->

# BottomSheet 源内容只展开到自身高度时，bindSheet 用 FIT_CONTENT 并以宿主落实外壳

## 何时使用

把 Material BottomSheetDialogFragment 或只有展开档且不要求全屏的 Compose ModalBottomSheet 转成 ArkUI 底部 bindSheet 时。

## 适用情境

View 源端根布局随内容定高，setupFullHeight 一类方法原样回填 LayoutParams 并设置 STATE_EXPANDED，或没有改 peek/state 且实际仅展示内容高。Compose 端跳过部分展开后按内容展示。目标变成 LARGE、MEDIUM/LARGE 或 FIT_CONTENT 中带 height('100%') 的内容根。

## 例外与边界

- 源代码或主题实际改变测量高度、peekHeight、fitToContents 或可达状态时，分别按实际高度和状态重建档位。出现某个方法名或属性名本身不足以推出全高或多档。
- 以下滚动实测条件限于 HarmonyOS 6.1.0 底部 FIT_CONTENT。其他档位、源端明确取消越界效果或已有自定义拖动时，分别按源手势与目标实际可达性处理。

## 原因

展开状态表达行为位置，不能替代底部面板的测量规则。弹层要反过来按内容根测高，百分比根会与宿主形成尺寸依赖。内容组件也无法替每个宿主设置系统关闭图标和外壳。

## 做法

1. 以源测量与实际档位作为触发条件：布局为 wrap_content，或内容 match_parent 但取外层已知的内容高，且源仅需完整展示该高度时，在每个宿主写 height: SheetSize.FIT_CONTENT。不要把只设 STATE_EXPANDED、保留原 LayoutParams 的方法翻成 LARGE。传 height 这一支时移除覆盖它的 detents。
2. 在随内容的 builder 中去掉根 Scroll 和内容 Column 的百分比高，同时给需要滚动的内容使用纵向 Scroll。源 Compose 使用默认越界效果、且内容可能超出 FIT_CONTENT 上限时，显式写 .edgeEffect(EdgeEffect.Spring, { alwaysEnabled: false })，使长内容可拖到末项、短内容无额外回弹。
3. 所有承载同一弹层的宿主都用源外壳入参。源无关闭图标和把手时显式写 showClose:false、dragBar:false。底色和遮罩各自用源主题解析后的资源。保留源允许的退出路径。
4. Material3 的 Widget.Material3.BottomSheet 没覆写时，1.10.0 用 colorSurface，已核的 1.11.0 至 1.14.0 正式版用 colorSurfaceContainerLow，并按应用的浅深主题各自解析。源样式启用 paddingBottomSystemWindowInsets 时，将源底部内容避让落实为目标单份 inset，按弹层所处窗口和系统导航方式计算。

## 可选检查

- 改多处宿主时用脚本列出同一内容 builder 的 bindSheet 参数，只复核缺项和档位不相符的调用。设备测试短内容和长内容，横屏或大字号能够拖到最后一个按钮。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Material Components Android 1.10.0–1.14.0 正式版；androidx.compose.material3:material3-android 1.3.2、1.4.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 原因 / 例外与边界 / 做法第 1 步〕Material Components 1.10.0 和 1.14.0 的 BottomSheetDialog 外部承载为 match_parent，design_bottom_sheet 内容容器为 wrap_content。应用未覆写 fitToContents 时按 true 计算，展开偏移为 max(0, parentHeight − childHeight)，底部内容可小于整屏。
- 〔适用情境 / 例外与边界 / 做法第 1 步〕Material BottomSheetBehavior 初始状态为 COLLAPSED。自动 peekHeight 受剩余空间、最小 peek 和 childHeight 限制，源未调用 setState 或 setPeekHeight 也可能有不同的折叠与展开位置。
- 〔适用情境 / 做法第 1 步〕Compose Material3 ModalBottomSheet 的展开锚点由全高减面板高确定并在零处截断，部分展开锚点仅在内容超过半高且 skipPartiallyExpanded=false 时生成。
- 〔原因 / 例外与边界 / 做法第 1 步 / 做法第 2 步〕ArkUI CommonMethod.bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T 自 API 10 提供，SheetSize.FIT_CONTENT 自 API 11 让底部壳按 builder 根测高且根不能依赖百分比高。底部弹层配置 detents 后，独立 height 失效。
- 〔做法第 2 步〕ScrollAttribute.edgeEffect(edgeEffect: EdgeEffect, options?: EdgeEffectOptions): ScrollAttribute 的边缘效果默认 None，从 API 11 可传 { alwaysEnabled: false } 使 Spring 不在内容放得下时触发边缘效果。
- 〔例外与边界 / 做法第 2 步〕HarmonyOS 6.1.0 的底部 FIT_CONTENT 半模态内，纵向 Scroll 内容超过壳上限且边缘效果为默认 None 时实测可能拖不到末项，相同构造配置 Spring 且 alwaysEnabled 为 false 时可拖到末项。
- 〔做法第 3 步〕底部 SheetOptions 的 showClose 自 API 11 默认 true，dragBar 默认 true 但默认只在多个不同的有效 detents 下显示。backgroundColor 和 maskColor 分别控制面板与蒙层，enableOutsideInteractive 为 true 时 maskColor 无效。
- 〔做法第 3 步 / 做法第 4 步〕Material3 BottomSheetDialog 继承的 Widget.Material3.BottomSheet 在未覆写 backgroundTint 时，已核的 1.10.0 默认 backgroundTint 宏为 colorSurface，在 1.11.0、1.12.0、1.13.0、1.14.0 默认宏为 colorSurfaceContainerLow，实际浅深颜色各由该版本的应用主题求值，应用覆写 backgroundTint 时由覆写决定。
- 〔做法第 4 步〕Material3 的 Widget.Material3.BottomSheet 未覆写时，在已核的 1.10.0–1.14.0 正式版中 paddingBottomSystemWindowInsets=true，BottomSheetBehavior 的 inset 回调将系统底部 inset 加到 sheet 的原始下内距。
