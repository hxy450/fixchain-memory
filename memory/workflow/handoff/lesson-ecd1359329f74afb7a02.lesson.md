# 构建前置检查中止、只有警告或成功早于改动时，用当前源码的实际编译判定

ID：`lesson-ecd1359329f74afb7a02` · 版本：4

[本主题](index.md)

## 何时使用

横切修改了 ArkTS 调用或资源后，自动入口先做设备检查，尚未启动 hvigor 就中止。也用于输出含 BUILD FAILED、COMPILE RESULT:FAIL 或失败退出却只摘到 WARN、成功后又写源文件、最终构建还在运行。

## 适用情境

用于验收当前待交付源码的编译结论，覆盖静态模式扫描、构建前置校验、正常编译和失败后的重试。

## 例外与边界

- 同一次构建已覆盖最后改动且确实编译受影响文件，成功退出并有明确成功汇总时，按项目规则另记警告。

## 原因

静态模式和设备检查没有运行 ArkTS 类型检查，旧成功也没有覆盖新改动。放行这些结果会把重载错误等编译问题留给下一轮。

## 做法

1. 把本轮实际编译入口、源码范围、进程退出和 BUILD 或 COMPILE RESULT 汇总一起记录。只有静态匹配、设备前置检查中止或构建尚在运行时，把当前源码记为未完成编译。
2. 若仅与编译无关的设备检查挡住入口，改用工程已有的鸿蒙独立构建入口，在同一产品和变体中编译受影响模块。独立构建不可用时记录编译仍阻塞，保留具体前置原因。
3. 汇总或退出失败时留在编译修复。写一条命令从本轮完整日志找 ERROR、汇总及每个错误的文件与诊断，筛不到时看完整失败段和尾部。
4. 修正后等本轮相关写入结束，用覆盖相同模块的实际构建入口重跑。当前源码获得明确成功且进程成功退出后才通过，按项目验收另记警告。

来源支持：5 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-11c15d99c36e52d8aa59](../../../store/cases/case-11c15d99c36e52d8aa59/13cf01300f38651f13dba6e9eab38436d577ff8111953ca3aa037fc488b886af.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`13cf01300f38651f13dba6e9eab38436d577ff8111953ca3aa037fc488b886af`
- [case-50230743abdc791d2a68](../../../store/cases/case-50230743abdc791d2a68/3d973cef77757f7ac91d9a1dd829e9bbb2ee91b1a94cd58570f5734c43852e4b.json) · 结论：diagnosis, recommendation:3
  卡片版本：`3d973cef77757f7ac91d9a1dd829e9bbb2ee91b1a94cd58570f5734c43852e4b`
- [case-5f5a856b7e04d91c8df6](../../../store/cases/case-5f5a856b7e04d91c8df6/1022293315e5d10096ff8b590e372e0de193a15e336419212c60205dc11720fe.json) · 结论：diagnosis, recommendation:4
  卡片版本：`1022293315e5d10096ff8b590e372e0de193a15e336419212c60205dc11720fe`
- [case-6a3dbeed71d0e9f4375f](../../../store/cases/case-6a3dbeed71d0e9f4375f/3b7dc3dafa36f24b0daf15b5e14c911a6a153480deb09470cd81c9f056646aa6.json) · 结论：diagnosis, recommendation:2
  卡片版本：`3b7dc3dafa36f24b0daf15b5e14c911a6a153480deb09470cd81c9f056646aa6`
- [case-f491afb8eb545306056b](../../../store/cases/case-f491afb8eb545306056b/06d732791992d89f4f9b65e37f8ec3c672457e56dd0431d3966a972ce26e742c.json) · 结论：diagnosis, recommendation:3
  卡片版本：`06d732791992d89f4f9b65e37f8ec3c672457e56dd0431d3966a972ce26e742c`
