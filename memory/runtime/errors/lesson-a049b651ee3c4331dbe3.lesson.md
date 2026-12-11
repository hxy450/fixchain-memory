# 服务或 ViewModel 新增错误诊断且工程使用 HiLog 时，复用域、标签和级别

ID：`lesson-a049b651ee3c4331dbe3` · 版本：1

[本主题](index.md)

## 何时使用

ArkTS 迁移在服务、ViewModel 或入口的失败分支新增生产日志，入口或项目约定已使用 HiLog，当前 catch 用 console.error 或 console.log 拼接异常。

## 适用情境

用于实现业务失败、资源释放失败或明确要求记录的缺省处理分支。保留该分支原有控制流。

## 例外与边界

- 源端静默且迁移契约也无需新增诊断时，保留原来行为。已有采用同一域、级别和隐私规则的项目日志封装时可沿用。

## 原因

HiLog 用级别、domain 和 tag 组织与过滤记录。直接写 console 的诊断没有设置项目所需的域和标记，现场按项目标签排查时可能找不到释放失败或业务错误。

## 做法

1. 当错误分支需要记录且工程入口或日志封装已用 HiLog 时，复用该封装，或从 @kit.PerformanceAnalysisKit 导入 hilog，使用同一业务域分配及能标出当前类或动作的短 TAG。项目尚无域划分时，在 0x0 到 0xFFFF 选应用自己的域。
2. 普通运行失败用 hilog.error(DOMAIN, TAG, '固定上下文: %{public}s', 已确认可公开的字符串)。异常对象或消息未经脱敏时用 %{private}s 传 String(error)，固定上下文仍可见。
3. 同一生产诊断约定下按已有严重度选方法，明确降级但能继续用 warn，致命失败且契约要求标记为 FATAL 用 fatal。调用只负责记日志，原回收、返回或继续上抛照业务契约执行。

## 可选检查

- 自己写脚本批量找本次改动 .ets 文件的 console.*，只看落在目标生产诊断分支的命中并核当前级别、domain 和 tag。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-2b82a569104ca26f84ae](../../../store/cases/case-2b82a569104ca26f84ae/f1850eb1032b509abdc74d54d07eb436c4dd08567fb70c7ba3e9ab984d43cf5d.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`f1850eb1032b509abdc74d54d07eb436c4dd08567fb70c7ba3e9ab984d43cf5d`
