# 源输入分别处理编辑、回填和提交时，映射字段限制并区分程序回显

ID：`lesson-38fa0d2cf48be662a1f7` · 版本：5

[本主题](index.md)

## 何时使用

源 TextField、OutlinedTextField 或 BasicTextField 用 value 回显状态，并在 onValueChange 里按长度或内容决定是否写回，目标 TextInput、TextArea 或 Search 只在 onChange 里跳过写回。Android EditText 允许小数并在提交时解析，目标却写 TextInput.type(InputType.Number) 或只加 onChange，键盘始终输入不了小数点。同一组 Android EditText 只有个别 XML、样式或输入过滤器限制长度，目标却通过共同模板或批量修改给整组 maxLength 时也适用。EditText 只有 textCapCharacters、textNoSuggestions 或 numberSigned，目标却强制大写、提前过滤业务字符、漏了预上屏设置或用无符号数字键盘时也适用。源 EditText 先 setText 再登记 TextWatcher，而 ArkUI onChange 把模型回写也计为用户修改时也适用。

## 适用情境

用于迁移 Android 声明式输入和 Compose 值式输入。分别还原键盘与字符集、框内编辑限制及确认时校验。

## 例外与边界

- 源允许临时输入，只在确认、保存或失焦时校验的，保留对应时机。已有等效的编辑前限制时沿用。
- 只有源或已批准的要求设了固定小数位、符号或小数分隔符规则时才收紧到该规则。已有等效类型和可见编辑结果时沿用。

## 原因

Compose 的值式输入用应用提供的 value 显示文本。ArkUI 的 onChange 在文本已经变更后通知，拒绝写回只能让模型停在旧值，用户仍可能在输入框看到违规文本。ArkUI 的输入类型也会过滤文本，Number 会先排除小数点，onChange 收不到应保留的字符。maxLength 作用于单个输入控件。复用一段修饰链会截断原本没有同一限制的字段。输入法提示和真实字符约束分属两层，误合会改变可键入内容、程序回填和后续字符串比较。装配时程序回显的事件可能与编辑共用入口，把它一律计作用户操作会制造未保存状态。

## 做法

1. 从源 inputType、maxLength、实际监听和确认解析分开确定字符、即时限制及提交规则，源未限制数字键盘且确认时才解析小数时用 InputType.Normal 并保留校验。源 Compose 当场拒绝编辑时把限制放到实际文本变更之前，onChange 同步接受后的文本。用每个源实例的 XML、style 和运行时 setFilters 得出它自己的限制。同组模板只对确实有该上限的实例传 N，其他实例按它各自的筛选、单行和提交规则走。
2. 普通最大输入字符数取源上限 N，用 .maxLength(N)，TextInput 从 API 7 起，Stage 的 TextArea 从 API 10 起、Search 从 API 11 起。整笔拒绝超限粘贴或使用不同计数单位时，保留下一步的整笔判定。目标共用输入构建器时，按实例条件设置 maxLength。源没有这个业务上限的字段移除从兄弟字段复制的上限。
3. Stage API 15 起，整笔拒绝或自定义计数用 .onWillChange(info => 判定本次变更)，用 info.content 判定文本，区分尚未提交的 info.previewText，返回 false 拦下违规编辑。目标版本没有满足要求的属性或回调时，用能在提交编辑前执行源规则的输入实现。
4. 只允许指定字符且键入和粘贴的过滤粒度符合源行为时，用 .inputFilter(pattern)，TextInput、TextArea 从 API 8 起，Stage 的 Search 从 API 12 起。TextInput 与 TextArea 从 API 11 起以及 Search 从 API 12 起，非空输入的 type 附带文本过滤会被它覆盖，有源端含义的两项限制应合入编辑前判定。
5. 对仅声明大小写提示的源字段，Stage API 20 起对 TextInput、TextArea 用 autoCapitalizationMode，textCapCharacters 取 ALL_CHARACTERS，textCapWords 取 WORDS，textCapSentences 取 SENTENCES。源写 textNoSuggestions 时从 API 12 用 enablePreviewText(false) 关闭预上屏，候选是否显示仍由输入法决定。能力不足时记录差异，原始文本仍按源规则接收。
6. Android 普通非负 ASCII 整数用 InputType.Number 或 API 11 起的 TextAreaType.NUMBER。numberSigned 用 TextInput API 9 起的 InputType.PhoneNumber 或 TextArea API 11 起的 TextAreaType.PHONE_NUMBER，先滤掉非 ASCII 数字及正负号以外的字符，再按替换范围只接收位于结果首位的单个符号，允许空草稿。源会保留批量粘贴中的合法部分时，先筛选本次替换内容再提交，按第 3 步拒绝超范围改动或在旧版恢复同样的编辑前规则。
7. Stage API 11 起，只允许数字和单个小数点且无负号的专用十进制键盘用 InputType.NUMBER_DECIMAL。源接受带符号小数或其他额外字符，或目标没有相应键盘时用 Normal，按源规则校验或过滤。现有 type 和 inputFilter 并用时按第 4 步保留完整的限制。
8. 保留源最大长度、预填、确认解析器的接受范围及错误分支。仅在源或已批准规范要求编辑时归一化时同步归一化的草稿，用第 3 步拦住整笔违规变更。需要在旧版本复现已批准的草稿规范时，用 Normal 并在 onChange 把归一化结果写回可见文本和状态。字段有 Android maxLength 且程序直接回填或拦截粘贴后自行赋值时，在赋值前按 UTF-16 上限截断并避免留下拆半的代理对，保留其余源 InputFilter 的实际顺序和提交校验。只有源明确装了 AllCaps 等编辑期变换才执行对应变换，后续原文比较保留原大小写。源在预填后才注册监听时，先同步当前已接受的模型文本。onChange 等于本次程序回显的目标值时不触发脏标记，有不同的真实编辑值才按源更新。源有意让后续程序改值进入监听时保留其行为。

