# 源资源有 w、h 或 sw 数值限定时，交接真正阈值并在消费点按窗口配置取值

ID：`lesson-de98c5f1c9e7db227ca8` · 版本：3

[本主题](index.md)

## 何时使用

源式用 Context 或 Resources 按 R.color、R.integer、R.bool、R.dimen 取值进入绘制或公式，规格却按近名资源对上字面量，或只抄 res/values；目标已有同名资源或需 Context 的 getter，消费点仍用不区分配置的常量时也适用。 应用或依赖的 values-w<N>dp、values-h<N>dp 或 values-sw<N>dp 覆盖了布局实际引用的 dimen 等元素资源，转换表把目录标为跳过、口头指给某切片或目标只留下 base 单值时也适用。

## 适用情境

用于写数值映射与验收、接入会在首帧或配置变化时重算的渲染和几何。按已选构建变体、资源包、类型、精确名称及当前配置辨认同一个资源。

## 例外与边界

- 源直接给字面值、或已解析的资源在所有生效配置均等值且现有消费效果相同，沿用现有写法。
- 源依赖状态色表或主题属性时保留实际主题及状态选择。源只取 getColor 的默认颜色时复现该消费点实际得到的颜色。

## 原因

Android 先按资源身份和 Configuration 选限定值。Stage 能按横竖与深浅切资源，但没有 w、h、sw 数值限定，漏接阈值会让较宽或较高窗口仍用基础值。按近名常量写实现也会打丢源配置和像素单位。

## 做法

1. 从生效构建资源和实际布局或 R 引用定位包、类型、键，沿应用与依赖的 values* 和引用链写出各个生效限定、值、单位及消费者。遇到数值尺寸限定，在映射和对应规格、占位登记逐键写基础值、阈值、覆盖值、消费点、实现归属和完成条件，规格中的承接条目确实存在才标已接。
2. 把目标资源的同名基础和限定定义与源的各实际配置逐项配对。源 values-land 或 values-port 的覆盖分别写进 horizontal 或 vertical 对应资源，源 values-night 与默认颜色有差异时在 dark 与 base 用同名键保留各自的 ARGB；有业务主题覆写时按实际主题提供的同一角色取值。 Stage 无对应数值目录的键交共享选择器，第 5 步定义运行时档，不把 w、h、sw 换成设备类型或统一横屏分支。
3. 组件资源属性可直接引用匹配的 $r。ArkTS 公式或画笔要拿数值时，用当前消费上下文的 ResourceManager 读目标精确 ID：整数用 API 9 起的 getNumber，布尔用 API 9 起的 getBoolean，颜色用 API 10 起的 getColorSync；Android getDimension 供公式时保留其像素域，若目标以含 vp 或 fp 单位的 float 资源供 getNumber 读取，该接口已返回 px。
4. 规格和交接同时写清按当前配置读值的用法。已有同名且要 Context 的 getter 时按其配置语义接入首帧与配置变化后的重算入口，各处公式共享本轮取到的值。规格的字面量与真实 ID 或限定值冲突时，按源资源实现并回改取值表和对应验收。 所有引用同一源 dimen 的调用点都用相同选择器，水平与垂直等不同源键继续独立，即使基础档数值相同。
5. w/h 阈值按当前源配置宽／高比较，旧目标口径在对应边扣实际系统栏占用，Android 15 及以上且 targetSdk≥35 的该配置取含 inset 的窗口口径并按源取整；sw 用应用在对应窗口配置范围可遇到的最小宽，只有全屏横竖互为同一可用矩形的两轴且口径一致时才取 min(宽, 高)。在共享可观察模型首读承载窗尺寸，windowSizeChange 或相关避让更新后重算，先排除不满足全部条件的档，同类 sw 取最大可用阈值，w/h 混合按参考得出有效项，尺寸仍用源各配置值。

## 可选检查

- 核一个近名不同值的消费点。有方向覆盖时，把同一公式在默认及横屏的期望输出分别写进验收。
- 核本次限定键的阈值下一格、等于阈值和改变窗口尺寸后三点。用自写脚本列未交接的覆盖键及仍直绑 base 的消费者，只看差项。

来源支持：4 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-671195967d859fca683d](../../../store/cases/case-671195967d859fca683d/2388160839fb9d65f8b5ea1f78d8e4ef2ca1fb602705130dc5e44fb3adeadfc7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`2388160839fb9d65f8b5ea1f78d8e4ef2ca1fb602705130dc5e44fb3adeadfc7`
- [case-99fd06c7bad0581426fb](../../../store/cases/case-99fd06c7bad0581426fb/608c410bc679145c9aa4016e8cbfde2614a21694188099e0dfbc047ab4ce4f70.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`608c410bc679145c9aa4016e8cbfde2614a21694188099e0dfbc047ab4ce4f70`
- [case-db3da49c14f06085f3b8](../../../store/cases/case-db3da49c14f06085f3b8/c679bb6c86541e5f34f87ce8cdf2a5916c70d1427e62bba1d5228300a4ad8967.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c679bb6c86541e5f34f87ce8cdf2a5916c70d1427e62bba1d5228300a4ad8967`
- [case-dfb696dc3a3684ce21d1](../../../store/cases/case-dfb696dc3a3684ce21d1/799863f05e4dcf7347a370ef94ab931651a5518c4f8aeffb06dea31f21138b53.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`799863f05e4dcf7347a370ef94ab931651a5518c4f8aeffb06dea31f21138b53`
