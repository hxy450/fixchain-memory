# Windows PowerShell 5.1 读取 UTF-8 中文规格、账本与源码要显式 -Encoding UTF8；回执出现乱码就当作没读

ID：`lesson-6a3a7f46c8fec282affa` · 版本：3

[本主题](index.md)

## 何时使用

规格提取、切片实现与接线阶段，在 Windows PowerShell 5.1 下用 Get-Content/Select-String 读取功能规格、决策账本或中文注释源码时；诊断与返修时据读取回执判断代码结构时

## 适用情境

迁移工程的规格、决策账本、计划与源码为 UTF-8（无 BOM）且含中文；读取者在 Windows PowerShell 5.1 中不带编码参数读取，回执里中文段落变成成片乱码，AC 编号、方法名、路径等 ASCII 片段仍然可读，含中文注释的代码行可能与下一行连在一起。

## 原因

Windows PowerShell 5.1 的 Get-Content/Select-String 默认按系统 ANSI 代码页解码无 BOM 的 UTF-8 文件，中文条款变成乱码而 ASCII 标识照常显示，读取者容易以为已经读到了条款。来源为同一应用的多次切片实现：实现者读到的功能规格中文正文均为乱码，只凭 AC 编号与方法名实现，漏掉了“成功后才写缓存”“先授权再定位、拒绝不能静默”“登录成功后重载任务数据”等只写在中文正文里的条件。同样的误解码还会吞掉中文注释行尾的换行，使下一行代码显示在注释后面；另一应用的返修者据此误判权限判断“被乱码注释吞掉”，按合并后的行写的补丁找不到上下文。

## 做法

1. 在 PowerShell 5.1 中读取文本一律带编码：Get-Content -Raw -Encoding UTF8、Select-String -Encoding UTF8；批量读取前也可先设置 $OutputEncoding = [Console]::OutputEncoding = [Text.UTF8Encoding]::new()。
2. 回执里出现成片乱码时，把该文件视为未读，用 UTF-8 重读后再据此实现；不要凭可读的 AC 编号、方法名推断条款内容。
3. 乱码回执里代码看似并入注释行时，先用 UTF-8 重读，或以 analyzer 行号、补丁上下文核对原文件的行结构，再判断代码是否真被注释。

来源支持：5 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-3cc99a6c512ab85ed874](../../../store/cases/case-3cc99a6c512ab85ed874/34cbb8233c4921f9bf18146c67fa0083a656274dc7efde2bd4a8c5f4ed40fd32.json) · 结论：diagnosis, recommendation:4
  卡片版本：`34cbb8233c4921f9bf18146c67fa0083a656274dc7efde2bd4a8c5f4ed40fd32`
- [case-46ac36102451125de693](../../../store/cases/case-46ac36102451125de693/a3c5b176f0e9a38537e62ae32a6f131d6cd2c6a5308645327b44659e5a2a503d.json) · 结论：diagnosis, recommendation:3
  卡片版本：`a3c5b176f0e9a38537e62ae32a6f131d6cd2c6a5308645327b44659e5a2a503d`
- [case-8c249997059a2524ea7b](../../../store/cases/case-8c249997059a2524ea7b/9f3dd6caad0337961c0b6cd6de966bc043c2aaf7c3f828916b1e640473e33889.json) · 结论：recommendation:3
  卡片版本：`9f3dd6caad0337961c0b6cd6de966bc043c2aaf7c3f828916b1e640473e33889`
- [case-ca8dec09be8655edbb02](../../../store/cases/case-ca8dec09be8655edbb02/233aac54915851c21934371acb85c20b970c7783216687b53361f50527e9b1b4.json) · 结论：recommendation:7
  卡片版本：`233aac54915851c21934371acb85c20b970c7783216687b53361f50527e9b1b4`
- [case-fa7bbda457517260efc4](../../../store/cases/case-fa7bbda457517260efc4/d39b4716c842b808a24884332b3a0c9cf76450e7070e7eb4b1c452005db1d53c.json) · 结论：diagnosis, recommendation:5
  卡片版本：`d39b4716c842b808a24884332b3a0c9cf76450e7070e7eb4b1c452005db1d53c`
