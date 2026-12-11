# 把 BufferedReader.readLine 迁成整串解析时，保留 LF、CR、CRLF 和 EOF 行语义

ID：`lesson-6329b6d7dcc7e59d75e8` · 版本：1

[本主题](index.md)

## 何时使用

源用 BufferedReader.readLine 循环解析 SQL、配置或别的逐行文本，目标准备 split，或者只有 CR 的输入在目标变成一整行、CRLF 双算、尾部多一行。

## 适用情境

用于读入完整字符串后复刻 Java readLine 的上层解析。行注释和空行仍按原解析器的规则处理。

## 例外与边界

- 源按字节或指定的单一记录分隔符处理数据时，沿用该格式。已有逐行读取能按相同边界交付时沿用。

## 原因

readLine 识别三种换行并移除终止符。按 LF 单独切分会让 CR 行里的后续语句落到前一条行注释或错误的语句边界。

## 做法

1. 源逐行读法允许 LF、CR、CRLF 时，以现有样本的 file 或十六进制检查确认实际行尾。有整串 split('\n')、未优先匹配 CRLF 或保留末尾人工空段时，从切分处修正。
2. 非空输入用 /\r\n|\r|\n/ 切分。若原串以行终止符结尾，移除 split 产生的最后一个空段；空串返回零行。保留中间空行、EOF 前未终止的末行及源注释规则。

## 可选检查

- 用 LF、CR、CRLF 和混合文本对照行序，再覆盖空串、连续空行、最后有或无终止符及行注释。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-bbb6bcf0a09493406de9](../../../store/cases/case-bbb6bcf0a09493406de9/21a32e8e2f659dec5dc8a1982ba4cec150ff0dddab1577f972cec3d0a8b6d17a.json) · 结论：diagnosis, recommendation:4
  卡片版本：`21a32e8e2f659dec5dc8a1982ba4cec150ff0dddab1577f972cec3d0a8b6d17a`
