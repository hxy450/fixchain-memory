# Android string-array、integer-array 或 plurals 进入 Stage 时，按目标类型写每一项

ID：`lesson-7cebd801af6faa68d331` · 版本：2

[本主题](index.md)

## 何时使用

XML 数组或复数经批量脚本进入 element JSON，strarray 仍是纯字符串列表、`@string/` 原样出现在项内，或转换器把三类数组统一包成同一种结构。 成品弹层从 getStringArrayValueSync 直接显示条目，出现裸引用或语言切换不生效，也适用。

## 适用情境

用于生成 base 及语言限定的数组和复数。源中写成数字的字符串仍按 string-array 的字符串语义保留，条目按原顺序生成。

## 例外与边界

- 保留已等效的限定内容。缺真实语言变体且无逐键产物要求时使用 base 回退。流程确需镜像时复制已按目标结构编码的条目。

## 原因

打包按资源组检查数组成员类型。Android 资源引用也不会因进入 JSON 自动变成 Stage 引用。只验键数会把有坏项的 base 原样传播到各限定目录。

## 做法

1. 按源资源类型分支。`string-array` 写成 `strarray` 的 `[{"value":"文本"}]`，`integer-array` 写成 `intarray` 的裸 JSON 成员列表，整数字面量直接写整数，`plurals` 写成 `plural` 的 `[{"quantity":"other","value":"文本"}]`，其中 quantity 保留实际类别。先修正纯字符串 strarray 或误包对象的 intarray。
2. 字符串项引用已有同义资源时先用目标结构写 $string:名，只有目标打包和当前读取端都交实际文案才直接展示。整数型引用在目标已定义同义整数且读回为原值时可用裸 $integer:名 字符串成员。其他引用按源配置展开为所属数组的字面值，解析失败登记缺口。整数字面值保持整数，数字形状的 string-array 仍作文本。
3. 按实得语言限定写条目。镜像之前自己写脚本按资源组检查成员形状、顺序和引用类型，列出未改写的 Android 引用以及不存在的目标，只处理命中。
4. 已有兼容包刻意保留 @string/名时，在资源映射中写明所有消费端共用解析器。先用当前模块 ResourceManager.getStringArrayValueSync 读取，再逐项去掉已约定的前缀，以 getStringByNameSync(名) 解析实文。若打包接受的 $string:名 在读取端仍是引用，同样在统一入口解析，或生成每个实际语言的字面值。普通文本与内部选项值按原顺序传递。

## 可选检查

- 从实际弹层的数据入口读两种语言下含引用和字面值的数组，看到本地化文本，内部值及次序仍一一相配。
- 对采用目标整数引用的数组，确认编译命中已定义的目标项，实际消费处按原顺序读回整数。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-66bbb9dcd4568f498efa](../../../store/cases/case-66bbb9dcd4568f498efa/a668b37585e092e10f862a75cefefce50ae7d604fbfea6e2d82f302822a41ab1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a668b37585e092e10f862a75cefefce50ae7d604fbfea6e2d82f302822a41ab1`
- [case-a0ce76f2b62e29f7e625](../../../store/cases/case-a0ce76f2b62e29f7e625/685a7008b68cbb1654bdc78ced08355677ac078b506b6128ce591e666fef9692.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`685a7008b68cbb1654bdc78ced08355677ac078b506b6128ce591e666fef9692`
