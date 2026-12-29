# 依赖 API 的单位、默认行为或作用范围时，源端与目标端都读到语义说明：行为级契约写出源 API 实际的作用区域与度量，不只抄字面参数，也不以签名存在推定等价

ID：`lesson-f5cf8413ebea57f3b415` · 版本：10

[本主题](index.md)

## 何时使用

规格提取、实现或接线阶段，准备依赖某个 API（源端或目标端）的单位、默认行为、作用范围或字段含义写映射契约或代码时

## 适用情境

当前疑点涉及数值单位（px 还是 vp）、默认是否占位、对子节点的作用、单行与多行的排版语义等；查询只返回同名签名、字段声明行或接口前言，或 grep 过滤掉了紧邻的注释行。也包括同名接口的多个重载（如按 Resource 对象与按数字 id 取资源字符串），查询只证明它们都存在。也包括源端在 Button/AppCompatButton 子类或带 style 的 TextView 上调用 setAutoSizeTextTypeUniformWithConfiguration，规格行只写字号区间与“自适应块宽”；以及目标用 measureTextSize 一类测量 API，参数与返回值单位不同。

## 例外与边界

- 当前输入已有适用版本下的明确规则或已成立实现时，直接复用，无需重复查证或补写证明材料。
- 同名的阴影参数单位不一定相同：ShadowOptions（含 shadow、textShadow、弹窗与半模态的 shadow）按 px，要 vp2px；DataPanel、Gauge 的阴影选项（MultiShadowOptions）按 vp，已按 vp 写的数值保留，不套 vp2px。

## 原因

签名相同不等于语义相同：把 ShadowOptions 的数值当 vp（注释写明 px）、把 HitTestMode.Block 当作只挡兄弟、把 Compose lineHeight 当作 ArkUI .lineHeight 的等价物、认为根 Navigation 不设 title 就不占位，都是只看到签名或凭记忆定稿。grep 截取字段行时，单位说明常在紧邻的注释行里被过滤掉。源 API 的作用范围同样要读：TextView 自动字号在“控件尺寸减内边距”的内容区内按宽高两向、按控件字体测量，按钮子类换背景后样式内边距与字体仍生效，只抄字号区间就写成了“在整块内自适应”。目标端 measureTextSize 的 constraintWidth 数值按 vp 解析，返回的 width/height 是 px，把 vp 宽先 vp2px 会让约束放大数倍、永远测成一行。

## 做法

1. 写映射契约前同时读源 API 的作用区域与度量：如 TextView 自动字号作用于控件尺寸减内边距、按控件 textAppearance 的字体测量；契约写出这些，不只写字面参数，API 形态再留给实现期对目标 .d.ts。
2. 只针对当前疑点，打开所用 API 或字段的声明及紧邻注释、所在接口的说明或交互映射参考的对应表；返回停在签名或前言时接着读相邻行，直到能回答该疑点，不必重读整个 SDK。
3. 把查到的单位、作用范围或默认行为写进当前表达式和映射契约（如 radius: uiContext.vp2px(e)；measureTextSize 的 constraintWidth 直接传 vp 数值或带单位字符串，返回值 px2vp 后再与 vp 常量比较）；关键换算留一句依据即可。
4. 文档措辞仍不足以确定行为时，改用不依赖该行为的写法，或沿用已成立路径并在正常回报里标出具体未决点，不把推断写成等价。

## 可选检查

- 只有实现与声明仍有冲突时，局部对照实际用到的字段与结果。

来源支持：20 张卡 · 已知 9 次迁移（部分未记录） · 已知 8 个应用（部分未记录）

## 来源（按需复核）

- [case-0e3ff99e6b2aa8afcfff](../../../store/cases/case-0e3ff99e6b2aa8afcfff/d862c88e0b817731211f5a87196e46d8530a263e7ed8c7f6e3d771d33f456676.json) · 结论：recommendation:4
  卡片版本：`d862c88e0b817731211f5a87196e46d8530a263e7ed8c7f6e3d771d33f456676`
- [case-1aa0fe590f3d99ebc76f](../../../store/cases/case-1aa0fe590f3d99ebc76f/68a40eea8c2a8d3f807fb409c9c59b7fae893ffd1e70e54a981a64b8fe18ef25.json) · 结论：recommendation:3
  卡片版本：`68a40eea8c2a8d3f807fb409c9c59b7fae893ffd1e70e54a981a64b8fe18ef25`
- [case-30d42aa2ba7c8354db17](../../../store/cases/case-30d42aa2ba7c8354db17/74af10d05370d6fcf9cd7e7f9645fb93e5f711e1f8032b729dc451c50bef8468.json) · 结论：recommendation:1
  卡片版本：`74af10d05370d6fcf9cd7e7f9645fb93e5f711e1f8032b729dc451c50bef8468`
- [case-314b7ba3e75b6d6b3a9d](../../../store/cases/case-314b7ba3e75b6d6b3a9d/9d54401a763be504a8c432580d379a6f7ca3c0c016c0a62f9a528306da8e9587.json) · 结论：diagnosis, recommendation:3
  卡片版本：`9d54401a763be504a8c432580d379a6f7ca3c0c016c0a62f9a528306da8e9587`
- [case-4056358e68946ac061c6](../../../store/cases/case-4056358e68946ac061c6/da77dafb0b1b6ece4a374a6896d8c73df3c296a97527a15a8d47d4c3979b87d2.json) · 结论：recommendation:1
  卡片版本：`da77dafb0b1b6ece4a374a6896d8c73df3c296a97527a15a8d47d4c3979b87d2`
