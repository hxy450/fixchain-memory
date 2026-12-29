# 源端用 is 标记接口决定是否生成某节内容时，目标换成判定函数或实现类判断，不因无法 instanceof 省掉

## 何时使用

界面与业务实现阶段，把按传感器或对象类型拼装内容的源函数翻译到 ArkTS 时

## 适用情境

源函数首部或分支用 if (x is 某标记接口) return（Kotlin 空 interface）决定是否生成某一节；目标语言不能对接口做 instanceof，按 class 名检索也找不到承接物。

## 原因

找不到同名类时这类判断容易被静默省掉；不影响编译，只在该类型的对象上多出源端不显示的内容。

## 做法

1. 按接口名本身全工程检索（不只搜 class 名），找到目标里的判定函数就复用；没有就按源端实现该接口的类清单写一个判定函数。
2. 早返回只决定某一节时，调用方在该节之后仍执行的拼接（如空行）照源端保留。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕ArkTS 的 interface 只是类型、运行时没有对应的值：写 x instanceof 某接口 会编译报错（'{0}' only refers to a type, but is being used as a value here），instanceof 右边要写类。
- 〔做法第 1 步〕ArkTS 不支持 is 类型谓词（arkts-no-is，错误级）：返回类型不能写成 arg is Foo；判定函数返回 boolean（参数可写 Object），函数体用 instanceof 判断，调用处在 if 分支里再用 as 转成目标类型。
- 〔做法第 1 步〕instanceof 沿原型链匹配：子类实例对它的父类判断为 true；接口类型的变量可以用 instanceof 判出具体实现类，然后用 as 转换。
- 〔适用情境〕ArkTS 不支持 in 运算符（arkts-no-in），不能用 '字段名' in obj 代替类型判断。
- 〔做法第 1 步〕ArkTS 的类只支持单继承（只能 extends 一个父类），可以 implements 多个接口；只有接口能被 implements，类不能被 implements（arkts-implements-only-iface）。
