# 动态字符串遇到字面百分号或数值占位时，按 ArkUI 资源绑定与 ResourceManager 各自的格式传值

ID：`lesson-b0558f7be4ba5d026f4d` · 版本：3

[本主题](index.md)

## 何时使用

源拼接出单个百分号，或格式字符串把 %% 显示成 %，目标却把 %% 写入 Text($r(...)) 使用的带参资源。源 stringResource、getString 或 getQuantityString 把数值交给 %s／%1$s，目标按 number 直传或更换复数重载后未同步实参时也适用。

## 适用情境

用于 Stage 用 $r 绑定字符资源或用 ResourceManager 格式化普通字符串和复数消息，覆盖不同语言和复数类别的槽位。

## 例外与边界

- 目标字符串资源没有格式槽时维持原普通资源绑定。已经提供等效字符串或由源专用格式器生成文本时沿用其渲染效果。
- 源框架的两参 getQuantityString(id, n) 只选复数形式。只有源包装实际转发 n 作为格式参数时才补上对应的格式实参。

## 原因

Android 的 Formatter 把 %% 转成单个百分号，也能用 %s 显示装箱数值。ArkUI 的组件资源绑定可能原样显示两个百分号。复数选形数量与实际替换占位的参数分开，宽参数签名通过编译时，文案仍可能丢值。

## 做法

1. 先还原源拼接或生效译文的显示文本。API 23 的 Text($r(...)) 用整数槽加单个字面 %，例如 `%d %`。要跨消费路径共用生成文本，API 10 起用 ResourceManager.getStringSync(id, ...args) 的格式化重载，模板写 `%d %%` 并交付返回的 string。有两套模板时分别用各自路径的转义。
2. 按实际选中的译文或复数类别传格式参数。%s 或 %n$s 接源约定的显示字符串，无专用格式时对数值用 toString()。%d 或 %n$d 传整数，%f 或 %n$f 传浮点数，索引从 1 开始。复数选择数量保留 number，源包装确实用数量填槽时按槽型再传一次。
3. 声明式普通字符串用 $r('app.string.…', …)。Stage API 18 起用 getIntPluralStringValueSync(id, n, …args) 选整数复数形式并填槽。旧版 getPluralStringValueSync 只接资源和选形数量，独立替换参数沿用已有等效格式路径。
4. 自己写脚本比对同名资源在各语言、复数类别的索引与类型，仅处理报出的冲突。同一计数槽混用 %s 与 %d 时统一槽类型及调用实参，保留各译文词序和实际数量。

## 可选检查

- 对照源字面文案，用零和非零数、含换位索引的译文，分别核正在使用的绑定路径是否输出正确数值和单个百分号。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-06f99f6c6cfb81e0c5f0](../../../store/cases/case-06f99f6c6cfb81e0c5f0/0ce2fbee7608b52d462c6dfde2befbf685b9089630152190244687a87c718be2.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0ce2fbee7608b52d462c6dfde2befbf685b9089630152190244687a87c718be2`
- [case-bcc79fa7d3d15ef4a8b2](../../../store/cases/case-bcc79fa7d3d15ef4a8b2/e30fc67a72656c26df78d1cef5d67b912bde2f8ee301b7b3fc3f9cff5843baba.json) · 结论：diagnosis, recommendation:4
  卡片版本：`e30fc67a72656c26df78d1cef5d67b912bde2f8ee301b7b3fc3f9cff5843baba`
- [case-c7c9ed42066218bd969e](../../../store/cases/case-c7c9ed42066218bd969e/b66e4926f105da2a5bac374a24e8e19cfd748bf64f16488232629541f3f4ac17.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`b66e4926f105da2a5bac374a24e8e19cfd748bf64f16488232629541f3f4ac17`
