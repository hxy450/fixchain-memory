# 源清单标签引用有译名时，按实际应用和入口分别生成各语言资源并从源值读回比对

ID：`lesson-749ec6a17ae5bc8982a7` · 版本：7

[本主题](index.md)

## 何时使用

选定 Android 变体中 application、桌面 activity 或 activity-alias 的 label 引用资源且有语言限定，目标 AppScope 只有 base、只补入口语言键，或脚本手抄译名与同次解析的源值不同。规格把标签换成另一字面量、只改未引用同名键或采用模板值也适用。

## 适用情境

用于 Stage 应用、桌面入口及已配置显示的快捷方式标签。补齐身份类资源时，模块和 UIAbility 已引用的说明文本按各自语义处理。

## 例外与边界

- 目标应用、实际桌面入口和本次涉及的快捷方式在对应语言已解析为等效文本时，保留生效资源。无对应桌面入口时，只落实应用标签及已有明确显示语义的组件标签。

## 原因

Stage 应用、实际桌面入口及快捷方式各自使用生效引用。缺少应用标签的语言资源会回落 base，只给模块入口补译名或只核键存在仍会让不同系统界面显示错误名称。

## 做法

1. 从选定构建变体的合并清单取 application 和实际桌面 activity/activity-alias 的有效 label，沿 @string 读合并资源及各配置。规格和派工可直接传源资源键。写字面值前用实际 res/values* 与 Gradle resValue 交叉核对。目标沿 AppScope/app.json5 的 app.label、入口 module.json5 的 abilities[].label 与已有 shortcuts[].label 追到生效资源或字面量。
2. 规格与源有效标签冲突时，先按 decision_ref 或决策锚点找台账里带 ID、且明确批准此次改名与作用范围的条目。已批准才用决定值。仍锚在源码、ID 缺失或待批时沿用源实际值并回报规格里的分歧。字段无有效源值时可用明确交接的身份值，否则登记缺口，说明字段依模块和组件的实际说明写。
3. 有 entry HAP 就以它为准，缺 entry 则用 moduleName 按 ASCII 排序最后的 feature HAP。在该 HAP 按 entity.system.home 和 ohos.want.action.home 找入口，mainElement 指向入口时优先用它，否则用第一入口。应用标签落 AppScope/resources/base/element/string.json，显式入口标签落所属模块的 src/main/resources/base/element/string.json。源同名可用同值或沿用目标省略入口 label 时的 app.label 回退，源异名分别用不同资源名。同一限定词与资源组同名时以打包后的 AppScope 值为准。
4. 源应用 label 有哪种实际译名，就在 `AppScope/resources/<限定词>/element/string.json` 用 app.label 的同一资源键分别写入。显式入口 label 同样在所属模块相应限定目录按入口有效源键生成译名。源入口与应用共用键时，从同一次源资源解析结果派生两个目标键的值，独立 label 按各自键取值。只批准了 base 的值只作用于 base。保留 base 回退，源为字面量时写入 base 并以 $string: 引用，无原译名的模板覆写删除或按已批准文本处理。
5. 从此次实际配置引用批量读回应用、入口和快捷方式的 base 及真实语言键，与源合并资源解析结果逐项比较，列出缺限定目录、缺键和错值。脚本生成派生标签直接引用同语言的解析值。值比对失败时同时修正生成值与错误的预期量，断言期待值继续从实际源输入取得。规格和派工说明应用级和入口级各有哪些有值的语言变体。

## 可选检查

- 分别核这次涉及的应用、入口和快捷方式生效文本，至少覆盖 base 回退和一个实际配置语言，核脚手架值是否仍能被选中。

来源支持：7 张卡 · 已知 6 次迁移（部分未记录） · 已知 6 个应用（部分未记录）

## 来源（按需复核）

- [case-224eb9de83aa652829f4](../../store/cases/case-224eb9de83aa652829f4/1c6accbb95b548e17b357f44673488687037364da1317e7c01d09e4b507d3953.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`1c6accbb95b548e17b357f44673488687037364da1317e7c01d09e4b507d3953`
- [case-4f7163b95249e9ede2ca](../../store/cases/case-4f7163b95249e9ede2ca/8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f.json) · 结论：diagnosis, recommendation:3
  卡片版本：`8d4d0d18e9bd68c6ddc5554130ad97c38ea483d147b5bdff45d24a790e1ea78f`
- [case-7b64dd743c1260eb910f](../../store/cases/case-7b64dd743c1260eb910f/298567a76aee47097df89ce461b5d22ce36838d3b34afa1f21008596f2358535.json) · 结论：diagnosis, recommendation:2
  卡片版本：`298567a76aee47097df89ce461b5d22ce36838d3b34afa1f21008596f2358535`
- [case-9e50f3aa8db41be6d2fe](../../store/cases/case-9e50f3aa8db41be6d2fe/3d6143319a7bdfdbada20047728ad910934b06a242c61e2977d6a694908b4125.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`3d6143319a7bdfdbada20047728ad910934b06a242c61e2977d6a694908b4125`
- [case-a7791275ac232a60053d](../../store/cases/case-a7791275ac232a60053d/b451436b2c9fe9cc9f9f1f05c7c9c854643704f4c2a6404f6ac0e2f3a4043f67.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b451436b2c9fe9cc9f9f1f05c7c9c854643704f4c2a6404f6ac0e2f3a4043f67`
- [case-d720656a9811d5cdd419](../../store/cases/case-d720656a9811d5cdd419/47b2a72741e6924104b169093faf60d893dcea195f28fcec5de78e8ccef2fb98.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`47b2a72741e6924104b169093faf60d893dcea195f28fcec5de78e8ccef2fb98`
- [case-d78a91fb9dfa366ec2ee](../../store/cases/case-d78a91fb9dfa366ec2ee/12955eb675ab13f15684178d89c24e3fb02928492792473241c1bd166bde2d3e.json) · 结论：diagnosis, recommendation:2
  卡片版本：`12955eb675ab13f15684178d89c24e3fb02928492792473241c1bd166bde2d3e`
