# Activity 全页硬键迁到 NavDestination 时，在页根接键并保住实际获焦路径

ID：`lesson-52ce8fe742a90e9be5a2` · 版本：3

[本主题](index.md)

## 何时使用

源 Activity.onKeyDown、onKeyUp 或 dispatchKeyEvent 处理全页硬键。目标把回调挂在未获焦子项，或挂到 NavDestination 后把 ImageButton/Button 换成只有 onClick 的 Image，焦点链无法进入本页。源编辑时放行而目标只筛 KeyType.Up 导致输入触发命令时也适用。

## 适用情境

用于普通页面和弹层里 Activity 级硬键入口。ArkUI 入口位于当前可接收的焦点链上，原命令对应的阶段、按键、消费及编辑放行分别保留。

## 例外与边界

- 源规定只在特定子控件获焦时响应该键，用该子控件和已生效的获焦路径。已有同样的焦点范围、事件消费和编辑守卫时沿用。源允许非编辑控件内触发的全局键继续可用。

## 原因

整页命令只有位于当前焦点链上才接得到按键。焦点没进入页面会让方向键和快捷键失效。Down 和 Up 可独立传播，输入框消费 Down 后页根仍可能收到 Up。

## 做法

1. 全页命令落在当前 NavDestination，或确实位于该页焦点链的 @Entry 根容器。页内要有能接到焦点的控件：把源可获焦 ImageButton/Button 迁成 Image＋onClick 时给对应件设 focusable(true)，Button、TextInput 等已有可获焦控件则沿用。首显焦点仍在页外时，以 defaultFocus(true) 指定页内可获焦控件，或在节点上树后请求该控件获焦；源只响应某个子组件时在该实际获焦节点接回调。
2. 源在相同硬键模式下没有可见焦点框时，Stage API 12 起为对应件设置 focusBox({ strokeColor: ColorMetrics.rgba(0, 0, 0, 0) })，并保留源实际显示的其他焦点态。
3. 源 onKeyDown 只处理 KeyType.Down，源 onKeyUp 只处理 KeyType.Up，自定义 dispatchKeyEvent 按源阶段、键码和修饰键分支。API 15 起用 onKeyEvent 的 boolean 重载消费原本被消费的键，其余返回 false；API 7–14 用 void 重载，对应消费分支调用 event.stopPropagation()。
4. 源编辑时放行的字段，在实际输入组件的 onFocus/onBlur 更新编辑获焦状态，宿主退出时清理。根在编辑获焦时将对应键交给输入，框外继续执行源命令。
5. 若该编辑控件已确认字符 Down 仅由下层消费而 Up 会到根，可用已知同键配对作为门控：根记候选 keyCode 的 Down，Up 先删除记录，有匹配且未进入编辑才执行。失焦、切宿主或编辑焦点改变时清理悬空记录。

## 可选检查

- 核页面初显时的实际焦点链和源键码。对有编辑框的页面，分别在框内输入重合的字母和标点与框外触发同键，核连按、按住切焦点和返回重进。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-2e6fcc04c78bcd08c5f4](../../../store/cases/case-2e6fcc04c78bcd08c5f4/ca264f538cc70c873b86e87bb7598922654ef245e603d21a197926476ccf3f1e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`ca264f538cc70c873b86e87bb7598922654ef245e603d21a197926476ccf3f1e`
- [case-93d8a31d2b589234ebf2](../../../store/cases/case-93d8a31d2b589234ebf2/f15a5090a9a912e689db918e2d3cb9ca472866d557b0f302102f7666490d8d31.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f15a5090a9a912e689db918e2d3cb9ca472866d557b0f302102f7666490d8d31`
- [case-f32c19bb6ab1caffe063](../../../store/cases/case-f32c19bb6ab1caffe063/6b3630e43c34ed4aaf2bd5f287c045fa02405eb14bef13d4f1c7a2f04ca1f5b6.json) · 结论：diagnosis, recommendation:4
  卡片版本：`6b3630e43c34ed4aaf2bd5f287c045fa02405eb14bef13d4f1c7a2f04ca1f5b6`
