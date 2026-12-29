# 固定尺寸服务卡片要把超高内容整体缩小时，缩放系数按实测高度算，且内容节点不受卡片高度约束

## 何时使用

服务卡片实现阶段，决定怎样让可自由拉伸的小组件内容放进固定尺寸卡片（缩放系数从哪来、缩放挂在哪个节点）时

## 适用情境

源端是可自由拉伸的 RemoteViews 小组件，内容按字号、图标等叠成多行；目标是只有固定几档尺寸的 ArkTS 服务卡片，内容高于卡片时打算整体缩小显示。

## 原因

按字号行高手写估算的内容高度与实际排版对不上；被缩放的节点还受卡片高度约束时，超出部分仍向下溢出（后者是按布局语义和截图形态的推断）。结果是底部内容被裁掉。

## 做法

1. 卡片根节点和内容节点各挂 onSizeChange（API 12 起带 @form，卡片页可用），系数取 min(1, 可用高度 / 内容实测高度)；按字号行高手写的估算最多用于首帧。
2. 让内容节点取到自然高度、缩放中心落在卡片中心：内容外套一个比任何卡片都高的测量容器并居中，卡片根节点裁剪；只改系数不改这一层，底部仍可能出卡。

## 可选检查

- 按每种样式在支持的最小尺寸档核对内容完整可见；写时无法上机就把样式×尺寸登记为待验证项，不用基于估算公式的单测代替。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；平台 api-versions.xml（android-36.1）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓小组件能否拉伸由 appwidget-provider 的 android:resizeMode 决定（none / horizontal / vertical，可组合，API 12 起）；当前尺寸以 dp 经 AppWidgetManager 的 options（OPTION_APPWIDGET_MIN_WIDTH、MIN_HEIGHT、MAX_WIDTH、MAX_HEIGHT，API 16 起）给到 onAppWidgetOptionsChanged；API 31 起 RemoteViews 可按 Map<SizeF, RemoteViews> 为不同尺寸给不同布局
- 〔适用情境〕鸿蒙服务卡片的尺寸只取 form_config.json 的 supportDimensions 里列的规格（手机上有 1*2、2*2、2*4、4*4 等）；resizable（API 20 起，缺省 false）为 true 时用户可拖拽在本卡片或同 groupId 卡片配置的规格之间调整大小
- 〔原因〕ArkTS 服务卡片里排出卡片尺寸之外的内容看不到（底部内容被切掉）
- 〔原因〕form_config.json 的 fontScaleFollowSystem 缺省为 true：卡片里的字体跟随系统字体大小变化，文字撑出的内容高度随之变化
- 〔原因〕Column 里的子组件没设 flexShrink 时默认不被压缩，子组件主轴尺寸之和可以超过 Column，此时 justifyContent 的 FlexAlign.Center 和 FlexAlign.End 失效
- 〔做法第 1 步〕onSizeChange(event: SizeChangeCallback) 自 API 12 起、ArkTS 卡片里可用（@form）；SizeChangeCallback = (oldValue: SizeOptions, newValue: SizeOptions) => void，返回的宽高是组件绘制出来的宽高，可能与设置的宽高不同
- 〔做法第 1 步〕SizeOptions 的 width、height 都是可选的 Length（number、string 或 Resource），直接做除法前要判空并转成 number
- 〔做法第 1 步〕onSizeChange 只在布局变化导致组件尺寸变化时回调，重绘带来的渲染属性变化不触发；scale、translate、offset、transform 属于渲染属性变化，给节点加缩放不改变它布局出来的尺寸
- 〔做法第 1 步〕onAreaChange 的声明不带 @form，卡片页不能用它量尺寸
- 〔做法第 1 步〕scale(value: ScaleOptions) 自 API 9 起可在 ArkTS 卡片里用；没写的项默认 x、y、z 为 1，缩放中心 centerX、centerY 默认各为 '50%'（组件自身中心）
- 〔做法第 1 步〕ArkTS 卡片页只能导入文档标“支持在ArkTS卡片中使用”的模块，用了不支持的 API 会使卡片加载显示异常
- 〔做法第 2 步〕组件没设 width、height 时按子组件内容取尺寸；显式设的宽高大于父组件时，组件溢出显示在父组件外部；constraintSize 的优先级高于 width 和 height
- 〔做法第 2 步〕Row、Column 的 height(LayoutPolicy.wrapContent) 按内容取高但受父组件内容区限制；LayoutPolicy.fixAtIdealSize 按内容取高且不受父组件内容区限制（两者都在 API 20 起支持，含 ArkTS 卡片），同时设 constraintSize 时以 constraintSize 为准
- 〔做法第 2 步〕Stack 的 alignContent 默认 Alignment.Center：没另设 alignContent 时子组件在 Stack 内居中对齐
- 〔做法第 2 步〕clip(value: boolean) 默认 false（子组件超出父组件边界的部分不按父组件裁剪），设 true 时按组件边缘轮廓裁剪子组件、超出部分不响应手势；自 API 12 起可在 ArkTS 卡片里用
