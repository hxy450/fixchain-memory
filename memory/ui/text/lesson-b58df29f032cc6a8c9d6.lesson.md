# 字符串语言目录与键集按源端实际存在的 values-<语言>（含依赖库合并资源）镜像：限定词粒度照源，不合成译文，缺键回落 base

ID：`lesson-b58df29f032cc6a8c9d6` · 版本：10

[本主题](index.md)

## 何时使用

规格提取与资源迁移阶段，确定要迁移哪些 values-* 语言目录及其目标限定词、目标生成哪些语言限定字符串目录及各键取值、源 locale 缺键如何处理时；页面实现或修改时为依赖库默认文案新建应用键或写字面量时

## 适用情境

Android 源只有默认 res/values/strings.xml（常为英文），没有 values-zh 等语言限定目录；规格要求与源应用逐屏对齐或写明“不擅自翻译”；资源转换 skill 带有“至少生成两套语言、默认英文则补 zh_CN”一类通用规则；设备可能使用中文系统语言。也包括源端有多个 values-xx（如 es/fr/it/pt/ru/zh/zh-rTW）并提供应用内语言切换，规格或主会话却自定“默认只迁 values + values-zh”，并以“项目决策优先”覆盖资源 skill 的“全部转换”硬规则；部分语言目录键集不全，skill 要求键集一致并自动补译。也包括源端只有仅语言限定的 values-zh，skill 正文写“values-zh-rCN 或 values-zh → zh_CN 或 zh”并要求最少生成 zh_CN，而详细映射表写 values-zh→zh、values-zh-rCN→zh_CN。 也包括默认 values/ 里一批字符串标了 translatable="false"（按数据源或地区维护的文案、单位名称等）而 values-<语言>/ 里仍给了其中一些键的译文，派工或脚本准备把这类键只写进 base。

## 例外与边界

- 规格或决策明确要求本轮新增本地化语言；此时按批准的译文来源生成，并在报告中注明源端没有该语言
- 源端引用 android.R.string.* 等框架字符串：译文由系统按设备语言提供，按系统字符串的经验为已有语言补框架译文（必要时补地区目录）

## 原因

HarmonyOS 在中文系统语言下优先取 zh_CN，合成的中文译文让界面显示中文或中英混排，而同一设备上的 Android 源应用显示默认英文；按键集合一致的检查发现不了取值差异。限定词改粒度同样改变匹配范围：仅语言的 values-zh 在 Android 7.0（API 24）起服务所有简体（推断文字为 Hans）的中文 locale（zh-CN、zh-SG 等，不含 zh-TW、zh-HK），7.0 以前服务所有中文 locale，改写成 zh_CN 后只匹配中国大陆地区，其他中文地区的设备取不到这份译文。缩减语言范围后，应用内选择其他语言只显示英文；为源 locale 缺失的键补写译文，目标会显示源端没有的文案，而 Android 对这些键回落默认 values。只转换应用自身 res/ 时，依赖库随 APK 合并进来的文案（库提供的按钮、选择器与提示文案）以及应用没有、只由库提供的语言目录会整体缺失。把默认值上的 translatable="false" 当作丢弃各语言译文的理由，这些语言的设备会回落到默认语言文案。

## 做法

