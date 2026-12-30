# 显示值按源端渲染它的 UI 代码与格式资源生成：换算系数、小数位与标签拼接不凭字段名、单位标签或模型原始字段推算

ID：`lesson-5fc46058fde23b7a204d` · 版本：3

[本主题](index.md)

## 何时使用

功能实现与接线阶段，把运行态模型字段（字节计数、速率、接口类型与地址标志）接到统计卡、地址行等显示文本与图表序列时；规格提取阶段为这类显示对接点写契约时

## 适用情境

源端模型字段带量纲或分项标志（BytesPerSecond、completedBytes、interfaceType 加 isPrivate/isLinkLocal），界面再由另一个 UI 文件用格式化函数、NumberFormat 或格式串资源（如 "%1$s (%2$s)"）换算、取整或拼成显示文字；目标派工或页面壳只给出 bps、sentMb、networkLine 一类简写字段名或单个字符串槽位。

## 原因

字段名和标签只说明显示什么，不说明怎样换算：字节/秒配 Mbps 标签要先乘 8，按 1_000_000 算的 MB 是 10^6 字节而不是 MiB，NumberFormat 的 maximumFractionDigits 不补尾零而 toFixed 会补；网络说明由类型标签与地址类别经格式串组成，模型里附带的接口名只是原始字段。不打开渲染代码就会写出量级差 8 倍、小数位与前缀都不对的显示，编译与结构检查发现不了。

## 做法

1. 写显示表达式前打开源端渲染该字段的 UI 代码（输入或页头注释点名的锚点优先），逐项抄出换算式、取整规则和格式串，再写目标表达式；汇总文本、图表序列与逐行显示用同一换算。
2. 写换算前核三项：源字段量纲（BytesPerSecond 是字节/秒）；标签单位（Mbps 为 10^6 比特/秒，源端按 /1_000_000 算 MB 时就是 10^6 字节，不用 1048576）；小数规则（NumberFormat/DecimalFormat 的 maximumFractionDigits 是最多 N 位、不补尾零（尾零只补到 minimumFractionDigits 位，它来自 setMinimumFractionDigits、DecimalFormat 模式小数点后 0 的个数（如 "#,#00.0#" 至少 1 位）或货币格式器按货币调整的位数，源端有这几种设定就照补；源端没调 setRoundingMode 时按 HALF_EVEN 舍入），不用 toFixed(N) 代替；同一组统计里不同字段可能用不同格式器，如帧率用整数格式）。
3. 源端用格式串资源拼标签时，目标格式化同名资源（含前缀与换行），模型里的接口名、枚举原值不直接显示；目标平台缺某个分项（如逐接口类型：@ohos.net.connection 只能按处于连接状态的网络（NetHandle）取网卡名和承载类型，不在其中的网卡取不到）时，沿用源端的回退推断规则（如按接口名前缀推断类型、回环优先）生成同一语义，不以原始字段顶替。
4. 规格或派工把显示值交给其他单元回填时，在对接点写明量纲、换算系数、小数位与格式资源，或把源端 UI 格式化文件列入可读范围，不只写 bps、network 这类简写。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-3a3ed1716b58b75b605f](../../../store/cases/case-3a3ed1716b58b75b605f/872ca1904b98c225839214aebb48916fde3ce5049a3dde8efcecb856461b061a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`872ca1904b98c225839214aebb48916fde3ce5049a3dde8efcecb856461b061a`
- [case-5071b2d0a6e48e567840](../../../store/cases/case-5071b2d0a6e48e567840/4471970c7b9b11b0cc29d1b9e460e230670d43c5bd6a6ffb2b689a1aed7fe736.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4471970c7b9b11b0cc29d1b9e460e230670d43c5bd6a6ffb2b689a1aed7fe736`
- [case-9c2ffd5a7f6d86fda16d](../../../store/cases/case-9c2ffd5a7f6d86fda16d/acea728e833f3739651e87eee78aee40317a75f027c46fead3b661e7d2ca564d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`acea728e833f3739651e87eee78aee40317a75f027c46fead3b661e7d2ca564d`
