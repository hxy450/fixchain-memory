# 依赖 API 的单位、默认行为或作用范围时，源端与目标端都读到语义说明：行为级契约写出源 API 实际的作用区域与度量，不只抄字面参数，也不以签名存在推定等价

ID：`lesson-f5cf8413ebea57f3b415` · 版本：7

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

来源支持：16 张卡 · 已知 6 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

## 来源（按需复核）

- [case-0e3ff99e6b2aa8afcfff](../../../store/cases/case-0e3ff99e6b2aa8afcfff/6cbb8aeffae0346c1d3aa2f31db6aa4d5ad2cfe987e616ee60fc181d992f940e.json) · 结论：recommendation:4
  卡片版本：`6cbb8aeffae0346c1d3aa2f31db6aa4d5ad2cfe987e616ee60fc181d992f940e`
- [case-30d42aa2ba7c8354db17](../../../store/cases/case-30d42aa2ba7c8354db17/caedcf037b4f51f56e370b09f5e18559d3a5abf76c513a88e701ad9ca342fe0f.json) · 结论：recommendation:1
  卡片版本：`caedcf037b4f51f56e370b09f5e18559d3a5abf76c513a88e701ad9ca342fe0f`
- [case-314b7ba3e75b6d6b3a9d](../../../store/cases/case-314b7ba3e75b6d6b3a9d/08fadc2330ff27e2cf5ad9e97831a12d5227c1325051da27dea7f806af0c0891.json) · 结论：diagnosis, recommendation:3
  卡片版本：`08fadc2330ff27e2cf5ad9e97831a12d5227c1325051da27dea7f806af0c0891`
- [case-4056358e68946ac061c6](../../../store/cases/case-4056358e68946ac061c6/5a37ff393ac488101441f9a3889af9b15392ce1ebfecf83f56931f1255d3bc75.json) · 结论：recommendation:1
  卡片版本：`5a37ff393ac488101441f9a3889af9b15392ce1ebfecf83f56931f1255d3bc75`
- [case-605ca2c835a2d8b2950f](../../../store/cases/case-605ca2c835a2d8b2950f/5885d2629daf3e1bd7b6e0ace40ac6b4389e87598667a069721cffe49353fd43.json) · 结论：recommendation:2
  卡片版本：`5885d2629daf3e1bd7b6e0ace40ac6b4389e87598667a069721cffe49353fd43`
- [case-6534af52334df8447e04](../../../store/cases/case-6534af52334df8447e04/56d6fa2d87fb62934a462b44a58ecab7d232cb683c20c6bf262b043cabd877c6.json) · 结论：recommendation:2
  卡片版本：`56d6fa2d87fb62934a462b44a58ecab7d232cb683c20c6bf262b043cabd877c6`
- [case-6aedeaac4c252c3c5626](../../../store/cases/case-6aedeaac4c252c3c5626/cb859fb4cd4eff0d54a717636ac7b7bcac5b5b0656eb9688d0f19721977a84b9.json) · 结论：recommendation:1
  卡片版本：`cb859fb4cd4eff0d54a717636ac7b7bcac5b5b0656eb9688d0f19721977a84b9`
- [case-6b625c3cc6e754625383](../../../store/cases/case-6b625c3cc6e754625383/4c2ab9ddacab4aa86794ccbe9185ea14c6877b8e7be73cc108a7492e4e58ba55.json) · 结论：recommendation:2
  卡片版本：`4c2ab9ddacab4aa86794ccbe9185ea14c6877b8e7be73cc108a7492e4e58ba55`
- [case-75329cae60986f74dc43](../../../store/cases/case-75329cae60986f74dc43/03422478523b463e70feeccf65d3a54f73c2cf4463d4df454e234046c3cc04f1.json) · 结论：recommendation:1
  卡片版本：`03422478523b463e70feeccf65d3a54f73c2cf4463d4df454e234046c3cc04f1`
- [case-77c4d0c99ad4a6486b79](../../../store/cases/case-77c4d0c99ad4a6486b79/0c0854b7bb53f48c15425a1148239e8e459db928eb8f9600f5e5b1e1cc5042f4.json) · 结论：recommendation:2
  卡片版本：`0c0854b7bb53f48c15425a1148239e8e459db928eb8f9600f5e5b1e1cc5042f4`
- [case-77c6596fcdf362f9e832](../../../store/cases/case-77c6596fcdf362f9e832/c81c56fb66d294cfd767c2c43e5bcfb480ef9cccbdcfc212d5d607410c13675a.json) · 结论：recommendation:2
  卡片版本：`c81c56fb66d294cfd767c2c43e5bcfb480ef9cccbdcfc212d5d607410c13675a`
- [case-aa27ff1b39767c02b1ec](../../../store/cases/case-aa27ff1b39767c02b1ec/906e11a6d4db8499a201fa89399af8ef69da0775c2f68d23df299780adb7c59b.json) · 结论：diagnosis, recommendation:2
  卡片版本：`906e11a6d4db8499a201fa89399af8ef69da0775c2f68d23df299780adb7c59b`
- [case-c9b644a6ff597dea2c30](../../../store/cases/case-c9b644a6ff597dea2c30/a0b71aca2011a6d0a08418edc5b0f6ad2901a48f30d16ce94743d050eab0d148.json) · 结论：diagnosis, recommendation:3
  卡片版本：`a0b71aca2011a6d0a08418edc5b0f6ad2901a48f30d16ce94743d050eab0d148`
- [case-deff0a401e40f1faa419](../../../store/cases/case-deff0a401e40f1faa419/01aa104a1dc162efa931752102cd5466e8c021daa1c90803852be9bb7fc4109a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`01aa104a1dc162efa931752102cd5466e8c021daa1c90803852be9bb7fc4109a`
- [case-ef167da8e80990c31714](../../../store/cases/case-ef167da8e80990c31714/b0741045842d4ef96db79c2bd8c9a99425324ad7612422a92bb274517b7f68a8.json) · 结论：recommendation:4
  卡片版本：`b0741045842d4ef96db79c2bd8c9a99425324ad7612422a92bb274517b7f68a8`
- [case-f4fef12b5d994df457b2](../../../store/cases/case-f4fef12b5d994df457b2/1df73908a2600045d97b85fa5e386b5b50972e141d1cd5505d5df882f5ebbad2.json) · 结论：recommendation:5
  卡片版本：`1df73908a2600045d97b85fa5e386b5b50972e141d1cd5505d5df882f5ebbad2`
