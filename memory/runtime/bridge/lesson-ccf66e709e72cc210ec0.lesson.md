# 外部拍摄有调用方输出或结果时，实际保存结算后只提交一次 AbilityResult

ID：`lesson-ccf66e709e72cc210ec0` · 版本：1

[本主题](index.md)

## 何时使用

源响应 IMAGE_CAPTURE／VIDEO_CAPTURE，含 setResult 加 finish、调用方输出 URI、内联缩略位图或录像限制。目标只调 terminateSelf、只写 URI 未返回、从广播和停录分别结束，或入口留了质量和输出的 setter 却无人调用。

## 适用情境

用于以 Stage 的 startAbilityForResult 启动的外部拍摄入口、保存出口和录像器。调用方与接收方须已有匹配的 Want 动作、参数、输出授权及结果协议。

## 例外与边界

- 源内部拍摄或调用方未走结果启动时沿真实保存及结束契约。已有同样输出、限制和单次结果时沿用。
- 无调用方可消费的内联图像载荷时，释放临时位图并按取消协议完成。支持双方约定的可传载荷时交付该载荷。

## 原因

Android setResult 可先存后覆盖，由 finish 取当时的码和数据。terminateSelfWithResult 会同时发送结果和结束当前实例，过早调用会让调用方拿到空 URI、丢失取消分支或等不到真实结果。

## 做法

1. 按已约定的拍摄 action 和源各分支列最终的码、载荷、保存与结束顺序。把所有 setResult／finish 来源归到同一个请求的终结函数，媒体发布或广播只做其本职动作。
2. 每次启动把解析后的输出 URI、质量、时长和大小交实际下游。若兼容源 VIDEO_QUALITY，0 和 1 分别选源低档和高档，缺失或越域走源默认。时长按有效录制时间执行。API 18 起可用符合源时序的 AVRecorderConfig.maxDuration（秒），否则在编排器冻结暂停期间的预算并在到限时停录。当前输出 fd 可读大小时，以 fileIo.statSync(fd).size 的实际字节触发共享停录；有严格文件上限的合同在封装完成后再用最终大小确认，超限或无法确认时走失败分支。
3. 调用方已授权且可截断的输出 URI 走调用方 fd 并完整写入，用 AVRecorder 录制时以读写权限打开，将该 fd 作为 `fd://<fd>` 传入配置。停录结算保留该 URI，失败与取消只关闭本方 fd 和清理本方持有的临时产物。无指定 URI 的录像按源标准媒体分支交实际可读成品 URI。
4. 从能接到该请求保存计数或停录已结算的路径发结果，待输出或所需载荷有效才完成成功。写入失败、应有 URI 而为空、用户返回或无法交付内联载荷时走取消。当前代次的唯一出口调用 UIAbilityContext.terminateSelfWithResult，按调用方协议填 resultCode 和需要的 Want。兼容 Android 的合同用成功 -1、取消 0，需回 URI 时填 want.uri。

## 可选检查

- 用指定输出、无输出的录像、内联不可交付和写入失败分别触发；断言每次只有一个结果，外部文件未被接收方删除且质量、时长、大小都进入下游。

来源支持：2 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-7621afac5fee30a13731](../../../store/cases/case-7621afac5fee30a13731/2ade3fdd01461c5e4f873065bd1e346afa5af190779a7155e307793998f58319.json) · 结论：diagnosis, recommendation:3
  卡片版本：`2ade3fdd01461c5e4f873065bd1e346afa5af190779a7155e307793998f58319`
- [case-76fcde297f6a5406e58f](../../../store/cases/case-76fcde297f6a5406e58f/4fe7565a766323ef4f1d2f178dcd030e8db4d702b78336c519b17cf80d48da0d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`4fe7565a766323ef4f1d2f178dcd030e8db4d702b78336c519b17cf80d48da0d`
