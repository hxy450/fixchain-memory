# ArkTS 修 throw 时先看调用者是否按原生 code 分流，保留取消与结构化失败

ID：`lesson-bd0c22a5b47635fc4baa` · 版本：2

[本主题](index.md)

## 何时使用

源或契约把取消的任务与应上报的失败分开，目标 ArkTS catch 在失败分支直接 throw 捕获变量，或者将字符串、数字或返回类型未约束的值用作 throw 表达式。 捕获 Kit 失败后因 arkts-limited-throw 包装为 Error，而外层仍按 BusinessError.code 分流时也适用。

## 适用情境

用于 ArkTS 严格类型检查的同步与异步失败传播，包含外层会根据原生错误字段决定降级、拒绝或重试的调用。

## 例外与边界

- 现有 throw 操作数已确定为 Error 或其派生类实例，且携带调用方需要的字段时直接传同一实例。
- 源有独立取消、忽略或恢复动作时保留该出口。

## 原因

ArkTS 的 throw 只接收 Error 或派生类实例。Kit 的拒绝值在运行时可能是携带 code 的普通对象，String(error) 会丢掉外层依赖的原生错误字段。

## 做法

1. 先判 catch 是否实际处理取消或恢复，及下一层是否读取 code、message 或 data。内层 catch 只重复抛出而外层已接该调用的同步异常或 Promise 拒绝时，移除内层 catch，使外层直接处理原失败。
2. 必须保留本层处理时，取消、忽略、恢复仍走原分支。必须继续 throw 时，已是 Error 的值沿用原实例。对结构化 Kit 对象先取 code、message 和原合同所需的 data，再用有这些字段的 Error 派生类携带，调用方按同一字段合同识别。普通字符串、数字或无结构的返回值转成含原消息的 Error。
3. 在最外层分类时直接读取可用结构化字段，按发生失败的接口解释 code。普通 Error 读 message，缺字段时才用安全文本回退。

## 可选检查

- 给实际失败出口传一个不是 Error 实例但带业务码的对象，核取消、原码降级与通用失败分别走各自分支。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-66a9e92f9e43a45bdf41](../../../store/cases/case-66a9e92f9e43a45bdf41/64e8def15ccb5e1a3a5a6bbe53c1d6a35429cb8d96326d6ca0d50e6057c0d6a9.json) · 结论：diagnosis, recommendation:4
  卡片版本：`64e8def15ccb5e1a3a5a6bbe53c1d6a35429cb8d96326d6ca0d50e6057c0d6a9`
- [case-7da8b355891030ab0ada](../../../store/cases/case-7da8b355891030ab0ada/e6be8a04ed9e23e71666c989b05f838c659d80abab9ce4eedab885e809c5a86d.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`e6be8a04ed9e23e71666c989b05f838c659d80abab9ce4eedab885e809c5a86d`
