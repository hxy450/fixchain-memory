# layout_marginStart/End 写成 margin 的 start/end 时同一对象各边都用 LengthMetrics；不需要随语言方向翻转时改用 left/right 数值

ID：`lesson-e3077bf60cfc3f34d0a2` · 版本：6

[本主题](index.md)

## 何时使用

界面实现阶段，把 layout_marginStart/End、paddingStart/End 或 Compose padding(start/end) 一类方向相关边距写成 ArkUI margin/padding 时；维护映射参考的边距示例时

## 适用情境

源布局用 marginEnd/marginStart（常与 marginBottom 等写在同一控件上）；映射参考把它对到 .margin({ end }) 并给出纯数字示例。

## 原因

含 start/end 键的边距对象按 LocalizedMargin 解析，同一对象里的每一边（包括 top/bottom）都应写 LengthMetrics。start/end 写数字时编译报 Type 'number' is not assignable to type 'LengthMetrics'；但 margin、padding 的参数是联合类型，start/end 已写 LengthMetrics、只有 top/bottom 写数字的对象字面量可以编译通过，编译通过不代表没有混写。来源映射参考的示例直接写 margin({ end: 10 })，转换者照示例写出 { bottom: 16, end: 16 }，自检只核了 SDK 版本。

## 做法

1. 需要随布局方向翻转时写 .margin({ bottom: LengthMetrics.vp(16), end: LengthMetrics.vp(16) })，并从 @kit.ArkUI 导入 LengthMetrics；同一对象内不混用数字与 LengthMetrics；写后自己写一个脚本批量查含 start 或 end 键的 margin、padding 对象字面量、只看报出来的（同一对象里任一边的值不是 LengthMetrics 的），不靠编译发现混写。
2. 源应用未声明 supportsRtl（布局恒 LTR）或源端写的就是物理 left/right 时，统一写 left/right/top/bottom 数值（如 { bottom: 16, right: 16 }）；这只固定边距：ArkUI 组件 direction 不设时随系统语言方向，Row、Flex 等容器在从右向左的系统语言下仍会镜像，源端布局恒 LTR 时在这些容器上设 direction(Direction.Ltr)；源端 supportsRtl=true 且用 start/end 时按第 1 条保留逻辑方向，不就近改成 left/right。映射参考示例与 SDK 声明不一致时以声明为准，并修正参考。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-01833db0536ba02ed2ce](../../../../store/cases/case-01833db0536ba02ed2ce/7a02c8c38c786a5601212c700b15bb79db1060330d07c98f3d67d56334306827.json) · 结论：recommendation:4
  卡片版本：`7a02c8c38c786a5601212c700b15bb79db1060330d07c98f3d67d56334306827`
- [case-68ca57ac4863b821c530](../../../../store/cases/case-68ca57ac4863b821c530/75f1b9054a311b728e9ce73e066ae42ea69ff958c829d97ef29a555142413d69.json) · 结论：diagnosis, recommendation:4
  卡片版本：`75f1b9054a311b728e9ce73e066ae42ea69ff958c829d97ef29a555142413d69`
- [case-de8de9ff9274ca3ce884](../../../../store/cases/case-de8de9ff9274ca3ce884/d405bc0a16e002a28b33afdbbd805531066e417c34a04f552afe8dea42d15962.json) · 结论：diagnosis, recommendation:2
  卡片版本：`d405bc0a16e002a28b33afdbbd805531066e417c34a04f552afe8dea42d15962`
