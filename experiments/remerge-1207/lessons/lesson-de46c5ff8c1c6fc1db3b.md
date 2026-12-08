<!-- lesson-de46c5ff8c1c6fc1db3b · 由 lesson-08b9064f678f1635e647 那组卡重新归并 · 新建 -->

# 源背景 match_parent 跟随 wrap_content 头部时，用头部内容算出等高范围，先定层高再铺满背景与遮罩

## 何时使用

将带内容定高头部的折叠滚动页或层叠图片头部换成 ArkUI Scroll 内的封面、遮罩和文字时

## 适用情境

源 wrap_content 头部由前景尺寸或内容确定，背景在其内部等高。目标继承另一页的 Stack 写法，把背景和遮罩放进未限定高度的头部并写 height('100%')，背景实际扩大到滚动视口。

## 例外与边界

- 源端背景本来覆盖整个视口，或目标背景已经限制在正确高度的头部 Stack 内时，保留现有视口参照或局部满高写法。
- 源头部高度随内容增长时，优先让真实内容决定头部尺寸，同一张背景图只是背景属性时可挂在该构件上。已有独立模糊与遮罩层的场景，用真实前景高度决定相同尺寸的局部层。

## 原因

源背景的参照是已经由内容决定的头部尺寸。百分比高度在目标父级没定高时可能取更外层的有界参照，使背景参与尺寸反向把头部撑大。

## 做法

1. 源背景等高的对象是 wrap_content 头部，且目标 Image 或遮罩在不定高头部里用了 height('100%') 时，先按源可见前景、头部行与有效主题尺寸确定头部高度。源已给出各段高度时，在局部 Stack 上写合计的确定高度，内部背景和遮罩都取同一范围。
2. 源高度由数据或字体决定时，让头部前景保持内容布局。普通受支持的位图可作为该组件的 backgroundImage。Stage API 12 起，需独立背景层时，可用前景 onSizeChange 的 newValue.height 异步更新背景和遮罩高度，前景测量本身独立于背景高度。
3. 固定或钉顶工具栏照源放在其锚点。头部尺寸恢复成内容高度后，如顶部流的 Scroll 内容可能不满一屏，在 Scroll 本级设置 .align(Alignment.Top) 保持贴顶。自己写脚本筛出头部 Stack 未定高却有百分比背景高度的同类代码，只看命中的参照。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 原因 / 做法第 1 步〕ArkUI 全局声明 CommonMethod.height(value: Length): T 自 API 7 提供，API 15 有 height(heightValue: Length | LayoutPolicy): T。当直接父级尺寸不确定时，百分比长度可能取最近设有固定尺寸的祖先节点作基准。
- 〔做法第 2 步 / 例外与边界〕CommonMethod.backgroundImage(src: ResourceStr | PixelMap, repeat?: ImageRepeat): T 是 ArkUI 背景绘制接口，自 API 7 提供，API 12 增加 PixelMap、API 18 增加 options?: BackgroundImageOptions 重载。它在当前组件背景绘制支持的图源，不另外创建参与子项测量的 Image。
- 〔做法第 3 步〕CommonMethod.align(value: Alignment): T 自 API 7 在 Scroll 上对齐其内容，默认 Center，显式 Top 时较矮内容贴到 Scroll 顶部。API 20 签名增含 LocalizedAlignment，Scroll 的镜像分支仍使用支持的 Alignment。
- 〔适用情境 / 原因 / 做法第 1、3 步〕卡载无确定头部高度的 Scroll 结构内，背景及遮罩的 100% 高度扩大到视口。头部改按其源布局组成的高度计算时，内容不足一屏的用例显现了 Scroll 本身的短内容对齐。
- 〔做法第 2 步〕API 12 的 Stage 项目可用全局 CommonMethod.onSizeChange(event: SizeChangeCallback): T，其中 SizeChangeCallback = (oldValue: SizeOptions, newValue: SizeOptions) => void。回调在布局尺寸改变时同步返回实际组件宽高，在回调中直接更改的状态可能被并入当前动画闭包。
