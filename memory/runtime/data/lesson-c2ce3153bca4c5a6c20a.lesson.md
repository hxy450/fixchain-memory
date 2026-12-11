# 源整数或 JSON 按字段拒绝输入时，按同一值域和适配器决定默认、报错或转换

ID：`lesson-c2ce3153bca4c5a6c20a` · 版本：4

[本主题](index.md)

## 何时使用

外部偏好或 HTTP 头的 toLongOrNull、toIntOrNull 被换成 parseInt、Number 或另加正数门，或 DTO 的默认空列表要用于整表替换时也命中。 源 Kotlin 对可空报文用 ?.、对文本用 toIntOrNull 或用 kotlinx.serialization 解码必填媒体描述，目标只防 undefined、用缺符号或值域检查的正则，或 JSON.parse 后直接 as。 ArkTS 手写 fromJson 从宽类型 JSON 取值后用 `(value as T) ?? 默认值`，或源 Gson 默认适配器、真实响应或随包 JSON 接受不同标量，目标却只按 typeof 过滤或把 String 字段写成 number。

## 适用情境

用于手写响应壳、模型及预置数据的字段解码，包括源只有强类型实体而目标确实需要另建 JSON 入口的情况。JSON 输入类型、模型输出类型和缺键、显式 null、类型不符分别有自己的合同。

## 例外与边界

- 每个字段的自定义适配器、必填判定和领域校验仍按原顺序执行。严格 JSON number 或纯字符串合同沿用严格读取。
- 需逐位比较或回传的整数标识、数字字面形式，在第一次普通 JSON 解析前保留原文或无损值。
- Gson 内置流式适配器规则仅用于该路径，JSON 树、自定义适配器和 Android org.json getter 按各自入口的空值和转换规则处理。
- 源没有 JSON 入口且目标无真实调用需要时沿用强类型模型。已按实际字段合同验证并处理失败的边界沿用。

## 原因

宽类型输入经断言后仍可携带原始值，`??` 只处理 `null` 和 `undefined`。只按模型声明的类型接收又会拒绝已约定的替代表达，导致类型不符的值进入界面或合法记录无法加载。

## 做法

1. 整数前缀被放行、有效零被当成失败时按第 7 步。默认空 DTO 会全量更新时按第 8 步。 从源 Bean、实际适配器、真实报文或随包文件定各字段的输入形态、输出类型及缺键、null、类型不符的结果。发现 `as T` 加默认、严格检查挡住合法形态或重复模型写错类型时，恢复统一模型类型，然后按字段分别用严格验证或已约定的转换；没有样例时以已确认的源适配器为准。只防 undefined、只匹配无符号数字或把 JSON 直接断言为必填对象的媒体入口，分别按第 7、8 步补齐。
2. 严格字段取值后先用对应 `typeof` 检查 number、boolean、string 这类基元，合法值直接赋给字段。输入合同要求已有类实例时用 `instanceof` 守卫，普通 JSON 对象按字段校验并构造模型。
3. 缺键、显式 null 和错型分别走合同规定的保留空值、默认或报错。确需补自己的 fromJson 时，把三种结果写清，已约定错型使用字段默认值时让类型守卫失败落到该默认值，必填字段走解码错误。
4. 以 Gson 默认流式 String 适配器为契约时原样收 JSON 字符串，布尔转换为 true 或 false 文本，数字按源适配器的数字文本语义转换，格式重要时从词法层保留需要的原文。null 和缺键沿字段原有可空性、初始化与实际适配器处理。
5. 以 Gson 默认流式 int 或 Integer 为契约时，JSON 数字及字符串按源 nextInt 规则，先按带符号十进制 32 位整数解析，必要时按源 Double 读取形态解析，再仅接受转成 32 位整数后数值相等的值。遇到溢出、非整值或不匹配类型保留源错误语义。
6. 源资产或接口只约定有限数值及其十进制字符串时，接收有限 JSON number 或非空、符合约定语法且转换后有限的数字字符串，其余报解码错误。只有字段合同承载嵌套 JSON 文本时才解析其内部结构并校验。
7. 源可空媒体字段只在有值时调用函数，目标同时处理缺键 undefined 和显式 null。源 toIntOrNull 的 ASCII 数字元数据按可选正负号与十进制数位整串解析，超出 −2147483648 到 2147483647 或输入非法交 null；源允许其他数字字符时保留 Kotlin/JVM 的数字映射。 toLongOrNull 扩到有符号 64 位，超出安全整数的合法值以 BigInt 或精确十进制表示比较。零、负值各走源分支。解析出零且源码随后加一秒时保留该计算。
8. kotlinx.serialization 的媒体描述或其他对象按原 serializer、配置及模型检查必填键与类型，缺少无默认值的必填字段或非空字段接到 null 时走原解析失败。按配置分别处理默认、可空及未知键。 若响应进入全量替换，必需字段和容器及成员形状先按实际适配器一次校验。任何无效响应走源解码错误且不提交本地替换。源缓存反序列化异常用空缓存时亦按原边界回退。

