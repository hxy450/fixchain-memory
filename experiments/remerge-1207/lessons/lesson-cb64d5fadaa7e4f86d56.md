<!-- lesson-cb64d5fadaa7e4f86d56 · 由 lesson-a58ebfe7a4c55b041b14 那组卡重新归并 · 新建 -->

# 源端按内容定尺寸或装饰不参与测量时，ArkUI 先定内容盒，再让填充层跟随它

## 何时使用

把 wrap_content 根节点、按内容定尺寸的列表行、只绘制的 Compose 修饰符，或跟随兄弟定尺寸的跨轴 match_parent 迁到 ArkUI 时。

## 适用情境

源端由内容或独立兄弟决定某一轴大小，背景、遮罩、描边、填充子项或片段状态根只跟随该轴。目标却在未定尺寸的 Stack、Row、Column、List 行或 Scroll 插槽内写了该轴的 100%，或把不占尺寸的描边直接挂到由内容定尺寸的外壳。

## 例外与边界

- 目标已在同一轴取得明确的父级内容盒，且源端本来填充此盒时，保留正确的百分比。两轴分别判断。
- 遮罩铺满的是定尺寸窗口，弹卡宽来自源对话框窗口规则时，外层取整窗，内卡可按窗口百分比和源内缩计算。
- 半模态 FIT_CONTENT 根的高度由内容决定，内容 Scroll 的拖动和边缘效果按半模态的滚动条件单独接线。

## 原因

百分比按祖先的定尺寸解析，装饰子节点可把视口约束带回由内容定尺寸的盒。直接描边也可能改变无定尺寸外壳的测量，视觉层因而反过来决定占位。

## 做法

1. 沿出错的一轴找源端的定尺者：wrap_content 看哪个内容或兄弟定尺寸，只绘制的渐隐、描边和滑删背景跟随同一内容盒。目标在该轴用 100% 当定尺者，或把只绘制的 border 挂到无定尺寸外壳时，按下列对应分支改写。
2. 嵌入 Scroll 的子组件在该轴按内容取尺寸时，移除根和加载、空、错、列表各态用于填满视口的百分比及父高权重，让各态自然排到后续区块之前。宿主必须给槽位定尺时，按源端对应状态的实际测量写入。
3. 头部、行或格子的源尺寸可以直接算出时，把该尺寸写在行或背景承载层，再令填充层跟随已确定的轴。头部有工具栏占位及定高内容块就相加，适配器格子没有固定高就按原测量算，不凭列宽设方形。
4. 装饰只需铺在内容后面时，将底色画在容器自身。自定义侧滑行把百分比背景子节点移出 Stack，挂到行容器的 background(builder)，拖动仍由前景处理。需要持续变化且背景构建内容不能随状态更新时，按实测盒绘制独立背景层。
5. 装饰要叠在内容前面且不改占位时，从独立内容盒的 onSizeChange 取得宽高，低于 API 12 用 onAreaChange。以数值给覆盖层定尺，渐隐层用定宽的 Row 或定高的 Column 加 Blank 分置首尾，纯描边层贴同一内容盒边界。给装饰层和各命中节点设 HitTestMode.None，盒未量得时先只显示内容。
6. 选中指示器在交叉轴已定高的横向 Scroll 里贴文本块，且允许边线属于该块的盒时，把相同宽度的 border 常驻在文本块，未选中只换透明色。内外两段水平留白分别留给单元格和文本。源端描边严格不改占位时沿用实测覆盖层。
7. 源水平 LinearLayout 的行高由兄弟决定且子项 height=match_parent 时，在目标 Row 给该子项 alignSelf(ItemAlign.Stretch) 并去掉百分比高。源竖向 LinearLayout 或 wrap_content PopupWindow 的宽由独立兄弟决定时，取独立内容的最大外宽加父级水平内距，再把扣除自身 margin 的内容宽用于填充子项。

## 可选检查

- 批量改共享组件或多个宿主时，用脚本列出命中子树的百分比尺寸及无定尺寸外壳的 border，只核报告行的同轴定尺者。上机比较内容盒、包装盒和后续行的边界，装饰覆盖处试滚动和点击。

