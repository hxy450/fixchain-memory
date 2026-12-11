# 源资源带语言限定或来自依赖包时，按构建变体逐键迁移并保留缺键回退

ID：`lesson-a424e0d4aacb7d65a9fb` · 版本：5

[本主题](index.md)

## 何时使用

源只有默认 values，目标转换却按最少双语模板生成新译文，或源确有语言限定但目标按键齐全强行补译。脚手架已有 element JSON 被全量重建、配置引用报未定义时也适用。若源有多种可选语言或地区变体，规格、资源清单只列默认和一种语言，或切到源原有选项却命中 base，也使用。 把 values-zh 收窄成 zh_CN，或源用 android.R.string.*、目标只有 base 英文替代时也适用。 源仅有基础和横屏、密度等非语言覆盖，但审计按 base 全量补齐语言文件时，也会命中。

## 适用情境

用于 AppScope 或模块资源的构建变体取证、缺项审计与逐键迁移。语言范围包括只在依赖包中定义、实际构建仍保留的限定。

## 例外与边界

- 产品明确批准新增语言或改名时，按批准文案和范围落资源，改名一并更新实际引用。文件不存在时按资源组创建，已有等效条目、限定词及引用时沿用。

## 原因

合并后的资源表决定包内实际条目，应用源 values 只占其中一层。语言限定的同名值会参与优先匹配，批量补译或复制非文字资源会遮住原词条、横屏尺寸、密度覆盖和更新后的基础颜色。

## 做法

1. 从实际打包变体和已有语言选择收集资源。先构建对应 APK 或取同变体的现成 APK，用 aapt2 dump resources 读合并后的键、值和限定配置。构建与 APK 均不可用时，按变体合并源集和锁定版本的依赖 AAR 资源，按实际优先级和资源过滤收集，记明缺制品或待确认的合并结果。单独解析有效 android.R.string.* 框架引用。
2. 把真实语言、文字及地区范围分别写成 Stage language[_Script][_Region]。仅语言的 values-zh 写 zh，values-zh-rCN 写 zh_CN，values-zh-rTW 写 zh_TW，b+zh+Hant+TW 写 zh_Hant_TW。默认值入 base，有批准的裁剪或新增翻译按该范围在资源映射中标明。
3. 按模块或 AppScope、限定目录、类型和 name 做逐键合入，保留既有未映射的配置资源与真实横屏、密度和深浅色覆盖。同目录同组重名时 AppScope 优先，按实际配置引用写入。非文字条目也沿源生效限定迁移，源没有语言覆盖的 color、float、boolean、integer 无需在语言目录创建副本。
4. 审计缺项时按目标目录、资源类型和键处理。仅恢复源明确定义或批准新增的缺项，保留源无译文时的匹配与回退。只有硬性格式契约要求占位且不会改变其他限定回退时才用 base 原文或占位。复数按实际选中的模板和实参保持源语义。
5. 源引用框架字符串时，按真实系统资源条目补应用支持范围内的文本和地区差异，找不到原译文时登记缺项并沿有依据的 base 回退。配置引用已断时按实际引用的资源类型和 name 恢复；入口标签取变体生效入口名，模块或组件描述取确认的文本。

## 可选检查

- 自己写脚本核本次非 base 的不同业务值能否追到源同语言条目或已批准文本，再核 app.json5、module.json5 的 `$string:`、`$color:` 引用和非预期的同名覆盖。只看报出的差异。
- 逐个实际语言选项核对目标目录，给地区变体同时选一个本地条目和一个缺键条目确认匹配与回退。
- 自己写脚本逐键比对合并 APK 与目标语言范围，报出仅目标新增的译文、语言目录中新增的非文字资源和配置引用断点。再用同一语言核横屏、密度变体与 base 更新的实值。

来源支持：6 张卡 · 已知 4 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

## 来源（按需复核）

- [case-0a7b2dfdeda43ad845ca](../../../store/cases/case-0a7b2dfdeda43ad845ca/7dd588bb3fe52f96eed1be6d68746637efb23f07022f8513d49dc69d0e8809f3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7dd588bb3fe52f96eed1be6d68746637efb23f07022f8513d49dc69d0e8809f3`
- [case-224eb9de83aa652829f4](../../../store/cases/case-224eb9de83aa652829f4/1c6accbb95b548e17b357f44673488687037364da1317e7c01d09e4b507d3953.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`1c6accbb95b548e17b357f44673488687037364da1317e7c01d09e4b507d3953`
- [case-311b8c323b04022b2a04](../../../store/cases/case-311b8c323b04022b2a04/ab46ecccf22e52f446c55f852f10ee3fea2a941b95c71c7a416d4e85f7cd2f06.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ab46ecccf22e52f446c55f852f10ee3fea2a941b95c71c7a416d4e85f7cd2f06`
- [case-4975883d1d11fd0cde40](../../../store/cases/case-4975883d1d11fd0cde40/0cbae8e20f5bd3848fc7a4f8b031a2b561d36847d51971cfc247091be63c2654.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0cbae8e20f5bd3848fc7a4f8b031a2b561d36847d51971cfc247091be63c2654`
- [case-8a522021d6d10fded125](../../../store/cases/case-8a522021d6d10fded125/695193a757e708a77ef3560a9f73b4caf829f00fdfad9ee70368e51f842a04f9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`695193a757e708a77ef3560a9f73b4caf829f00fdfad9ee70368e51f842a04f9`
- [case-bf53fdebb87671d9eba3](../../../store/cases/case-bf53fdebb87671d9eba3/cb56b1662aea796547436b8d3cee96766e78d87283d49a367635d37b39107c2f.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`cb56b1662aea796547436b8d3cee96766e78d87283d49a367635d37b39107c2f`
