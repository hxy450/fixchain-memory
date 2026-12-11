# 源用单调时钟推进动画或计算时距时，按休眠口径和单位映射 ArkTS 时钟

ID：`lesson-b4d4128784feaf35c55d` · 版本：1

[本主题](index.md)

## 何时使用

源帧间隔、动画进度、超时或计时差使用 System.nanoTime()、SystemClock.uptimeMillis() 或 elapsedRealtime 系列，目标规格写成 Web performance.now()，或编译修复后改成 Date.now()。

## 适用情境

用于选择 ArkTS 规格和实现的时钟，包括替换当前 SDK 未导出的时钟接口。原点、是否包含深度睡眠、运算单位须与实际消费者相容。

## 例外与边界

- 源使用可校时的 UTC 时间做日期显示、保存时间戳或与服务端时间比较时继续使用墙钟。已有等效单调时钟时沿用。
- 低于 API 10 的项目需要按同样的休眠口径、精度和 SDK 实际声明选择替代。暂时没有等效接口时把映射标为阻断。

## 原因

墙钟可随校时跳变。把它接进单调差值会使动画倒退、瞬移或使超时误触发，混用包含与排除深睡的时钟会改变恢复后的进度。

## 做法

1. 读差值两端的来源和消费者。Android System.nanoTime()、uptimeMillis() 对应排除深睡的 ACTIVE，elapsedRealtime()、elapsedRealtimeNanos() 对应包含深睡的 STARTUP。目标写成未导出的 performance.now() 或墙钟时，在规格和实现中换成同口径的 SDK 时钟。
2. API 10 起从 @kit.BasicServicesKit 导入 systemDateTime，调用 systemDateTime.getUptime(systemDateTime.TimeType.ACTIVE, true) 得活跃纳秒，含深睡用 TimeType.STARTUP，纯毫秒计数用 false。源按纳秒计时、目标按毫秒推进时，用同一包装换算或把纳秒差除以 1_000_000。
3. 初始化、每帧差值和重同步都走同一个时钟及单位。

## 可选检查

- 对照一条正常推进和一条源会重新设基线的路径，核差值两端用同一时钟，并核计时逻辑已脱离墙钟。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-abb1f63235ed950c4841](../../store/cases/case-abb1f63235ed950c4841/f5b824a9ef757f00ab0eb7c877fdd33947c2fdd54420510962728ba20a259f79.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f5b824a9ef757f00ab0eb7c877fdd33947c2fdd54420510962728ba20a259f79`
