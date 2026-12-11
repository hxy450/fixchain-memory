# 源 EditText.setError 随字段焦点弹出时，用错误图标与锚定浮层保留弹窗尺寸

ID：`lesson-a6c75858006f5a2dc3aa` · 版本：2

[本主题](index.md)

## 何时使用

Android 校验失败调用 EditText.setError，尤其在 Builder.setView 或 customView 的输入框中。目标规格或实现把提示换成表单流里的行内 Text，错误一出现弹窗就变高，或输入框只有透明背景时适用。 密码或名称表单把 setError 直接翻成常显 errorMessage 时同样命中。

## 适用情境

用于迁移 Android 框架 TextView/EditText 及继承相同行为的 AppCompatEditText 字段错误反馈，按真正生效的背景和校验触发落在输入字段。

## 例外与边界

- 源实际使用 TextInputLayout 的行内辅助错误、应用自绘的行内错误或自定义背景时，用它的实际承载和主题。目标已经保持图标、文字时序和外盒时沿用。

## 原因

setError 把图标放在字段复合图槽，提示由字段焦点触发的锚定 PopupWindow 承载。把红字塞进内容流会改变对话框尺寸、按钮位置和提示显隐。

## 做法

1. 看到实际 setError、setError(null) 或用户编辑时，规格分别写触发、清空、焦点显隐。错误态放字段逻辑末端，焦点字段有错误时显示以同一输入框为锚点的浮层，失焦先收浮层、保留仍有效的错误图标。重新获焦再显示。用户实际改动文本时按 TextView 规则清理未被本轮重设的错误，清空同时移除图标与气泡。
2. 源经 AppCompat 默认 abc_edit_text_material 时，按上 10vp、下 7vp、左右各 4vp 的背景 inset 放置有效浅深主题下的下划线及正常、激活、禁用着色。可见线、图标与文字内容各用实际盒。显式背景或自定义输入布局按自己的资源。
3. ArkUI TextInput.showError 可为确实符合平台错误文案显示的目标分支提供提示。源为字段图标加浮层时，使用同宿主的字段锚点和可见边界定位，靠窗口下边界换到字段上侧。让错误态保持已有对话框宽高以及真实确认和取消按钮。

## 可选检查

- 在聚焦时制造错误，分别走失焦、再次获焦、重新输入和清空错误，量弹窗及按钮位置。

来源支持：2 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-9174c62c22f8d979372e](../../../store/cases/case-9174c62c22f8d979372e/eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`eec4229b6f305745c835a372c2d8c2fb44e5a7937fa2f43696c8ce7707fe1efa`
- [case-e91d2b9a9a156d1023ec](../../../store/cases/case-e91d2b9a9a156d1023ec/3558471f038583b62bb0d5d4b2516ab8ea7ee5c983b222032cb253201c25aec8.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`3558471f038583b62bb0d5d4b2516ab8ea7ee5c983b222032cb253201c25aec8`
