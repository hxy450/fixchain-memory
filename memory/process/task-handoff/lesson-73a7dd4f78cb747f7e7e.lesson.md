# 派工转述规则或把某任务的局部做法推广为派工规则时，连同原文的替代写法、适用范围与配套要求一起下发；禁止并发构建的 worker 改动汇总后立即全量构建

ID：`lesson-73a7dd4f78cb747f7e7e` · 版本：5

[本主题](index.md)

## 何时使用

编排或返修阶段，把规则清单或上一批子任务回报的做法转述进后续 worker 派工，并决定 worker 能否自行构建时

## 适用情境

编排者收到的规则原文带有替代写法（例如“禁止 Record，改用具名字段或 HashMap”），派给多个并发 worker 时压缩成一句禁令，并要求 worker 不跑全量构建。也包括首批子任务回报了按某参考条目采用的局部做法（如把弹窗写成页内覆盖层），编排者把它写成“全部照此处理”的后续派工规则。也包括禁编译的 worker 写出 TS 习惯写法（implements SDK class、按类名调用顶层函数），而收尾构建因会话中断没有执行。也包括编排者把决策台账里替代某一源模块的技术参数（如替代后台 Worker 的固定 tick 周期）写进另一模块（如前台动画引擎）的派工，派工前没读该 feature 规格的映射行，并按印象概括源码锚点“包含 ticker、补偿”等内容。

## 原因

只转述禁令不转述替代写法，worker 会各自找一种看似合规的写法，可能同样被禁止；又因为不能构建，错误要到汇总后才暴露。把局部做法写成总则，会同时丢掉原参考的适用范围与配套条件。来源中返修派工把“No Record<K,V> — use explicit typed fields or HashMap”截成“No Record<K,V>”，两个 worker 都改成了索引签名；另一应用的编排者把首批转换者回报的“页内覆盖层”写成“对话框全部改页内 overlay”，既丢掉原参考“普通确认框不必页面级”的守卫，也没带返回键关闭要求，下游页面照此实现后按返回整页被弹出。

## 做法

1. 转述规则时保留原文的替代写法或示例，不只写禁令；把某任务的做法推广给后续派工前，回读它所依据的参考条目，把适用范围、负向守卫和配套要求一并写进派工。派工里的技术参数（刷新周期、补偿方式等）以该 feature 规格的映射行为准；引用决策台账条目前核对它替代的是哪个源模块，不把其他模块的参数带进本派工；概括源码锚点的内容前打开文件核对。
2. 禁止 worker 并发构建时，限制清单写入与 TS 直觉相反的规则（如 implements 只接受 interface），worker 仍做导入名与导出名的静态对照；收齐改动后立即全量构建，并逐一核对 worker 新引入的类型声明；收尾构建因会话中断未执行时，下一轮先编译再派工。

来源支持：7 张卡 · 5 次迁移 · 4 个应用

## 来源（按需复核）

- [case-0fc468c36c3cf09b06bb](../../../store/cases/case-0fc468c36c3cf09b06bb/4906a4cf87f15702e7bcb5027ca6dd20393d6b40e2d8061b17a17375d65369cc.json) · 结论：recommendation:3
  卡片版本：`4906a4cf87f15702e7bcb5027ca6dd20393d6b40e2d8061b17a17375d65369cc`
- [case-104a365629bd48069967](../../../store/cases/case-104a365629bd48069967/65e07178b97473abc23537805c35a0822d46319c6daf4e4c099002246c4a51a1.json) · 结论：recommendation:3
  卡片版本：`65e07178b97473abc23537805c35a0822d46319c6daf4e4c099002246c4a51a1`
- [case-1f6d95134bba8edf5ba6](../../../store/cases/case-1f6d95134bba8edf5ba6/c1e251150770f4eee29b32d5cf779b3368d8a877e4f10bff68e8ff1dc6bfe1b6.json) · 结论：recommendation:1
  卡片版本：`c1e251150770f4eee29b32d5cf779b3368d8a877e4f10bff68e8ff1dc6bfe1b6`
- [case-28990049b25bf1086836](../../../store/cases/case-28990049b25bf1086836/401abace16cb77152cd85b1631481a1b8a4ff7be9886240a204e4b44fc3dade3.json) · 结论：recommendation:3
  卡片版本：`401abace16cb77152cd85b1631481a1b8a4ff7be9886240a204e4b44fc3dade3`
- [case-34903093a988aad52061](../../../store/cases/case-34903093a988aad52061/9ce51b00db4b76919a643adb63a75905e441215ab6c6f8938e97d1e8b378a26a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9ce51b00db4b76919a643adb63a75905e441215ab6c6f8938e97d1e8b378a26a`
- [case-98e7bd27bb334db83f51](../../../store/cases/case-98e7bd27bb334db83f51/9998d7e6dc383a0d07f53bff10904915d32fab3818d6ede6717ff05cda8d948d.json) · 结论：diagnosis, recommendation:4
  卡片版本：`9998d7e6dc383a0d07f53bff10904915d32fab3818d6ede6717ff05cda8d948d`
- [case-b3c176b95cabcc03a434](../../../store/cases/case-b3c176b95cabcc03a434/2efdcf5af4936810f88e441aa625299614e342e8e193e8aa8e0bd462bfd8bdd6.json) · 结论：recommendation:3
  卡片版本：`2efdcf5af4936810f88e441aa625299614e342e8e193e8aa8e0bd462bfd8bdd6`
