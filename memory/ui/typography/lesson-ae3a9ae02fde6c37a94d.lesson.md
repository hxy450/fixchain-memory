# 源空态、弹层或徽标的文本已明确而目标缺资源时，逐槽传原值并按真实配置落词条

ID：`lesson-ae3a9ae02fde6c37a94d` · 版本：3

[本主题](index.md)

## 何时使用

源布局、配置回调、资源或被替换的代码已给出空态、弹层、标签、标题、按钮或固定徽标的实际文本，目标却用了近义通用词、漏标点，或只把新键名交给写资源的人。目标把应资源化的固定措辞继续留在拼接里时也适用。

## 适用情境

用于实现 ArkUI 页面及导航元数据的固定、参数化文案，以及串行交接时补同一消费槽的字符串定义。输入可来自布局字面量、按配置解析的资源、程序式文案或固定语言常量。

## 例外与边界

- 批准改名时按批准的词条和范围处理。已有等效文案、语言、格式和消费槽且符合项目资源约定时沿用。
- 源为没有固定措辞的数字或运行数据时保持原显示和格式，纯数字固定序号且项目允许时可保留原字面量。
- 有复数、样式跨度、专用语言、时区或日期分支时保留原选择、求值和渲染，资源模板承载可分离的固定部分。

## 原因

键名承担寻址，实际值才决定显示。用通用词会抹掉空态或按钮的业务含义，只交键名会使固定徽标被扩写并截断，漏掉模板固定部分会改变语言、单位或格式。

## 做法

1. 看到目标槽复用了近义词、只交新键名、扩写短标签或拼接固定措辞时，从实际 Tab、标题、设置入口、分区、徽标、按钮或空态追到 Android `android:text`、`R.string`、`@string`、Compose `Res.string`、构造配置或 formatter。展开别名和覆盖分支，记有效原值。拼接时记全固定措辞、参数、格式及配置。
2. 源共享同一有效词条时共用目标资源，不同词条分别绑定。ArkUI 接受 Resource 的纯文本槽直接用 `$r('app.string.xxx')`，项目允许的固定语言常量可共用并记源锚点。目标缺词条时按该槽定义专用资源，由有写权限的人填写实际原值。
3. 共享表由他人单写时，用项目交接或未决记录逐项交付资源名、默认及已存在的配置原值、参数格式和源锚点。补值时按这些值落表，交接只有键名时回读有效布局、配置、字符串或被替换的字面量，缺原值就登记缺口。
4. 项目要求资源化且源 formatter、拼接或反引号里有固定措辞、单位或标点时，把完整句式写入 `string.json`，动态值按源格式生成后传参。源为不补零的数字年月时可用 `%1$s年%2$s月` 和 `Text($r('app.string.xxx', yearText, monthText))`。源补零时先生成补零串，需要数值型占位时用 `%n$d`，n 从 1 起。
5. 同一 HAP 的槽只接收 string 时，API 9 起用 `resourceManager.getStringSync(resource.id)` 取无参文本，API 10 起用同一模板 ID 和实参求值。既有读屏语句需资源化时，API 12 起 `accessibilityText` 接 Resource，API 10–11 用纯文本重载接本 HAP 已求值的字符串，视觉与读屏分别保留源词条。
6. 默认词条写 `base/element/string.json`，真实语言、文字或地区变体写 `resources/<限定词>/element/string.json` 并保持各语言参数含义和顺序。源只给默认值时按源默认显示，已有同配置真实译文或批准词条时按其范围使用。

## 可选检查

- 自己写脚本比对本次实际显示或读屏引用、对应源词条、模板及交接原值，只看缺项、标点、占位和配置差异。查同屏不同名槽、固定盒徽标的实际短串，以及受影响的按语言、零值或补零分支。

来源支持：5 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-2caef8782962c0b30088](../../../store/cases/case-2caef8782962c0b30088/7e3b24fea9331c6da5b4e0332045ae57d6fc4e7ca77b7af76ee2baffa0888404.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7e3b24fea9331c6da5b4e0332045ae57d6fc4e7ca77b7af76ee2baffa0888404`
- [case-6bfa66c963473bc7bea1](../../../store/cases/case-6bfa66c963473bc7bea1/e6da0c504025fcb767cb508cd0b77c931d42a46a5bb65b070eb472e33df74f3c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e6da0c504025fcb767cb508cd0b77c931d42a46a5bb65b070eb472e33df74f3c`
- [case-9714f0bc8ce70721ee6b](../../../store/cases/case-9714f0bc8ce70721ee6b/904b1c0e79b747236aa970f4432e438efba4c53086442809077d6bfb09bac6ff.json) · 结论：diagnosis, recommendation:2
  卡片版本：`904b1c0e79b747236aa970f4432e438efba4c53086442809077d6bfb09bac6ff`
- [case-a54f1d69801694c5b1bf](../../../store/cases/case-a54f1d69801694c5b1bf/a220f45bc1dbf57cdd700cf89cb11c69a509fb8c1907259d22c48f297f9211b6.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`a220f45bc1dbf57cdd700cf89cb11c69a509fb8c1907259d22c48f297f9211b6`
- [case-c8f1e6989f066bb2f51a](../../../store/cases/case-c8f1e6989f066bb2f51a/379e0f87386f11ebb46f6831f460e384c959a9411825b37cb85d5be90a6e69ac.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`379e0f87386f11ebb46f6831f460e384c959a9411825b37cb85d5be90a6e69ac`
