# 插入行后聚焦新行：焦点目标落在尚未创建的行组件上时，在该行编辑器就绪回调里应用，不只靠 @Monitor

ID：`lesson-4c12eaff7cee2d6d2c83` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把源端“插入列表项后延后聚焦新行”转换为目标端按状态驱动的聚焦逻辑时

## 适用情境

源端新增列表项后用 RecyclerView.post 等新 ViewHolder 出现再 focusEditText；目标用共享状态（焦点行位置）标记焦点目标，逐行组件的 @Monitor 按组件 id 调 requestFocus，行内编辑器（如 RichEditor）在 onReady 之后才可操作。

## 原因

@Monitor 只在被监听值变化时触发；新行组件在焦点目标设定之后才创建，它的监视器看不到这次变化，焦点留在原行，随后的键入落进旧行；编辑器未就绪时调用 requestFocus 或设置光标同样不生效。

## 做法

1. 把焦点、光标与选区的应用写成一个以“编辑器已就绪”为前提的函数，在 @Monitor 回调和行编辑器的就绪回调（如 RichEditor.onReady）末尾都调用它，就绪时重放当前的焦点目标；函数里先让编辑器获焦、再设光标与选区（setSelection 在组件未获焦时不产生选中；UIContext.getFocusController().requestFocus 在当前帧转移焦点，紧接着设选区即可；focusControl.requestFocus 到下一帧才转移，用它时选区要等下一帧焦点转过去再设；不论用哪一个，RichEditor 没设 enableKeyboardOnFocus(false) 时代码获焦都会同时弹出软键盘）。

## 可选检查

- 点“添加条目”后不额外点击直接键入，确认文字落在新行；回车新增、删除空行后的焦点转移同样检查

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-e221b4eb7aacc15e844d](../../../../store/cases/case-e221b4eb7aacc15e844d/1c6f154f174c15906794de62bd951b6285fe265d4dea7ef859a6c9d839bd589d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`1c6f154f174c15906794de62bd951b6285fe265d4dea7ef859a6c9d839bd589d`
