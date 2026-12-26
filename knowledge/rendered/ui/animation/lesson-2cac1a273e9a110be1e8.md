# 源端 wrap_content 容器要做收起/展开高度动画：数值高度只在动画期间用，展开态保持 'auto'

## 何时使用

界面实现阶段，为需要收起/展开高度动画、而静止时按内容定高的卡片决定 height 写法时

## 适用情境

源容器 layout_height 是 wrap_content、内容行数随数据变化，另有 MotionLayout 等动画把高度收到 0；目标准备用 onAreaChange 量高度，再作为数值喂给同一组件的 .height()。

## 原因

组件高度一旦写成数值，它自己的 onAreaChange 只能读回这个固定值；量到第一个值后内容再变，高度不再更新，下方布局也不跟着移动。

## 做法

1. 展开静止态在承载高度的 Column 或 Row 上写 .height('auto') 或一直不写 height；承载高度的是 RelativeContainer 或主轴为纵向的 Flex 时要写 .height('auto')，不能靠不写（不写时 RelativeContainer 按 100%、纵向 Flex 默认撑满父容器；RelativeContainer 的 'auto' 自 API 11 起，子组件在垂直方向以容器为锚点时 'auto' 不生效，这类锚点要先换掉）。文档写明 height 的 'auto' 按子组件定高的只是这几种容器，Scroll 不在其中；同一组件要在数值和按内容之间切换时，按内容那一支写 'auto'，不写 undefined（参数为 undefined 时设置不生效），数值高度只给动画用：动画开始前固定为实测值，动画结束仍是展开态时改回 'auto'。
2. 实测高度另存普通字段，只在组件没被固定高度时由 onAreaChange 更新，不把量到的值无条件当作同一组件自己的 height。

## 可选检查

- 展开态下让卡片内容换一次行数，确认下方内容跟着移动；只看首屏截图发现不了

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕ArkUI 组件没设 height 时用自身内容需要的高度，但 RelativeContainer 和主轴为纵向的 Flex 例外：RelativeContainer 不设 height 时与设 100% 相同，纵向 Flex 不设主轴长度时默认撑满父容器（含设了 position 的子组件时不撑满）。子组件高于父组件时会溢出显示到父组件外面
- 〔做法第 1 步〕height(value: Length) 在 Row、Column、RelativeContainer 上设 'auto' 表示按子组件自适应；Flex 的主轴长度也可设 'auto' 自适应子组件
- 〔做法第 1 步〕height(value: Length) 传 undefined 时属性设置不生效；其他异常值时恢复为不配置 height 的缺省行为
- 〔做法第 1 步〕API 20 起另有 height(LayoutPolicy.wrapContent)（高度等于内容、受父组件内容区限制）和 LayoutPolicy.fixAtIdealSize（高度等于内容、不受父组件限制）
- 〔原因〕Column 的高度被写成固定数值后，里面的内容变矮时它占的高度和下方兄弟组件的位置都不变，容器里留下空白
- 〔做法第 1 步〕ArkUI 组件默认不裁剪超出自身范围的子组件（clip 默认 false）：容器高度小于内容时，超出部分仍会画在容器外面
- 〔做法第 1 步〕显式动画用 this.getUIContext().animateTo(value: AnimateParam, event: () => void)；AnimateParam 的 duration 缺省 1000ms、curve 缺省 Curve.EaseInOut，onFinish 是播放完成回调（应用退到后台、系统关闭过渡动画时会提前或立即回调）
- 〔做法第 2 步〕onAreaChange(event: (oldValue: Area, newValue: Area) => void) 只在布局变化引起组件自身尺寸或位置变化时回调；translate、offset、scale、transform 这类只改绘制的变化不触发
