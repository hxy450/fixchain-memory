# 源端 Room TypeConverter 以显式 dbValue 表存枚举时，目标编解码照抄该映射，不用枚举序号或 as 恒等转换

## 何时使用

数据层实现阶段，为枚举字段写数据库读写转换（TypeConverter 的等价函数）与 DAO 写入，或接入另一任务产出的模型枚举时

## 适用情境

源端枚举在库里存的是转换器里单独定义的旧编码（dbValue），与枚举声明顺序不同；目标模型枚举由另一个并行任务产出，其数值是否等于库值在写数据层时未经核实。

## 例外与边界

- 源端转换器直接存 ordinal 或 name 时按其实际存法；枚举的线上序列化形态另按 SDK 序列化器处理。

## 原因

用 as number 或枚举序号写库，与源端旧数据和其他读写点的码值错位：已完成的状态被读成别的状态，展示和业务判断随之出错；并行任务的“枚举数值等于库值”只是假设，接线时只改 import 不会暴露它。

## 做法

1. 目标转换函数写出与源端 TypeConverter 相同的显式映射（或调用模型层已有的 dbValue/fromDbValue），让模型枚举数值与库值解耦；不写 as number / as Enum 的恒等转换。
2. 接入并行任务的模型文件时，逐项核对回执里列出的契约假设（如“枚举数值 = dbValue”），不一致就改转换器；grep 同一列的全部读写点（DAO 插入、后台任务更新、实体解析、业务判断），统一按 dbValue 判等，不用 >= 一类阈值。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（java.lang.Enum）；androidx.room room-common 2.0.0、2.2.6、2.3.0、2.4.0、2.8.5 源码包，room-compiler 2.2.6 jar、2.3.0 源码包（取自 Google Maven）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 例外与边界〕安卓 java.lang.Enum 的 ordinal() 是常量在枚举声明里的位置（第一个常量为 0），name() 返回声明里的标识符；在声明中间插入、删除或调换常量会改变其后常量的 ordinal，name 只随改名而变；Enum.valueOf(枚举类, 名字) 找不到同名常量时抛 IllegalArgumentException，名字为 null 时抛 NullPointerException。
- 〔例外与边界〕Room 实体的枚举字段：作用域内有用户写的 @TypeConverter 时（@TypeConverters 写在 Database、Dao、Entity、POJO、实体字段、Dao 方法或其参数上，决定哪些地方能用），Room 用用户转换器，库里存的是转换器返回的值；作用域内没有用户转换器时，room-compiler 2.3.0 起由 Room 内置的枚举转换处理（上一版 2.2.6 没有）：列类型为 TEXT，写入常量的 name，读回按 name 匹配，遇到不认识的字符串抛 IllegalArgumentException。room-common 2.8.5 的 BuiltInTypeConverters 注释写明：没有在 @TypeConverters 里另设 builtInTypeConverters 时内置枚举转换是开启的，优先级低于用户转换器（这个注解 room-common 2.4.0 起才有、2.3.0 没有，2.4.0 的注释与 2.8.5 相同）。
- 〔原因 / 做法第 1 步〕ArkTS 里 as 是类型断言的唯一语法（不支持 <Type>value）：只让编译器按目标类型使用这个值，不改变值本身；运行时真正改变数据类型要用转换函数（如 Number()、String()）。编译期不相关的类型之间不能断言；运行时断言类型与实际类型不符时，调用目标类型特有的方法报运行时错误，访问属性得到 undefined（迁移指南另写：错误的类型转换会导致编译时错误或运行时抛出 ClassCastException）。
- 〔原因 / 做法第 1 步〕ArkTS 里在 number 与数字枚举之间写 value as number、value as 枚举类型 能通过编译，运行时不做任何映射：库里存的整数经这种转换读回后，原样被当成该枚举里数值相等的成员（枚举没写初始值时即声明位置等于该整数的成员）去展示和判断。
- 〔适用情境 / 做法第 1 步〕ArkTS 数值枚举里没有显式赋值的成员自动取递增的数值：从 0 开始，或从上一个显式值继续递增（Custom = 10 之后的两个成员为 11、12）；同一枚举里成员的关联值类型必须一致，字符串与数值混用编译报错；字符串枚举必须给每个成员显式赋值。
- 〔做法第 1 步〕ArkTS 枚举成员只能用编译期表达式初始化，不支持运行期计算的表达式（如 Math.random()）；所有显式初始化的成员类型必须相同（规则 arkts-no-enum-mixed-types，错误码 10605111）。
- 〔做法第 1 步〕ArkTS 数值枚举可以按关联值反查成员名：枚举名[100] 得到成员名字符串（如 'Admin'），按变量反查时文档示例把结果声明为 string | undefined；拿到的是名字字符串，不是枚举值；字符串枚举不支持这种反查。
- 〔做法第 1 步〕ArkTS 对象的属性名不能是数字（规则 arkts-identifiers-as-prop-names，错误码 10605001；字符串字面量和字符串枚举的值可以作属性名），需要按数字键取值时文档给的写法是 Map（new Map<Object, string>() 后 set(2, …)、get(2)）。
- 〔做法第 1 步〕relationalStore 读整数列：ResultSet.getLong(columnIndex: number): number（import { relationalStore } from '@kit.ArkData'，API 9）对 INTEGER、DOUBLE、TEXT、BLOB 列都转成 Long 返回，列内容为空（NULL）时返回 0，其他类型抛 14800000；INTEGER 值超出 Number.MIN_SAFE_INTEGER～Number.MAX_SAFE_INTEGER 时会丢精度（文档建议这种值用 getString 取）；区分 NULL 与 0 用 isColumnNull(columnIndex: number): boolean（值为 null 时返回 true）。
