# strings.xml 值中任意位置的未转义双引号都剥离，保留转义引号与富文本

ID：`lesson-f3995d66194af6ac8ca7` · 版本：4

[本主题](index.md)

## 何时使用

源 values*/strings.xml 或 plurals 的普通值里有未转义双引号，尤其是句中片段，目标只剥整值首尾引号，或把 `\"` 与未转义引号一起剥掉。源 values*/strings.xml 有跨行文字、反斜杠转义或未转义双引号，目标脚本取 XML 文本再 strip 或做几项 replace，界面出现字面反斜杠 n、缩进或额外引号。源有内联样式元素，或 CDATA、转义文本在调用点送给 HTML 解析，而转换器只取 itertext 或把标签直接交给纯 Text 时也适用。 values-*/strings.xml 或 plurals 中的物理换行紧邻显式转义 \n，或节点一开始就是内联子元素，目标出现多余空行或空串时也适用。

## 适用情境

用于写资源转换脚本并核对每种源语言的实际字符串值。普通无样式文字按编译规则求值，富文本按编译后的分段处理。

## 例外与边界

- 源明确通过双反斜杠表示字面反斜杠，或引号和转义有意保留空白时输出实际字符。含标签及 XLIFF 的条目以各自编译结果为准，勿套普通字符串的 trim。

## 原因

XML 解析得到的是 aapt2 的输入。引号决定空白保留，反斜杠决定字符，省略此层会把源文件排版和转义标记当成用户文案。仅遍历文本节点会丢失区间边界与链接地址，解析两遍则可能把字面标签当作样式。

## 做法

1. 普通值中无论双引号是否在首尾，未被转义消费的 `"` 都是定界符，`\"` 输出字面双引号。源有构建产物时以 aapt2 dump resources 按键和配置取编译文字及占位符；只有 XML 时用对应工具版本编译条目，或用同版样本核转换器，并区分样式、纯字符串和后续解析 HTML 的消费方式。
2. XML 实体和 CDATA 解码后，按文档顺序处理 string 或 plurals/item 的整棵值树，包括所有文本、内联元素和尾随文本。普通条目先按 aapt2 去掉裸首尾排版空白，再从左到右消费转义并切换未转义引号的空白保护状态，引号自身省略且外部排版空白折叠。被引号保护的空白、显式转义空白和字面反斜杠按原词法输出。
3. 按 Android 转义把 \n、\t、\uXXXX、\'、\" 与 \\ 还原到消息值，再用 JSON 序列化器编码。样式资源保存 aapt2 的文本、原区间与属性，可序列化成可逆的标记并编码字面 < 与 &。CDATA 或转义得到的 HTML 字符串留给调用端解析，不在资源转换时剥标签。
4. 交付带样式资源的使用表，逐个消费点标明 Styled、纯文本或 HTML、格式参数及链接是否可点。同一键多种用法都登记。

## 可选检查

- 自己写脚本按键和配置比编译值，样本包括整值包裹、句中包裹、转义引号、连续反斜杠、跨行、真实换行、字面反斜杠 n 和带样式的文本。
- 自己写脚本按语言和资源键批量对照编译值，只看原非空而目标为空、新增连续换行及标记区间不一致的项。原文明确的双换行照保留。

来源支持：4 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-45fda29feaf48460ba4d](../../../store/cases/case-45fda29feaf48460ba4d/fb1be96f369eba6be849548c4c257b6ebb8cc49ab4733da977f1738ba089ce9c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5
  卡片版本：`fb1be96f369eba6be849548c4c257b6ebb8cc49ab4733da977f1738ba089ce9c`
- [case-7456fcf259be55a8834b](../../../store/cases/case-7456fcf259be55a8834b/0fcbb858330dc0692a5ef76947e2ee1aae9990c5195f78148938c87b3ce94fe8.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0fcbb858330dc0692a5ef76947e2ee1aae9990c5195f78148938c87b3ce94fe8`
- [case-bf53fdebb87671d9eba3](../../../store/cases/case-bf53fdebb87671d9eba3/cb56b1662aea796547436b8d3cee96766e78d87283d49a367635d37b39107c2f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`cb56b1662aea796547436b8d3cee96766e78d87283d49a367635d37b39107c2f`
- [case-c2c3a0497bb10ae9aa9a](../../../store/cases/case-c2c3a0497bb10ae9aa9a/337a6de0854264a66fe84ddf25276680916eecc8d4f2a6547cf3c54685778dfe.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`337a6de0854264a66fe84ddf25276680916eecc8d4f2a6547cf3c54685778dfe`
