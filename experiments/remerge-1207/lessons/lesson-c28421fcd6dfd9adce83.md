<!-- lesson-c28421fcd6dfd9adce83 · 由 lesson-a4e6bcfb28597691c028 那组卡重新归并 · 新建 -->

# Compose FontWeight 找不到同名 ArkUI 枚举时按数值迁移，SemiBold 用 600，富文本逐段设置字重

## 何时使用

规格提取、界面实现或编译修复时，目标 Text 或 Span 的字重枚举缺成员，或者已被替换为相邻档位。

## 适用情境

源端在 Text 或 style 明确使用 Compose FontWeight 的命名档位、W100 至 W900 或直接指定字重，目标组件接受数字字重。

## 例外与边界

- 源端由字体家族或实际 wght 轴选择字形时，同步保留源字体与轴设置，本条的整百映射只承接源权重数字。
- 非整数字重或超出目标接口声明范围的源值要登记差异。

## 原因

字重名称是各自 API 的枚举接口，改一个能编译的相邻名称会改变实际请求的数值和字体粗细。

## 做法

1. 源 Text 或 SpanStyle 显式设了 FontWeight 且目标写缺失枚举或相邻字重时，按源 .weight 传数值，SemiBold/W600 写 .fontWeight(600)，ExtraLight/W200、ExtraBold/W800、Black/W900 分别传 200、800、900。
2. 单一文本的数值挂 Text，富文本有明确段内字重时，挂对应 Span。Text 的源值在 100–900 内但不是 100 的倍数、字体支持连续字重且目标 API 12 及以上时，启用 fontWeight(number, { enableVariableFontWeight: true })，同时设置 fontVariations 时保证 wght 与源一致。
3. 批量编译修复时写脚本比对源显式字重与目标实际数值，只看报出的不一致位置。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Compose ui-text 1.0.0、1.8.0、1.13.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1 步〕Compose FontWeight 的 W100–W900 对应同名数值；ExtraLight 为 200、Medium 为 500、SemiBold 为 600、ExtraBold 为 800、Black 为 900，构造器允许 1–1000 的整数值。
- 〔何时使用 / 原因〕在 ArkUI 用 FontWeight.SemiBold 作为字重时，编译报该属性不存在。
- 〔做法第 1 步 / 做法第 3 步〕ArkUI 的 FontWeight 枚举包含 Medium 和 Bold 而无 SemiBold，Medium 对应 500；Text 与 Span 的普通数值型 fontWeight 接收 100–900 的整百值，数字越大字重越高，不在支持取值内的普通数值按 400。
- 〔做法第 2 步〕Text.fontWeight 的设置只对 Text 自身生效，Span.fontWeight 可给具体子段设置权重；本机 API 23 声明的 Span 重载接收 100–900 的整百字重。
- 〔例外与边界 / 做法第 2 步〕在支持可变字重的 Text 字体上，API 12 起 fontWeight(weight, { enableVariableFontWeight: true }) 接收 100–900 的整数；未启用时非整百值回落 400，fontVariations 同时指定字重时优先于 fontWeight。
