# 规格需要的值在上游清单或数据源里取不到时，回源码补全或标“待核”，不用端点计数、枚举举例或自拟值收口

ID：`lesson-77ca67f164d77ec63cda` · 版本：3

[本主题](index.md)

## 何时使用

规格提取阶段，依赖 API 清单等上游产物写网络层、鉴权、服务地址等小节时；上游产物缺失、结果被截断，或所指数据源里没有所需值时；为配置模型写“缺字段或缺记录时的回退缺省值”，而输入只给了源码锚、没给值时

## 适用情境

规格模板要求某小节取自上游工具的最终产物（如 api-inventory.json 的 auth_model、common.md），该产物没有落盘，只剩中间文件（如 raw_apis.json）；中间文件只给出键名、标签或计数，没有 host、请求头、错误码等具体值。 也包括 skill 要求先跑 API 清单提取，子代理派发失败后清单从未运行，后续计划的网络层只有一句概述，下游据此自拟基址与路径。 也包括规格基线只列出配置字段与源码锚（如配置模型文件的行范围），没有给出各字段缺省值，规格作者准备自拟一组回退值。

## 原因

用手头的中间文件填模板，小节看起来完整，下游会当成已核事实照写；中间文件里没有的值被计数、枚举举例或脚手架注释顶替。来源中这四处都出自同一个规格作者：它已确认最终清单未生成，仍把网络层标为“数据源已就绪”并删掉待补标记；认证小节没列拦截器注入的公共头，没写凭证取自响应头，把错误码枚举里的一句举例写成踢登条件，只看到地址键名就写下自拟的环境名。下游实现者全部照规格落地，直到用户实机调试才逐项暴露。

## 做法

1. 上游约定产物不在磁盘上时，对应小节保留“待补”标记并在报告里列为阻塞，不以中间文件已就绪收口。
2. 中间文件只给出指针（拦截器路径加 header_write 标签、地址键名、枚举名）时，沿指针读源码，把具体值（头名与格式、各环境 host、码与动作）写进规格；读不到就写“未解析，待核”并注明源文件。
3. 规格写“见某数据源”之前，确认该数据源确实含这些值；查不到就写未核和源码位置，不保留推断值。
4. 写配置对象的回退缺省值时，打开源码锚逐项抄源端模型声明的缺省并附行号；源端缺记录时回退到默认预设的，规格写“回退等同源端默认预设”，不另列一组更保守的值。

来源支持：6 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-0635d764a335bf75e7a8](../../../store/cases/case-0635d764a335bf75e7a8/c6bcc05ffa1e7fdff7f7dfe57084d7a9bf3e54b6ed675a286bb281125353f6db.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c6bcc05ffa1e7fdff7f7dfe57084d7a9bf3e54b6ed675a286bb281125353f6db`
- [case-31852e28af4327a408a3](../../../store/cases/case-31852e28af4327a408a3/a57624b9d72fc6eefc343a63820c1e8ef8b8fb9682e471c90a75d9042244137e.json) · 结论：diagnosis, recommendation:1
  卡片版本：`a57624b9d72fc6eefc343a63820c1e8ef8b8fb9682e471c90a75d9042244137e`
- [case-69bfbfee5841bf8c60cf](../../../store/cases/case-69bfbfee5841bf8c60cf/0fad7dc1cc54955b06bb2e2ade00ddcee3d1ced2b736d494e7ff079b6c71d534.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0fad7dc1cc54955b06bb2e2ade00ddcee3d1ced2b736d494e7ff079b6c71d534`
- [case-6be1461999c00a7fe781](../../../store/cases/case-6be1461999c00a7fe781/9150f1991ef0fbd6378030fc66be16bf45c61a6d52e243e763968c6f19ae6c97.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9150f1991ef0fbd6378030fc66be16bf45c61a6d52e243e763968c6f19ae6c97`
- [case-7478183bbcfea10865d1](../../../store/cases/case-7478183bbcfea10865d1/002dbee7f2c1c68e19839902bf07d56bb177620c9b675d4b93e589d1829aea48.json) · 结论：diagnosis, recommendation:2
  卡片版本：`002dbee7f2c1c68e19839902bf07d56bb177620c9b675d4b93e589d1829aea48`
- [case-b000698af8cbbc664b87](../../../store/cases/case-b000698af8cbbc664b87/020f5c56c6558379d40748300e51dbcdc359a0d4f53ac596667dc1b02740d9e8.json) · 结论：diagnosis, recommendation:1
  卡片版本：`020f5c56c6558379d40748300e51dbcdc359a0d4f53ac596667dc1b02740d9e8`
