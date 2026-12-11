# 源清单标签引用有译名时，按实际应用和入口分别生成各语言资源并从源值读回比对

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
