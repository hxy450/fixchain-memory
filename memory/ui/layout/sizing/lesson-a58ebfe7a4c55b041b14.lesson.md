# 由内容定尺寸的那一轴（列表行高、wrap_content 头部、FIT_CONTENT 半模态）不写 '100%'：描边背景画在节点自身，行内撑满用空 Row 加 Stretch（竖 Divider 给显式高度）；源端描边不改尺寸时注意 .border() 计入测量（定尺寸遮罩中的居中弹卡不在此列，宽度按源窗口规则）

ID：`lesson-a58ebfe7a4c55b041b14` · 版本：15

[本主题](index.md)

## 何时使用

界面实现与规格映射阶段，翻译用 fillMaxSize()、matchContentSize 贴合内容的选中指示器、描边或背景，为高度由内容决定的行加铺满的背景层（滑删进度背景等），或把 Compose Modifier.border 这类只绘制、不改测量的修饰符落到 ArkUI 容器上时；把 match_parent 高度翻译到 ListItem、列表行组件、折叠头部背景层或 bindSheet 内容根时；转换将被宿主嵌入的子组件（Fragment 转子组件）、确定根节点及各状态视图的高度约束时；为 GridView/ListView 条目补高度、好让子层撑满时

## 适用情境

源端指示器或背景层以 fillMaxSize、matchContentSize 贴合某个由内容定尺寸的格子；目标准备在 Stack/Row 里叠一层 width/height('100%') 的节点来画描边或背景。也包括 ShimmerFrameLayout 一类只绘制、尺寸由内容决定的包裹容器，准备在 Stack 里叠一层百分比高度的扫光或遮罩层。也包括列表行里的 Stack 没有确定高度，准备放一层宽高 100% 的背景子节点；或源 border 画在调用方已定尺寸的盒内侧，目标容器自身不设宽高、尺寸由槽内容决定。也包括源 match_parent 子视图位于 wrap_content 的行、AppBar 或 BottomSheet 容器中，实际随内容或兄弟高度；目标放进 List、ListItem、Scroll 或 FIT_CONTENT 半模态，准备直译为 height('100%')。也包括被宿主嵌入的子组件：源布局根节点与空态容器都是 wrap_content，在宿主 NestedScrollView 的 wrap_content 槽位里按内容取高；目标根 Column 与 loading/empty/error 各分支写 height('100%')，宿主把它放进 Scroll 内未设高度的 Column。 也包括 GridView/ListView 条目由内容定高，目标准备用 width('100%') 加 aspectRatio 或固定 vp 给条目定高，好让子层写 100%。 也包括 wrap_content 宽的 PopupWindow 内容是竖向 LinearLayout：一个定宽子项（如取色器）与若干 match_parent 的滑杆或自定义 View 并列，目标要为弹层与滑杆写出数值宽度。 也包括内容定高的卡片或列表行里 layout_height=0dp 上下约束到父级的竖分隔线、色条；以及原本 width('100%') 的通栏子项被挪成 ListItem 直接子节点时。

## 例外与边界

- 父节点有确定的宽高（显式数值，或已被外层约束定死）时，百分比层按该尺寸解析，可以使用；为满足这一条而给行或格子补的高度取源端该项的实际测量结果，不用 aspectRatio、固定 vp 或 layoutWeight 凑
- 目标写的是 LayoutPolicy.matchParent（不是 '100%'），且父容器设了 LayoutPolicy.wrapContent（API 20 起）时，容器先由其它确定尺寸的子组件撑开、matchParent 子组件再匹配容器，与源端 wrap_content 父级里 match_parent 子项的结果一致，不按本条改写；父容器里没有确定尺寸的子组件时两者都为 0，仍按本条处理
- 页面根 Stack 等定尺寸遮罩里的居中弹窗卡片：父级已定尺寸，宽度按源端窗口规则写（Holo、Material 系与 AppCompat 的 AlertDialog 默认窗口宽 wrap_content，最小宽取当前屏宽的竖屏 95%、横屏 65%（large 屏 80%/55%，xlarge 屏 72%/45%），内容更宽时随内容；可见卡片再减去窗口背景的左右内缩：Material 与 AppCompat 各 16dp，Holo 各 8dp），不适用本条，也不从本条取固定 vp 估值
- 第 4 步把铺满层挪进 .background(builder) 只适用于纯展示的层：自定义背景不响应事件，内容更新也不一定跟着重绘（文档写 API 20 起才支持动态更新）；层要响应点击、手势，或随滑动进度等状态变化时，改用 ListItem.swipeAction，或保留独立节点并按源端测量给显式尺寸

