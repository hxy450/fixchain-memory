# 软键盘提交后应留在原框、跳下一框或结束时，分别迁移键帽、编辑态和焦点

ID：`lesson-891fa9dcbf2b4e771bdd` · 版本：2

[本主题](index.md)

## 何时使用

源 onSearch、onDone 或 onEditorAction 为空或只处理本地内容，按动作键后光标和键盘都留在原框，目标只写空 onSubmit 或仅改 enterKeyType。源单行 EditText 有下一可编辑项、imeOptions 或 nextFocusForward，目标只改 Next 键帽或在中间字段收起键盘时也适用。

## 适用情境

用于已在编辑的 Stage 输入框。分别落实搜索或提交业务、键帽、当前框焦点、下一框焦点和键盘显隐。

## 例外与边界

- 源多行回车实际插入换行时保留换行。源自定义动作已经消费按键或单行没有可导航的下一框时，按该路径的实际结果处理。
- TV 或未提供 SubmitEvent 的旧回调按对应设备和控件契约。当前焦点、键盘、业务动作及键帽已等效的实现沿用。

## 原因

enterKeyType 决定键帽，空 onSubmit 不阻止非 TV TextInput 的默认失焦与收键盘，也不会自动完成源表单的下一焦点。用户要多点一次才能继续输入，或光标停在错误字段。

## 做法

1. 读源有效 imeOptions、软键盘回调、可见且可获焦字段和实际编辑顺序。明确提交后留原框、到下一框、结束编辑或只收键盘，有显式动作按源键帽，无显式动作且适用源单行默认时，中间用 Next，末框用源实际 Done、Search 或提交动作。
2. 源提交后留在原框继续编辑时，在 Stage TextInput.onSubmit 的第二参数 SubmitEvent 上调用 keepEditableState()，自 API 11 可用，保留光标、键盘和已有业务处理。API 14 起 TextArea 的非 NEW_LINE 提交与 Search 的提交重载也可在收到事件时调用 event?.keepEditableState()。
3. 源单行 Next 到另一框时，用 TextInput.enterKeyType(EnterKeyType.Next) 配实际顺序。沿用等效遍历，或在 onSubmit 内用 keepEditableState() 保持续输路径，再从 API 12 起用当前 UIContext.getFocusController().requestFocus(实际下一编辑框 ID) 交接焦点。
4. 末框或独立动作继续用源业务和键帽。源要失焦并收键盘时，非 TV TextInput 走默认提交。原路径只改变键盘显隐且要保留焦点时，先保持该次提交的焦点，再接入已验证可独立控制键盘的原有路径。

## 可选检查

- 检查首框、中间框、动态隐藏后的接续和末框的焦点、键帽与键盘显隐。
- 输入文字，分别按应保留编辑的 Search／Done 和应离开或续到下一字段的动作，比较光标所在、键盘和文本。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-66d04aac86862459ce47](../../../store/cases/case-66d04aac86862459ce47/cfe15c3dba556c31d3d1cdbc73bcc29a9209ee44f137c3e583129e1ac3c57d28.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cfe15c3dba556c31d3d1cdbc73bcc29a9209ee44f137c3e583129e1ac3c57d28`
- [case-9174c62c22f8d979372e](../../../store/cases/case-9174c62c22f8d979372e/eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa.json) · 结论：diagnosis, recommendation:2
  卡片版本：`eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa`
