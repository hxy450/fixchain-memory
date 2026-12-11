# 源 textAllCaps 生效且译文需本地化大写时，按实际资源语言转换并随配置刷新

ID：`lesson-9e979abb1822fb71d5ad` · 版本：3

[本主题](index.md)

## 何时使用

源 TextView、Button 或框架 Material AlertDialog 的有效样式启用了 textAllCaps。目标自绘把 ResourceStr 原样渲染、只套 TextCase.UpperCase，或把含空子标签的资源 locale 直接传给 toLocaleUpperCase。 AppCompat 或 Material 的实际按钮及对话框按钮样式命中全大写，目标只套 textCase(TextCase.UpperCase)，或旁路了已能正确转换当前语言的共享实现时也适用。

## 适用情境

用于普通字符串的本地化大写。源字体样式或控件属性启用同一变换时，按源文本语言渲染标签、按钮或同类文本。

## 例外与边界

- 源没有启用该变换时保留原文。源对不同跨度有独立呈现时，保留并重新绑定跨度的语义。已有等效的本地化变换和非法标签回退时沿用。
- 固定拉丁标签或数字已有同样结果、且不依赖资源语言时保留等效写法。源若显式禁用全大写，按原文。

## 原因

源大写会依据文本 locale 做 Unicode 转换，大小写可能改变字形和长度。目标的资源 locale 可能含空子标签，非法语言标签会让渲染抛异常。 在有西里尔译文的已验证版本里，ArkUI textCase 的默认大写路线保留了这些小写字母。资源配置改变后缓存旧译文或旧 locale 也会显示错误。

## 做法

1. 从源控件和有效主题、style 或运行时覆写判定 textAllCaps，覆盖普通手持框架 Material、AppCompat 默认装配的 Button 或 AlertDialog 按钮，以及显式 textAllCaps 生效的 Material 按钮。ResourceStr 是 string 时直接转换，是 Resource 时让实际所属的 ResourceManager 同步取译文，正确上下文已知时优先用 ResourceManager.getStringSync(resource.id)，需要原 Resource 定位且现有重载有效时可继续 getStringSync(resource)。
2. 若源用 textLocale 显式指定文本语言，传对应的有效 BCP 47 标签，否则用实际消费该文案的 ResourceManager.getConfigurationSync().locale。接受连字符，也按下划线拆分，丢弃空子标签再用连字符重组，保留存在的语言、脚本、地区等子标签。
3. 标签非空时调用 toLocaleUpperCase(tag)。标签为空或转换遇 RangeError 时回落 toUpperCase()。应用或系统语言改变时，用当前资源管理器重取文案及 locale 再转换。 工程已有对应辅助函数就由各触发处复用同一个，若它按 Resource 或字符串缓存，键同时带当前有效资源配置或语言代次并在变更后触发消费处刷新。

## 可选检查

- 核一个非 ASCII 大写样本、一个有特殊大写规则的语言，另覆盖含下划线空尾段、仅语言码和非法标签回退。
- 用含西里尔字母的译文分别验证首帧和运行中切换语言后的显示。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-4f8a6d24236bd7f92a26](../../../store/cases/case-4f8a6d24236bd7f92a26/0e161e85250788166615ae93e3d2c5982d20b63beb412376e211dc6e437feab9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`0e161e85250788166615ae93e3d2c5982d20b63beb412376e211dc6e437feab9`
- [case-641f7da5b5891df89eeb](../../../store/cases/case-641f7da5b5891df89eeb/16f46e4f6f215fb2f10e2b7ff5dd6a307552a7daa531cc0d24311d7c8b29b4f0.json) · 结论：diagnosis, recommendation:3, recommendation:5
  卡片版本：`16f46e4f6f215fb2f10e2b7ff5dd6a307552a7daa531cc0d24311d7c8b29b4f0`
- [case-742668c1933f26d6bff9](../../../store/cases/case-742668c1933f26d6bff9/eca4846a209c5b252e8c9753aec3c082e8c9307a63e21d016219fcc4eecb4c96.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`eca4846a209c5b252e8c9753aec3c082e8c9307a63e21d016219fcc4eecb4c96`