## 原因

ArkUI 的百分比尺寸在由内容定尺寸的父级里会向上取到最近的确定尺寸，把格子撑大（工程迁移陷阱表与设备实测一致）。来源中选中格内的 height('100%') 描边层解析到被撑高的 Tab 行高度，选中格变成约 299×597vp；与横向 Scroll 未定高叠加后，首帧只看得到前两项。列表行里的 100% 背景层同样会按更大的约束铺开，把行撑到整屏高。另一方面，在没有显式宽高的容器上写 .border()，来源 dump 显示描边计入了容器测量，盒子比内容大出描边宽度、后续卡片随之错位；Compose 的 Modifier.border 只在已定尺寸的盒内绘制，不改尺寸。源 match_parent 直译成 height('100%') 时，单行或折叠头部会撑满整个 List 视口，半模态内容根会把 FIT_CONTENT 弹层撑到上限。被嵌子组件根节点的 '100%' 在 Scroll 的无界父链里会解析成视口高度，把首屏后续区块挤出。 为了让 100% 子层有确定父尺寸而用宽高比或经验值给行补高度，行高会与源端测量不符。

## 做法

1. 先按轴判断：只有尺寸由内容决定的那一轴受下述限制；竖向 List 里行的高随内容、宽由 List 给定，通栏子项照写 width('100%')，不换成 alignSelf(ItemAlign.Stretch)（alignSelf 只在 Flex、Column、Row、DynamicLayout、GridRow 里生效，ListItem 的直接子节点上不起作用）。描边、背景直接写在内容节点上（.border()、.backgroundColor()、.borderRadius()），扫光、遮罩等只绘制的装饰层挂在内容节点的 .overlay() 上（层内写 onSizeChange 回读的数值宽高，不写 '100%'；浮层默认挡住它下面内容的触摸操作，纯装饰层在 builder 最外层写 .hitTestBehavior(HitTestMode.Transparent)），不作为 Stack 子节点写百分比高度；描边与内容的间距用 padding 表达；源端描边相对内容有内缩时，把内缩量拆到外层与内容节点的 padding 里。
2. 选中与未选中两态保留同样宽度的描边，未选中用 Color.Transparent，切换时尺寸不变。
3. 写完 grep width('100%') 与 height('100%')，逐处确认父级有确定尺寸。 需要给行或格子补高度时按源端该行的测量取值：源条目在 GridView/ListView 里时，行高＝条目内容按 UNSPECIFIED 测得的高（wrap_content 图片为密度放大后的固有高）加条目 padding，写在 GridItem/ListItem 上；去 Adapter.getView 的 setLayoutParams 与 padding、条目布局 XML 的 layout_height、内含图片的密度目录与像素尺寸里查。
4. 行或卡片的铺满背景改用 .background(builder) 画在容器自身，或用列表项自带的滑动操作（ListItem.swipeAction）。
5. 源端描边只绘制、不改尺寸时，先写明目标盒尺寸由谁决定：能拿到调用方尺寸就把宽高提升到带描边的节点上；尺寸只能由内容决定时，改用按 onSizeChange 回读的数值宽高叠一层 position({ x: 0, y: 0 }) + hitTestBehavior(HitTestMode.None) 的描边层（首帧会缺描边），规格验收写明“描边不改变盒尺寸”。回读尺寸取不含这层的内容节点，或把这层挂到内容节点的 .overlay() 上：叠层是容器子节点而回读的是容器自身时，层把容器撑在上一次的高度，内容变矮后缩不回去，加 position 也不解除。
6. 行内交叉轴撑满（如行首竖条、拖拽柄、上下约束到父级的分隔线随行高）用定宽的空 Row 加 alignSelf(ItemAlign.Stretch) 或明确尺寸；行高只由内容决定（只写 minHeight 也算）时，不给竖 Divider 写 Stretch 或 '100%'（实测把整张卡撑到列表高），分隔线给按行内容高的显式高度；写完核一次实际行高。头部背景或遮罩层按源可见区域给显式高度（如工具栏高加头部块），或把背景画在容器自身。源 LinearLayout（含 wrap_content 的 PopupWindow 内容）在交叉轴（竖向的宽、横向的高）为 wrap_content 时，该轴尺寸只由非 match_parent 子项决定（竖向 LinearLayout 取这些子项的最大宽加各自 margin，match_parent 子项只计 margin，再加父 padding，且不小于 minWidth；子项全是 match_parent 时才取它们测得的最大宽），match_parent 子项随后按该尺寸以 EXACTLY 重测；主轴方向不按此算，match_parent 子项照常计入总长度；需要算出数值（弹层宽、自绘子项的测量宽）时按这个顺序，不让 match_parent 子项的偏好尺寸参与父级定宽，自定义 View 的偏好长度只在 AT_MOST/UNSPECIFIED 下生效（指覆写了 onMeasure、按 resolveSize 一类方式取偏好的 View；没覆写 onMeasure 的 View 走 getDefaultSize，AT_MOST 下直接取父给的上限）。
7. 半模态内容根的 Scroll/Column 不写 height('100%')，由弹层上限约束高度；不写 100% 不等于能滚动：内容 Scroll 还要设非 None 的 edgeEffect，才能在 FIT_CONTENT 弹层里超高后拖动（见 lesson-df1f691759f84ba9e688 第 3 步）。
8. 被嵌子组件按源布局根节点与各状态容器的 layout_height 映射：wrap_content 不写 height('100%')，空态居中用内容高度或 constraintSize 最小高度；宿主向无高度槽位嵌入组件前，读被嵌组件 build() 根与各状态分支的高度修饰，有百分比高度就先改组件或在槽位按源端尺寸给显式高度，再核对首屏后续区块仍可见。

