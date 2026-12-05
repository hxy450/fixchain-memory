# elevation 投影写入 ShadowOptions 时按 px 换算，并集中到一个按 elevation 推导的共享函数

ID：`lesson-d0aad947e26220fb43fa` · 版本：3

[本主题](index.md)

## 何时使用

规格提取阶段写阴影配方，以及界面实现、收敛阶段把 Modifier.shadow(elevation) 或 Surface 的 elevation 写成 ArkUI .shadow() 时

## 适用情境

源端以 dp 表示阴影高度；目标 ShadowOptions 的 radius/offsetX/offsetY 数值按 px 解释，而 width、padding 等长度属性默认是 vp。工程可能已有共享的 elevation→shadow 映射函数，个别页面也可能用预置 ShadowStyle 或字面值。也包括源视图带 elevation 但 outlineProvider=background 且没有背景，实际不投影。

## 原因

“dp→vp 1:1”只适用于长度属性（SDK common.d.ts 注明 ShadowOptions 数值为 px）；把 dp 数值直写进 ShadowOptions，高密度屏上模糊只剩几分之一，阴影几乎不可见。偏差有两种来路：套用长度属性的换算规则，或写配方时 grep 只留了字段签名、过滤掉单位注释。预置 ShadowStyle 与源端高程没有对应关系，替代后既不随高程变化，也绕开了共享函数。

## 做法

1. radius、offsetX、offsetY 用 uiContext.vp2px(源 dp 值) 换算，把单位和换算写进公式本身，集中到一个按 elevation 推导的共享函数；各页面不另写与 elevation 无关的“视觉近似”常量，也不用预置 ShadowStyle 代替源端的具体高程。
2. 源端平台阴影由环境光和屏幕顶端主光两层组成，投影随元素位置变化，单层 ShadowOptions 只能近似：有源端截图时按多档高程实测校准共享函数的常量，没有时登记为需截图校准的视觉近似项，不在注释里写成等价映射。
3. 写 shadow 前先看源视图是否真的投影：elevation 需同时看 outlineProvider 与背景：outlineProvider 为默认的 background 且没有背景时不产生阴影；outlineProvider 设为 bounds 或 paddedBounds 时没有背景也照样投影，仍按映射写 shadow，不按映射表直译。

## 可选检查

- 收敛后有疑问时检索 '.shadow('，确认全工程只剩共享函数一条通路，每个数值字段都经过换算。

来源支持：3 张卡 · 3 次迁移 · 2 个应用

## 来源（按需复核）

- [case-6aedeaac4c252c3c5626](../../../store/cases/case-6aedeaac4c252c3c5626/284740b97b1080581e58615cf9bd85b553ebc6b6ee484924eae88628063c4af3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`284740b97b1080581e58615cf9bd85b553ebc6b6ee484924eae88628063c4af3`
- [case-75329cae60986f74dc43](../../../store/cases/case-75329cae60986f74dc43/1b488870ae76d230c51524715a401b5f2b69501dcaa6b4a2881a455d2baafede.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`1b488870ae76d230c51524715a401b5f2b69501dcaa6b4a2881a455d2baafede`
- [case-85baa9234cc4f4798784](../../../store/cases/case-85baa9234cc4f4798784/1def5cc54f97685d608413bd1596cf5f814bbe76e86abea7fcaa749fcfe837a8.json) · 结论：recommendation:6
  卡片版本：`1def5cc54f97685d608413bd1596cf5f814bbe76e86abea7fcaa749fcfe837a8`
