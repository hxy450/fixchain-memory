# 源端用 <plurals>/getQuantityString 时迁到目标复数资源，不改写成代码表

## 何时使用

规划与实现阶段，决定安卓 plurals/getQuantityString 在鸿蒙端放在哪里、怎么取词形时

## 适用情境

源端靠安卓资源框架按 values-<语言>-r<地区> 解析复数文案、没有自己挑语言包的代码；目标端打算以“鸿蒙没有复数资源”为前提用代码表承接。

## 原因

鸿蒙资源框架支持复数资源并自行完成语言匹配与单复数类别选择；改成代码表后这两件事都要自己实现，任一处写错就退回默认语言或用错词形。

## 做法

1. 写成 element/plural.json 加 resourceManager.getIntPluralStringValueSync($r('app.plural.x').id, n, ...args)（API 18 起；n 只选单复数类别，args 填占位符，类别数与显示数不同的调用也能表达），语言匹配与类别交给资源框架。
2. 同一套取词逻辑只保留一份：另一处调用只是“选类别的数”和“填占位的数”不同时，给公共函数加参数，不另抄一段。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕复数资源写在 resources/<限定词目录>/element/plural.json：{ "plural": [ { "name": "x", "value": [ { "quantity": "one", "value": "%d item" }, { "quantity": "other", "value": "%d items" } ] } ] }；quantity 只能是 zero、one、two、few、many、other，缺 other、类别重复或写了别的值都会编译报错。
- 〔做法第 1 步〕语言类限定词目录用下划线连接语言、文字、国家或地区（如 zh_CN、zh_Hant_TW）；目录带的语言、文字限定须与设备当前状态一致才参与匹配，匹配不到或目录里没有该资源时取 base。
- 〔做法第 1 步〕ResourceManager.getIntPluralStringValueSync(resId: number, num: number, ...args: Array<string | number>): string（API 18）：num 为整数，按当前语言的 CLDR 单复数规则选类别（中文不区分单复数），args 依次填字符串里的占位符；resId 取 $r('app.plural.x').id，按名取用 getIntPluralStringByNameSync（API 18），非整数数量用 getDoublePluralStringValueSync（API 18）。
- 〔做法第 1 步〕资源字符串格式化支持的占位符列出的是 %d、%f、%s、%%、%1$d、%1$f、%1$s 这一类（序号从 1 起）；安卓里带宽度、精度或标志的写法（如 %02d、%.1f、%,d）不在文档列出的范围内；格式化失败时 getIntPluralStringValueSync 报 9001007。
- 〔做法第 1 步〕组件上可直接写 Text($r('app.plural.x', n, arg1, …))：第一个参数只决定单复数类别，后面的参数依次填占位符。
- 〔做法第 1 步〕API 18 以前的 getPluralStringValueSync(resId: number, num: number): string（API 10 起）只接数量、不接格式化参数，API 18 起废弃。
- 〔原因〕资源按应用界面当前语言加载：应用用 i18n.System.setAppPreferredLanguage(语言) 设了偏好语言时按它取，设为 'default' 时跟随系统语言（重启应用后生效）。
- 〔原因〕i18n.System.getSystemLocale()（API 9 起，API 20 起废弃）返回 zh-Hans-CN 这类连字符并带文字子标签的值，与资源目录名 zh_CN 的写法不同。