## 可选检查

- 源端描边不改尺寸而有疑问时，用 dumpLayout 核对带描边容器的 bounds 与内容子项一致。
- 行或头部出现整屏高、或弹层被撑到上限时，检索该子树中的 '100%' 高度并确认其父级是否定高

来源支持：19 张卡 · 已知 11 次迁移（部分未记录） · 已知 10 个应用（部分未记录）

## 来源（按需复核）

- [case-17a1b7a8f9035398523a](../../../../store/cases/case-17a1b7a8f9035398523a/7271b56c9f98e3e58f7bd74d366d3850c88f3305fc31cfa6e36b7b887a18a75e.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`7271b56c9f98e3e58f7bd74d366d3850c88f3305fc31cfa6e36b7b887a18a75e`
- [case-1ff61bb8eea97c7cac7f](../../../../store/cases/case-1ff61bb8eea97c7cac7f/082345036ba37e0f3a69254fe6bacb1b48ddf3c53f9de3c606888e83795320a0.json) · 结论：recommendation:2
  卡片版本：`082345036ba37e0f3a69254fe6bacb1b48ddf3c53f9de3c606888e83795320a0`
- [case-2018daf21990f553ec22](../../../../store/cases/case-2018daf21990f553ec22/8c856048838c3437f30759c48f66d5817a4c0106a5e5f4aacb8b5aed7900051c.json) · 结论：diagnosis, recommendation:2
  卡片版本：`8c856048838c3437f30759c48f66d5817a4c0106a5e5f4aacb8b5aed7900051c`
- [case-47b9e1107e4e4ecd40bd](../../../../store/cases/case-47b9e1107e4e4ecd40bd/8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b.json) · 结论：recommendation:1
  卡片版本：`8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b`
- [case-4f627840679361f165a3](../../../../store/cases/case-4f627840679361f165a3/6c8926e5a5739b69cdb1effacb862e15d8a0389ff418cc23782db7fa1e62bea2.json) · 结论：recommendation:1
  卡片版本：`6c8926e5a5739b69cdb1effacb862e15d8a0389ff418cc23782db7fa1e62bea2`
- [case-50d5978491b9ba48b899](../../../../store/cases/case-50d5978491b9ba48b899/95b6489ffb549cc475f5e6a53177baeb9aa15184b871b38ed146e422e6ab876b.json) · 结论：diagnosis, recommendation:4
  卡片版本：`95b6489ffb549cc475f5e6a53177baeb9aa15184b871b38ed146e422e6ab876b`
- [case-5916095777c21ec74389](../../../../store/cases/case-5916095777c21ec74389/2b2c3f38cec985c500d760e993a3c90e8d2907ea5481dcddd98a29d140b0e118.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2b2c3f38cec985c500d760e993a3c90e8d2907ea5481dcddd98a29d140b0e118`
- [case-77c4d0c99ad4a6486b79](../../../../store/cases/case-77c4d0c99ad4a6486b79/b1e9b5a915ffae3e8b303268d68d21fd43a052b46c49f95dc3bbd6c3369db03e.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b1e9b5a915ffae3e8b303268d68d21fd43a052b46c49f95dc3bbd6c3369db03e`
- [case-821ade66a5ad47cdea22](../../../../store/cases/case-821ade66a5ad47cdea22/55d4814d0f6ad4e91320a7c85d730619ee369cb50035dc21ff8b982d1a6dc984.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`55d4814d0f6ad4e91320a7c85d730619ee369cb50035dc21ff8b982d1a6dc984`
- [case-9058ac868b6feb3a04e0](../../../../store/cases/case-9058ac868b6feb3a04e0/e52f93ae97e01ff42a696fa303c481a2296eeed9c0d7cdd2eff1441fcdd31c05.json) · 结论：recommendation:2
  卡片版本：`e52f93ae97e01ff42a696fa303c481a2296eeed9c0d7cdd2eff1441fcdd31c05`
- [case-9a98c612fe79a2ceb891](../../../../store/cases/case-9a98c612fe79a2ceb891/a93ac72a5437562f6e5f730d548dfe4903b6acf36b8d240eb72a6781d381c42a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`a93ac72a5437562f6e5f730d548dfe4903b6acf36b8d240eb72a6781d381c42a`
- [case-cdc263993782c99990b7](../../../../store/cases/case-cdc263993782c99990b7/4dc220ad2e681d648e150064db45a9caddd7b04e6ea900f56344b0b83321248f.json) · 结论：recommendation:2
  卡片版本：`4dc220ad2e681d648e150064db45a9caddd7b04e6ea900f56344b0b83321248f`
- [case-ce4d0b414da4dc3e98b9](../../../../store/cases/case-ce4d0b414da4dc3e98b9/ce58b9fc1a4ea8741e65c8d819f90b2216e4c7358a87b047d732e7a9d19d10c7.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`ce58b9fc1a4ea8741e65c8d819f90b2216e4c7358a87b047d732e7a9d19d10c7`
- [case-dadda7b6820516f5f415](../../../../store/cases/case-dadda7b6820516f5f415/a5fe17d03ff58c7041639772c9e0d31f95f13ae7627aadcda5bacee7ddd644ee.json) · 结论：recommendation:6
  卡片版本：`a5fe17d03ff58c7041639772c9e0d31f95f13ae7627aadcda5bacee7ddd644ee`
- [case-e6c86f64d9d47e548a53](../../../../store/cases/case-e6c86f64d9d47e548a53/0d4b61c216435548b5f02de356d6fdb13dbc0a7abcb4229a2f82588cbbe13952.json) · 结论：recommendation:3
  卡片版本：`0d4b61c216435548b5f02de356d6fdb13dbc0a7abcb4229a2f82588cbbe13952`
- [case-eafcc23ce0b6fc8e0ec4](../../../../store/cases/case-eafcc23ce0b6fc8e0ec4/0aef635c833415f62aa92a24a15cde8cfc61d6e42837d75a35b7551f9a3bd795.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0aef635c833415f62aa92a24a15cde8cfc61d6e42837d75a35b7551f9a3bd795`
- [case-f205c6dceeae6fdb6e49](../../../../store/cases/case-f205c6dceeae6fdb6e49/b7075d94c513eddb27317845e84fbb8c2dcdea6d50edaa4d606e87fe28364a41.json) · 结论：diagnosis, recommendation:2
  卡片版本：`b7075d94c513eddb27317845e84fbb8c2dcdea6d50edaa4d606e87fe28364a41`
- [case-f8097d670cdff7293d0e](../../../../store/cases/case-f8097d670cdff7293d0e/b52f5cc50ebb563be6b724f6c81b98b504deca1db3fee4bb7a4391a1358e2131.json) · 结论：diagnosis, recommendation:3
  卡片版本：`b52f5cc50ebb563be6b724f6c81b98b504deca1db3fee4bb7a4391a1358e2131`
- [case-fc6df865cb042aec7af1](../../../../store/cases/case-fc6df865cb042aec7af1/ef4bde6c8a66da418e3136d0f7e4fbc6ce76ae6c7282ec1ce76949d028136dd8.json) · 结论：diagnosis, recommendation:2
  卡片版本：`ef4bde6c8a66da418e3136d0f7e4fbc6ce76ae6c7282ec1ce76949d028136dd8`
