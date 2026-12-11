# Builder 普通参数拿到动态翻译、尺寸或列表快照时，让渲染表达式读取当前可观察值

ID：`lesson-27d3c4fc7f98d4c7f7cf` · 版本：8

[本主题](index.md)

## 何时使用

源语言、状态或异步结果变化会换文案、列表、当前页、图标或几何，目标 @Builder 用普通位置实参接标量、对象或 getter、t()/tr() 的返回值。切换后只有函数外的视图更新时也命中。Tab 占位、延迟菜单、替换通知条、换绑行模型、取色器和可空条目同样适用。源独立开关的有参回调被改成无参取反也命中。

## 适用情境

用于 ArkUI 中消费会变的对象、集合和派生属性的局部或全局 Builder，以及替换这些 Builder 的 V2 子组件。

## 例外与边界

- 固定参数可按值传递，已通过单对象字面量、API 20 起的 Binding 或等效订阅刷新时沿用。
- V2 中按值传整个 @ObservedV2 实例且后续只改同一个实例的 @Trace 字段时，保留原地观测。

## 原因

普通值参在调用时求值，外部数组、对象或标量换新时，Builder 内的视图仍可能读取旧形参。连同事件参数改为取反还会用到旧状态，语言、列表、尺寸或启用条件会滞后。

## 做法

1. 看到 t()/tr()、翻译 getter、数组、可空条目、索引或派生尺寸先算完再传 @Builder 时，改声明与调用，让状态读取到达实际 Text、Image、列表或下游子组件的渲染表达式。空槽、对象换绑和延迟填充按同一签名一起改。
2. 私有 @Builder 的 ForEach、文字、派生尺寸、启用和空态直接读 this 上的可观察值。动态翻译传固定文案键，在构建体用读取可观察语言的 t()/tr() 求值并绑定到渲染属性。固定类别、文案键和回调按值传递。可空条目在读取处收窄，API 12 起也可将当前值从实际父渲染表达式传给 @ComponentV2 的 @Param；空槽保留宿主实时列表和索引或改成无参。
3. 同一条件控制启用、颜色和选中外观时一起绑定并接回原点击范围与动作。独立开关各持有自己的可观察状态，有 @Event (nextState: boolean) => void 时将 nextState 交给该项 setter 并按源规则更新该项持久值。
4. 全局或必须保留的 @Builder 改用一个直接书写的对象字面量传入可观察来源。API 20 起也可从 @kit.ArkUI 导入 UIUtils，用 UIUtils.makeBinding(() => 当前值或派生值) 并在构建函数读 value。 传递取值回调时在构建函数内调用，确保 getter 读取可观察来源。
5. 已有 Builder 按值收整个 @ObservedV2 实例时，构建函数读取其 @Trace 属性且异步只改同一对象可逐字段更新。业务需要整体替换时改用第 2 步的父引用订阅或第 4 步的绑定。
6. 仅需重建的小组纯显示项也能用 ForEach，从可观察数据构造派生数组，键用稳定槽标识加会变的显示内容或尺寸，确保同组唯一且期望变化时键随之变。含输入、焦点或本地交互状态的行用稳定身份和可更新属性保持节点状态。

## 可选检查

- 对照本次 @Local 写回与消费点，机械的多参检查交给自写脚本，只读命中。用先为空后返回非空的结果核同一 Grid 的数据、长度和空态。分别触发各开关并重进、重启，查看其他项保持原值。
- 预置空分类，再换入非空数组并切到非首项，核实际子组件的列表与高亮更新。检查空槽签名和填槽的调用处均使用同一契约。
- 自己写脚本列本次从状态表达式传普通 Builder 实参的调用，只核命中的摘要、数值和几何。实际切换设置、重置数据或旋转一次，验证渲染随同一次状态变化。
- 延迟填充菜单、迅速替换提示条、换绑列表行及切换色板或启用状态，核当前渲染消费的是更新后的对象和值。
- 为本次修改写脚本，只列将翻译返回值或 getter 求值送进普通形参的调用。同一已挂载页面切换语言再切回，核 Builder 里的文案和下游可见文本。

来源支持：9 张卡 · 已知 6 次迁移（部分未记录） · 已知 6 个应用（部分未记录）

## 来源（按需复核）

- [case-111938fe29ef60a85353](../../../store/cases/case-111938fe29ef60a85353/99b55b1e114ddf6a601e7bd8db1638148e85285e29826ff74cc457f50739b5e0.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`99b55b1e114ddf6a601e7bd8db1638148e85285e29826ff74cc457f50739b5e0`
- [case-2f7266880e1702fcb7a2](../../../store/cases/case-2f7266880e1702fcb7a2/7ad07097b8635ee30e7754d0a13165768bfede48f5dd7b281caa3f66644e0eef.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`7ad07097b8635ee30e7754d0a13165768bfede48f5dd7b281caa3f66644e0eef`
- [case-7930b51b977ea17aee26](../../../store/cases/case-7930b51b977ea17aee26/ed9a9821150bba47e60dbfbccf74a8b5c1fa90961f74523c99e830d2b5214154.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ed9a9821150bba47e60dbfbccf74a8b5c1fa90961f74523c99e830d2b5214154`
- [case-8a889aba046e2d2f1f3e](../../../store/cases/case-8a889aba046e2d2f1f3e/d6c863df73adde6df7d7fae82c5ccd79f8ba29a5a8f704ac1fa2581bf6f014b0.json) · 结论：diagnosis, recommendation:4, recommendation:5
  卡片版本：`d6c863df73adde6df7d7fae82c5ccd79f8ba29a5a8f704ac1fa2581bf6f014b0`
- [case-9ad29d4616c38b46a04d](../../../store/cases/case-9ad29d4616c38b46a04d/3cf23eadb4d58c52638dbbe1f69c1573c7298083fb54d3c7736fe16641d56648.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`3cf23eadb4d58c52638dbbe1f69c1573c7298083fb54d3c7736fe16641d56648`
- [case-a927e303e0cae68a913a](../../../store/cases/case-a927e303e0cae68a913a/62892b3dc908116e1cfbbc93b241b8f0bdf29f67dc0939b780c8d13e608deef1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`62892b3dc908116e1cfbbc93b241b8f0bdf29f67dc0939b780c8d13e608deef1`
- [case-ab54d746c8c33d3061ed](../../../store/cases/case-ab54d746c8c33d3061ed/d96e14c620706554d7f6a91e22c83b058f5f89196e5be3140058b38c7b28a017.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d96e14c620706554d7f6a91e22c83b058f5f89196e5be3140058b38c7b28a017`
- [case-b0d293fe50601628c722](../../../store/cases/case-b0d293fe50601628c722/6d95f50479304037c98d6272e83476612b21381ffc2800d10c36764fcb11b018.json) · 结论：diagnosis, recommendation:5
  卡片版本：`6d95f50479304037c98d6272e83476612b21381ffc2800d10c36764fcb11b018`
- [case-c4b0a71b1ff405c63013](../../../store/cases/case-c4b0a71b1ff405c63013/cf40af4452211b1663624d236fa85bb538c2147abecce670074002e2a91b17cc.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`cf40af4452211b1663624d236fa85bb538c2147abecce670074002e2a91b17cc`