1. 先盘点源端实际存在的 `values-<locale>` 目录（values-night、values-sw600dp 等不是语言目录），只为这些语言生成目标限定目录；源只有默认 values/ 时只写 base。工程依赖自带字符串资源的库（appcompat、material、preference、对话框与选择器库）且目标复刻其文案时，盘点范围是构建产物的合并资源表：按资源转换 skill 先构建 APK 再用 apktool 或 aapt2 取合并资源表；构建不了就按 build.gradle 依赖从 Gradle 缓存 AAR 取各库 res/values-*，仍取不到的库资源在映射报告逐项列出。键集按各语言目录里实际有的条目迁：默认 values 里标了 translatable="false" 的键，某语言目录给了译文的照样写进对应目标目录（安卓照样使用这些译文，这个标记是给翻译工具和 lint 看的），资源转换的派工与脚本不写“这类键只进 base”。
2. 通用 skill 的默认语言规则与项目规格或源码单语事实冲突时，以规格和源码为准，并在资源映射报告写明冲突与取舍。
3. 流程确需保留第二语言目录（例如只放脚手架的 app/ability 键）时，业务键省略以回落 base，或取值与 base 完全一致。
4. 按源 res 下全部 `values-<locale>` 登记迁移范围；没有用户或任务明确裁剪时不自设缩减默认值，项目约定与资源 skill 硬规则冲突时先核对约定的来源，无来源按源端全集执行或作为冲突上报。
5. 源 locale 缺少的键保持缺失，让平台回落 base；不按键集一致规则补写机器翻译，除非任务明确要求补译。
6. 目标限定词按源限定词的粒度映射：仅语言的 values-zh → zh/，带地区的 values-zh-rCN → zh_CN/、values-zh-rTW → zh_TW/；skill 的“最少生成 zh_CN”一类规则不用来改写源端已有的限定词；skill 正文与逐项映射表说法不一时以逐项表为准，并在映射报告写明。
7. 为已有键补某种语言的值时写进该语言的限定目录，base 保持源端默认 values 的值；用脚本批量写入前核对脚本最终打开的输出路径，写后按键比较 base 与该语言文件，确认默认值未被覆盖。
8. 界面文字是依赖库默认串（应用 strings.xml 里没有，如引导页的下一页/完成、对话框库按钮、代码直接引用的库 R.string 键）而目标要为它新建应用键时，按依赖坐标取该版本 AAR 的 res/values*，键名和原值以读到的为准，把同名串写进 base 和库提供译文的语言目录，只写 base 或字面量不算完成；“缺键回落 base”指源端合并资源里该语言也没有这个键，不指应用自身 res 里没有。资源迁移派工的键范围写成“应用自身 res 的键＋界面实际用到的库字符串键”。

## 可选检查

- 对非 base 语言目录对账：取值与 base 不同的业务字符串，都应能追溯到源端对应的 `values-<locale>` 条目。
- 资源转换脚本报出的丢弃项非零时，列出键名和来源目录逐类查明。

来源支持：7 张卡 · 已知 6 次迁移（部分未记录） · 已知 6 个应用（部分未记录）

## 来源（按需复核）

- [case-311b8c323b04022b2a04](../../../store/cases/case-311b8c323b04022b2a04/9e691d6316a032d2d9d89e1eac61229e052eda74ff6f0bb2e4634df0af1fb0c3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`9e691d6316a032d2d9d89e1eac61229e052eda74ff6f0bb2e4634df0af1fb0c3`
- [case-4975883d1d11fd0cde40](../../../store/cases/case-4975883d1d11fd0cde40/4cb3fb9a935b5722ede5d0e04cea44f8ce4fbed808a735bd61e4d965f4ce10cf.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4cb3fb9a935b5722ede5d0e04cea44f8ce4fbed808a735bd61e4d965f4ce10cf`
- [case-67fec201ffe7eeb1d42e](../../../store/cases/case-67fec201ffe7eeb1d42e/5ec2e02ae61139e6df97bf64a75a6d5c9b6f764e53e113430006466a0f184a4d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`5ec2e02ae61139e6df97bf64a75a6d5c9b6f764e53e113430006466a0f184a4d`
- [case-6f465063054bb4d27a81](../../../store/cases/case-6f465063054bb4d27a81/942d1bb1bfcf6ea96649733f31499e35c0f53318b70af96957035fc2dc085bf5.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`942d1bb1bfcf6ea96649733f31499e35c0f53318b70af96957035fc2dc085bf5`
- [case-7a9ce50f4cfbf0637dff](../../../store/cases/case-7a9ce50f4cfbf0637dff/fbb6caa649e2b7082d1e320eec6aae231cdb4417d1563569376fc64d4b4c1a53.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`fbb6caa649e2b7082d1e320eec6aae231cdb4417d1563569376fc64d4b4c1a53`
- [case-8a522021d6d10fded125](../../../store/cases/case-8a522021d6d10fded125/aafb9ed3eff98a0e7fb2895f5a9746cefafd47ed4d207e81bf6d1d798ade8095.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`aafb9ed3eff98a0e7fb2895f5a9746cefafd47ed4d207e81bf6d1d798ade8095`
- [case-bf53fdebb87671d9eba3](../../../store/cases/case-bf53fdebb87671d9eba3/f108d3acabed1075e1b1a3b8839e2023c5b21242a0e5016bb970f794d2b8260e.json) · 结论：diagnosis, recommendation:3
  卡片版本：`f108d3acabed1075e1b1a3b8839e2023c5b21242a0e5016bb970f794d2b8260e`
