<!-- lesson-20df1afd4dca54b5521b · 由 lesson-94a3f7a5ec5ad8f8a3e8 那组卡重新归并 · 新建 -->

# Android 数组与复数按 element 项类型输出，文案数组解析 @string/ 引用

## 何时使用

批量转换 Android values XML，或给 ArkUI 弹层、列表接入引用型字符串数组时。

## 适用情境

源端以 string-array 装普通字符串、数字字符串或 @string/ 文案引用，也可能用 integer-array 或 plurals。目标脚本直接输出解析得到的标量列表，或已写成对象项却把 @string/ 原样交给弹层、列表的资源读取帮助函数。

## 例外与边界

- 源数组的字面文案、数字字符串及用于选择回写的 entryValues 各自保留原语义。旧资源中的 @string/ 只在源项确为引用且转换时明确保留标记的那组数组上解析。
- 源端使用 obtainTypedArray 读取混合类型的 `<array>` 时，按调用点承接各项类型。

## 原因

XML 的条目类型、资源引用与 element JSON 的项结构是两层规则。编译器会拒绝错误的项结构，但普通字符串里的 Android 引用拼写会装包为字面量，经数组读取后直接进入可见文案。

## 做法

1. 对照源 XML 标签与目标 JSON，string-array 或 plurals 输出成标量列表时补齐对象项，integer-array 被包成对象项时恢复为整数数组。目标文案数组里仍有源 @string/ 引用时处理第 3、4 步。
2. string-array 写 strarray.json 的 `[{"value":"文本"}]`，包括数字字符串。integer-array 的字面项写 JSON 整数，`@integer/名称` 写为指向已定义整数键的 `"$integer:名称"`，plurals 写 `[{"quantity":"other","value":"文本"}]` 并保留原来的数量分支。
3. strarray 项引用同模块字符串时，在 string.json 保留各语言取值，并把 @string/名称 写成 `{"value":"$string:目标键"}`。没有可引用的目标键时，按源端各语言解析出的文案填值，限定目录只写实际需要的覆盖，保留数组顺序与选择值。
4. 既有 strarray 按工程约定保留 @string/ 标记时，给各消费方登记解析义务。Stage 模型 API 10 起，共享读取函数用相应模块的 ResourceManager 调用 `getStringArrayValueSync($r('app.strarray.名称').id)` 或 `getStringArrayByNameSync(名称)`，只对登记的引用项去掉前缀，用映射后的键调 `getStringByNameSync` 后按原顺序显示，缺键在交付前补齐。
5. 自己写脚本批量校验 base 与限定目录的项结构、引用类型和目标键，生成或复制限定目录前先检查将被复制的数组，只看脚本报出的项。用默认语言和一个有译文的语言逐项核对实际文案、顺序与选择值。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1，另核 AOSP android-16.0.0_r4。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 原因 / 做法第 1、3 步〕Android 从 string-array 取字符串或样式文本数组时逐项解析资源引用，框架 ListPreference 使用 entries 作为显示文案，选中条目时按同一下标从 entryValues 取持久化值。
- 〔例外与边界 / 做法第 1 步〕Android Resources.obtainTypedArray 读取可包含不同类型的数组并返回 TypedArray。
- 〔原因 / 做法第 1、2 步〕strarray 的 value 直接写纯字符串数组时，资源编译会在数组子项报 Config Error，要求对象类型。
- 〔做法第 2、5 步〕HarmonyOS strarray 的 value 子项是含字符串 value 的对象，intarray 的 value 子项是 JSON 整数或已定义的整数引用字符串（如 $integer:名称），intarray 的对象子项与无引用语法的数字字符串会被资源编译器拒绝。
- 〔做法第 2、5 步〕HarmonyOS plural 的 value 子项是带 quantity 和字符串 value 的对象，纯字符串子项或缺 quantity 的对象会被资源编译器拒绝。
- 〔原因 / 做法第 3、4、5 步〕同模块 strarray 项写 $string:名称 时，资源编译器把有效字符串引用链接为字符串 ID，缺定义或错用颜色资源类型会报错，写 Android 拼写 @string/名称 时，该项作为原样字符串进入打包资源。
- 〔原因 / 做法第 3、4 步〕OpenHarmony 资源管理的按 ID 与按名称字符串数组读取共用逐项解引用，已链接的字符串引用取得匹配配置的字符串值，普通字符串在常规语言配置下保留文本。
- 〔做法第 4、5 步〕Stage 模型同模块的 ResourceManager（类型可用 import { resourceManager } from '@kit.LocalizationKit'，实例取 Context.resourceManager）自 API 10 提供 getStringArrayValueSync(resId: number): Array<string> 和 getStringArrayByNameSync(resName: string): Array<string>，getStringArrayValueSync(resource: Resource): Array<string> 自 API 10 支持，自 API 20 废弃。
- 〔做法第 4、5 步〕ResourceManager（类型可用 import { resourceManager } from '@kit.LocalizationKit'，实例取 Context.resourceManager）自 API 9 提供 getStringByNameSync(resName: string): string，同模块按裸字符串资源名同步取值，名字无效或资源找不到会抛错。
- 〔做法第 3、5 步〕HarmonyOS 按当前配置先匹配限定词目录，缺少匹配目录或该目录没有该键时回落 base，因此同名文案可以由语言限定目录提供不同取值。
