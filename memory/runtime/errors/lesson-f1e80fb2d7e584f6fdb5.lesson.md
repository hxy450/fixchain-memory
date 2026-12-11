# Kit 失败按结构化错误码分流时，先接受实际数字或数字字符串，再按接口语义处理

ID：`lesson-f1e80fb2d7e584f6fdb5` · 版本：2

[本主题](index.md)

## 何时使用

源 catch 用异常类型确定失败类别、用 getMessage 写用户提示或日志。目标规格仍只列 Java 类或英文消息，实现只在 instanceof Error 为真时读 message，其余直接 String。 用 BusinessError.code === 数字常量分支，定位订阅开关关闭却走通用失败，或已看到日志中 code 是十进制字符串时也适用。

## 适用情境

用于规格和实现承接 Kit 请求的 reject、回调错误参数或抛出值。HTTP 传输错误与 HTTP 响应状态分开处理。

## 例外与边界

- 普通本地 Error 仍取其 message。没有可用结构化字段时保留字符串或安全的文本回退。其他 Kit 的错误码遵循各自 API 契约。
- 源另有取消、受阻或业务码分支时维持顺序与语义。HTTP 返回的状态码继续从响应取值。

## 原因

BusinessError 在文档中提供 code 与 Error 消息字段，设备返回值可能不通过 instanceof Error。先转字符串会丢失详情，按源英文字符串分类会把不同故障归成同类。 类型断言不改变运行值，严格相等会跳过字符串错误码对应的等待、权限或重试分支。

## 做法

1. 在规格映射或既有 catch 找到源异常类型和详情字段，检查目标是否仍用 Java 类型或英文匹配作主判据。对同一 Kit 接口写出错误码、业务类别及详情的取法。 在真值与声明可能不同的 catch 中同时检查原 code 的类型和内容。
2. 共享提取入口先读取结构化 message 与原 code，保留普通 Error 和安全回退。code 是安全整数时直接用，是非空的十进制整数字符串时用 Number 转换并核安全整数，再和该接口的数字常量比较。缺失、对象、空串或非数字走既有兜底。原错误消息和原始 code 可随类目保留给日志或提示。
3. 对 @ohos.net.http request 传输失败先用参考映射目标 code。已约定的无匹配兜底按源业务分支处理，确需文本匹配时仅判断已知目标消息。
4. geoLocationManager 的 on('locationChange') 等路径报告 3301100 表示定位开关关闭。源有等待开关并恢复的分支时，归一后进入等待和重试，权限失败或其它错误按自身分支处理。

## 可选检查

- 用坏 URL、无效主机与超时分别检查业务错误类别和详情，另核 HTTP 错误响应仍走响应状态分支。
- 用数字 3301100 和字符串 '3301100' 走同一关闭开关分支，再核空值和无关码不会进入。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

## 来源（按需复核）

- [case-9bc8a7e60707e7793e5a](../../../store/cases/case-9bc8a7e60707e7793e5a/a7f3c962f799ddbf9e2d8f819ee2c2c9f674550a0906af21a3fa7ae42f5dc975.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a7f3c962f799ddbf9e2d8f819ee2c2c9f674550a0906af21a3fa7ae42f5dc975`
- [case-bae545fb004bef3f5772](../../../store/cases/case-bae545fb004bef3f5772/202dfa20bff6ca2b3221ab25b77223092fe02d509456a14e35dc422c81db15fc.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`202dfa20bff6ca2b3221ab25b77223092fe02d509456a14e35dc422c81db15fc`
