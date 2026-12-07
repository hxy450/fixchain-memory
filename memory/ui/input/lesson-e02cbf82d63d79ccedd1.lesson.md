# SeekBar 进度条迁 ArkUI Slider：非拖动时跟随父组件传入的位置，点按轨道（Click）与拖动松手（End）都提交定位

ID：`lesson-e02cbf82d63d79ccedd1` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把源端由播放状态驱动的 SeekBar 或进度控件转换为 ArkUI Slider，确定滑块数值来源与提交定位的事件时

## 适用情境

源端每次更新都把最新播放位置推给进度控件（只在拖动中忽略外部位置），onStopTrackingTouch 在点按轨道和拖动松手时都会提交定位；目标子组件用 @Param 接收位置，另设 @Local 保存拖动中的值。

## 原因

@Local 只在 aboutToAppear 从 @Param 拷贝一次时，父组件后续传入的位置不再进入界面，进度条和已播时间停在打开时的值；ArkUI Slider 点按轨道使滑块移动时报 SliderChangeMode.Click（拖动中值变化报 Moving，连贯拖动不报 Click）；文档也写 Begin、End 在点击时触发，但没有规定点按时 End 与 Click 的先后、End 带的是不是点按后的新值，只在 End 定位时点按轨道不一定定位。

## 做法

1. 滑块值在非拖动状态跟随 @Param：用 @Monitor 监听该 @Param 同步本地值，或直接绑定 @Param、只在拖动期间用本地值；Begin、Moving 只更新本地显示并标记拖动中。
2. onChange 里 SliderChangeMode.End 和 SliderChangeMode.Click 都调用定位，并清除拖动标记。

## 可选检查

- 检索 aboutToAppear 里 this.x = this.param 一类一次性赋值，确认父组件更新该 @Param 后界面是否需要跟随。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f4e5d637d296a18077a2](../../../store/cases/case-f4e5d637d296a18077a2/edd0ccc5eb0c00802ec0a0cc70a1735427e7890d945fea6a76068adc24ba55c6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`edd0ccc5eb0c00802ec0a0cc70a1735427e7890d945fea6a76068adc24ba55c6`