## 可选检查

- 用 N、N+1 以及源允许的批量粘贴作为边界，核框内可见文本和同步状态。若源跟踪预上屏或自定义计数，也按相同输入序列核对。
- 实际键盘输入并粘贴源允许的小数，核提交后的数值与重新打开时回显。按源分支验证负号、重复分隔符或超出位数。
- 用相同的超限测试值分别输入源有限制及无限制的两框，核只有源限定的框触发该上限。
- 分别用小写、非十六进制、前置正负号、错位置符号及超过字段长度的程序粘贴核接收值，并检查实际键盘提示和预上屏。
- 页首次加载、外部回填与用户改一字符分别跑一遍，只有源本会触发监听的路径计作修改。

来源支持：5 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-0852bbd20dbe34883a83](../../../store/cases/case-0852bbd20dbe34883a83/d9d1a92626f1ac8aeda57c3c243bd9f3782939e0e413ec022bb118521c0c3ccc.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`d9d1a92626f1ac8aeda57c3c243bd9f3782939e0e413ec022bb118521c0c3ccc`
- [case-0d37e50dbb1a2e0a9bee](../../../store/cases/case-0d37e50dbb1a2e0a9bee/a72d2163734bf85155f4e46236ac3ab57df7d675bfda616e92a576af577688da.json) · 结论：diagnosis, recommendation:1
  卡片版本：`a72d2163734bf85155f4e46236ac3ab57df7d675bfda616e92a576af577688da`
- [case-4a5592fd88f74b1c16a4](../../../store/cases/case-4a5592fd88f74b1c16a4/a1c7bb6a2ed0a2ff537c2684d91954958c7741fd9d1e7e687ac599208494ce2a.json) · 结论：diagnosis
  卡片版本：`a1c7bb6a2ed0a2ff537c2684d91954958c7741fd9d1e7e687ac599208494ce2a`
- [case-784ba4ab52f98f7156b6](../../../store/cases/case-784ba4ab52f98f7156b6/4dadc2a29166ec34c2d95e895727d71c2b35c547fb4a45b745dabb5e89d47ed5.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`4dadc2a29166ec34c2d95e895727d71c2b35c547fb4a45b745dabb5e89d47ed5`
- [case-e3cd92963aa40d922fdc](../../../store/cases/case-e3cd92963aa40d922fdc/9788f0e9846113141c74603b6f4b949ae84f08bb07d5f725949650546de97620.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9788f0e9846113141c74603b6f4b949ae84f08bb07d5f725949650546de97620`