- [case-50baf400b8c2acfa2c62](../../../store/cases/case-50baf400b8c2acfa2c62/d5c3ef1b60b5fb4deeb3bf314a2a3e201ebe65255ef387b8473891fa4b9a81bf.json) · 结论：diagnosis, recommendation:2
  卡片版本：`d5c3ef1b60b5fb4deeb3bf314a2a3e201ebe65255ef387b8473891fa4b9a81bf`
- [case-605ca2c835a2d8b2950f](../../../store/cases/case-605ca2c835a2d8b2950f/0593c909a4d1bb21f1ab8643330e6a81133ac0c05a02268c71af9b6f6eb19743.json) · 结论：recommendation:2
  卡片版本：`0593c909a4d1bb21f1ab8643330e6a81133ac0c05a02268c71af9b6f6eb19743`
- [case-6534af52334df8447e04](../../../store/cases/case-6534af52334df8447e04/a06a661577126eb330379c6759c506d85fab529ff32b9cc1efa6fa928c730754.json) · 结论：recommendation:2
  卡片版本：`a06a661577126eb330379c6759c506d85fab529ff32b9cc1efa6fa928c730754`
- [case-6aedeaac4c252c3c5626](../../../store/cases/case-6aedeaac4c252c3c5626/284740b97b1080581e58615cf9bd85b553ebc6b6ee484924eae88628063c4af3.json) · 结论：recommendation:1
  卡片版本：`284740b97b1080581e58615cf9bd85b553ebc6b6ee484924eae88628063c4af3`
- [case-6b625c3cc6e754625383](../../../store/cases/case-6b625c3cc6e754625383/0722250af8ee25671b07776a07bdeaef06274adfac76caa0869d0ccec1f2e1e6.json) · 结论：recommendation:2
  卡片版本：`0722250af8ee25671b07776a07bdeaef06274adfac76caa0869d0ccec1f2e1e6`
- [case-75329cae60986f74dc43](../../../store/cases/case-75329cae60986f74dc43/1b488870ae76d230c51524715a401b5f2b69501dcaa6b4a2881a455d2baafede.json) · 结论：recommendation:1
  卡片版本：`1b488870ae76d230c51524715a401b5f2b69501dcaa6b4a2881a455d2baafede`
- [case-77c4d0c99ad4a6486b79](../../../store/cases/case-77c4d0c99ad4a6486b79/b1e9b5a915ffae3e8b303268d68d21fd43a052b46c49f95dc3bbd6c3369db03e.json) · 结论：recommendation:2
  卡片版本：`b1e9b5a915ffae3e8b303268d68d21fd43a052b46c49f95dc3bbd6c3369db03e`
- [case-77c6596fcdf362f9e832](../../../store/cases/case-77c6596fcdf362f9e832/8aca699b3f871f098dfd91225778d92edaac79be9d9a8a181cdf70356647e2e8.json) · 结论：recommendation:2
  卡片版本：`8aca699b3f871f098dfd91225778d92edaac79be9d9a8a181cdf70356647e2e8`
- [case-98a72712a581c88f8cfb](../../../store/cases/case-98a72712a581c88f8cfb/803d5e63461884d5d371d90c40733bb3c55a8d069f81abd66e5ed565662ed6db.json) · 结论：diagnosis, recommendation:2
  卡片版本：`803d5e63461884d5d371d90c40733bb3c55a8d069f81abd66e5ed565662ed6db`
- [case-aa27ff1b39767c02b1ec](../../../store/cases/case-aa27ff1b39767c02b1ec/42f29874cf426bdc1258399a154a1a3c8fbba27f5f3479f35e8d7f59a064de19.json) · 结论：diagnosis, recommendation:2
  卡片版本：`42f29874cf426bdc1258399a154a1a3c8fbba27f5f3479f35e8d7f59a064de19`
- [case-c932fa269a4ab4713ffa](../../../store/cases/case-c932fa269a4ab4713ffa/886f96b208a565a3ce1836ce33e78d45e184acd239ef7a2990e5043ce7f8f672.json) · 结论：diagnosis
  卡片版本：`886f96b208a565a3ce1836ce33e78d45e184acd239ef7a2990e5043ce7f8f672`
- [case-c9b644a6ff597dea2c30](../../../store/cases/case-c9b644a6ff597dea2c30/4c97d2091be3a48c181c59529402c7075f85b163fe8c68cfafc3f8b7d2587a17.json) · 结论：diagnosis, recommendation:3
  卡片版本：`4c97d2091be3a48c181c59529402c7075f85b163fe8c68cfafc3f8b7d2587a17`
- [case-deff0a401e40f1faa419](../../../store/cases/case-deff0a401e40f1faa419/119216cf53fe99ad5c2d6c6d3a13b248ea9cbbbd6421e347842dc465857a248b.json) · 结论：diagnosis, recommendation:1
  卡片版本：`119216cf53fe99ad5c2d6c6d3a13b248ea9cbbbd6421e347842dc465857a248b`
- [case-ef167da8e80990c31714](../../../store/cases/case-ef167da8e80990c31714/600acaa8b7cdf0d7866cac29e97848b4ca9e24b769a5062e2122c83140d2af3f.json) · 结论：recommendation:4
  卡片版本：`600acaa8b7cdf0d7866cac29e97848b4ca9e24b769a5062e2122c83140d2af3f`
- [case-f4fef12b5d994df457b2](../../../store/cases/case-f4fef12b5d994df457b2/c566a646dcef7a8830e33499033638c0bcbd8f91937b72bf0816c5f88896b587.json) · 结论：recommendation:5
  卡片版本：`c566a646dcef7a8830e33499033638c0bcbd8f91937b72bf0816c5f88896b587`