来源支持：13 张卡 · 已知 8 次迁移（部分未记录） · 已知 7 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 例外与边界 / 原因 / 做法第 1 步 / 做法第 2 步 / 做法第 3 步〕ArkUI 通用尺寸的 width(value: Length): T 与 height(value: Length): T 自 API 7 提供，数值单位为 vp，百分比参照本轴最近设有确定尺寸的祖先。
- 〔原因 / 做法第 1 步 / 做法第 2 步〕Scroll 的内容 Column 未定高且嵌入组件的根和状态容器使用 height('100%') 时，短空态可占去接近视口的高度并把后续兄弟挤出首屏。
- 〔原因 / 做法第 1 步 / 做法第 3 步 / 做法第 4 步〕由内容定高的 ListItem 内部若把背景写成 Stack 的百分比宽高子节点，背景和行会按视口约束被测高，实测只剩首行可见。
- 〔原因 / 做法第 1 步 / 做法第 3 步〕折叠头部的背景与遮罩在未定高 ListItem 中设 height('100%') 时，首项可占满 List 视口。
- 〔原因 / 做法第 1 步 / 做法第 3 步〕折叠头部位于 Scroll 的未定高 Column 且背景设 height('100%') 时，背景会占据视口高并遮掩短内容时的默认对齐效果。
- 〔例外与边界 / 做法第 2 步〕bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T 自 API 10 提供，SheetSize.FIT_CONTENT 自 API 11 可用，弹层依据 builder 根节点求高，根节点百分比高度与壳高度会循环依赖。
- 〔例外与边界〕在 HarmonyOS 6.1.0 的底部 FIT_CONTENT 弹层内，内容超过壳上限时，部分纵向 Scroll 缺省 None 不响应拖动，显式 Spring 且 alwaysEnabled 为 false 的同类配置可拖至末项。
- 〔例外与边界〕在平台 Material 的普通竖屏配置下，未覆写窗口样式且内容较短的框架偏好单选弹窗，实测面板相对窗口宽为 95% 后扣除两侧各 16dp。
- 〔做法第 3 步 / 做法第 4 步〕CommonMethod.background(content: CustomBuilder | ResourceColor, options?: BackgroundOptions): T 自 API 10 支持构建自定义背景，自定义背景由宿主承载、存在渲染延迟且不响应事件，文档注明其不会随 CustomBuilder 内容变化同步更新。
- 〔做法第 4 步〕CommonMethod.backgroundColor 可将颜色绘制在节点本身，单纯设置底色时无需单独创建子节点。
- 〔原因 / 做法第 1 步 / 做法第 5 步〕只绘制渐隐的包装 Stack 没有明确高度且遮罩条使用百分比时，遮罩条可以把行撑到远高于内容，试用带百分比的 overlay 时遮罩高度偏离宿主且横滑被挡。
- 〔原因 / 做法第 1 步 / 做法第 5 步 / 做法第 6 步〕由子节点定宽的 ArkUI Stack 启用占宽的 border 时，外盒可比内容盒宽两侧边线之和，固定为同一宽度的兄弟不受这次描边增宽约束。
- 〔做法第 5 步〕CommonMethod.onSizeChange(event: SizeChangeCallback): T 自 API 12 接收 (oldValue: SizeOptions, newValue: SizeOptions) => void，自 API 8 的 onAreaChange(event: (oldValue: Area, newValue: Area) => void): T 也可取得新区域的实际宽高。
- 〔做法第 5 步〕CommonMethod.hitTestBehavior(value: HitTestMode): T 自 API 9 可用，HitTestMode.None 令当前节点自身退出触摸测试，仍允许子节点、兄弟和祖先参加触摸测试。
- 〔做法第 5 步 / 做法第 6 步〕横向 Scroll 的高度未由数值限定、选中指示器在 Stack 内使用百分比时，视口与选中格可以一起被撑高，显式定高且在同一文本块用等宽透明或有色 border 时，两态共享同一盒尺寸。
- 〔做法第 7 步〕父 LinearLayout 的交叉轴不是 EXACTLY 时，交叉轴为 MATCH_PARENT 的子项在可用的非填充兄弟决定交叉轴尺寸的情形下不贡献该轴的最终最大值，父尺寸确定后 forceUniformWidth 或 forceUniformHeight 按确定的内容轴重测这些子项。
- 〔做法第 7 步〕CommonMethod.alignSelf(value: ItemAlign): T 自 API 7 可用，Row 或 Column 子节点设 ItemAlign.Stretch 时撑满父容器交叉轴的可用内容区域，alignSelf 优先于父级 alignItems。
- 〔做法第 7 步〕wrap_content 的竖向 LinearLayout 弹窗内，独立定宽的内容与两侧内距决定窗口宽度时，较长的 match_parent 滑杆按这个内容宽摆放。
- 〔做法第 1 步 / 做法第 7 步〕行高由内容决定的 ArkUI List 中，行内填充条与拖拽图使用 height('100%') 时，首行可占据整屏高度。