## 可选检查

- 用真实响应壳和资源的完整记录验证接受形态和输出类型，再给本次改动的字段传缺键、显式 null 和错误类型，例如给数值字段传非数字字符串。核实际页面用同一模型，合同允许的数字字符串仍按约定语法处理。
- 用带尾随字母的整数、零、Int 与 Long 边界，以及自定义字段收到数字而要求文本的 JSON，分别比较源失败和成功分支。无效整表响应后保留旧数据。

来源支持：7 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-7eac25f956de5c81e8f8](../../../store/cases/case-7eac25f956de5c81e8f8/9283ffdd45774ecf042e2493def044910018878d49ebde64cb075aadc37448a9.json) · 结论：diagnosis, recommendation:5
  卡片版本：`9283ffdd45774ecf042e2493def044910018878d49ebde64cb075aadc37448a9`
- [case-7eb907f6ed073fe3b558](../../../store/cases/case-7eb907f6ed073fe3b558/6cf1c95e0322499dbba90a974bba505f9f4fc45aabf6eacc8c9c824a359dc2d2.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`6cf1c95e0322499dbba90a974bba505f9f4fc45aabf6eacc8c9c824a359dc2d2`
- [case-853ca988d9a2683b1c8d](../../../store/cases/case-853ca988d9a2683b1c8d/9481017a4a478ff69e2b3212fc23467ff3598149ba121d6de3e300271444d53d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`9481017a4a478ff69e2b3212fc23467ff3598149ba121d6de3e300271444d53d`
- [case-c9f068102d7b9057938e](../../../store/cases/case-c9f068102d7b9057938e/dfe948af75e0f1c102fa7d2444c640253b28a02af635ad7f4efaaf9e01ef20ed.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`dfe948af75e0f1c102fa7d2444c640253b28a02af635ad7f4efaaf9e01ef20ed`
- [case-d039f1148c72f9d6e2ad](../../../store/cases/case-d039f1148c72f9d6e2ad/e6302fcef96cc832e756a06c9434cf5e3eef271e3b3ca7f56c3c0de15d8532a2.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e6302fcef96cc832e756a06c9434cf5e3eef271e3b3ca7f56c3c0de15d8532a2`
- [case-dfd68051bcdcc94eba9f](../../../store/cases/case-dfd68051bcdcc94eba9f/07a5310040b53c84865c2afcdfe94396e276549a1c5ea8d94f07ee774232607a.json) · 结论：diagnosis, recommendation:7
  卡片版本：`07a5310040b53c84865c2afcdfe94396e276549a1c5ea8d94f07ee774232607a`
- [case-ef3f002672e7158de02c](../../../store/cases/case-ef3f002672e7158de02c/fe8d555431fa5932bbbfd1d854c43b4e78ac0454237c0c0486b8e3bfb317c2c2.json) · 结论：diagnosis, recommendation:4
  卡片版本：`fe8d555431fa5932bbbfd1d854c43b4e78ac0454237c0c0486b8e3bfb317c2c2`
