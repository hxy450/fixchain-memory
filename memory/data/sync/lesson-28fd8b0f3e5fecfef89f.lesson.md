# 源端详情加载在本地库未命中时转服务端取数并落库（switchIfEmpty、downloadMissing），目标照迁该分支，不只查本地

ID：`lesson-28fd8b0f3e5fecfef89f` · 版本：1

[本主题](index.md)

## 何时使用

规格提取与功能切片实现阶段，移植详情页 ViewModel 的数据加载链（本地查询及本地未命中时的远端回退）时

## 适用情境

源 ViewModel 先查本地数据库，未命中时经 switchIfEmpty、flatMap 或名为 downloadMissing、findOrDownload 的分支请求服务端，取回条目与子项后以未订阅等状态写库；目标端可从搜索、发现页或分享链接打开本地尚无记录的条目。

## 原因

规格和实现只按本地查询函数名迁移时，Rx/Flow 链里的回退算子被当成语法细节丢掉；已收藏或已缓存的条目照常显示，首次访问的条目却显示未找到。

## 做法

1. 沿源端加载链逐个算子对照（filter、switchIfEmpty、flatMap、onErrorResumeNext），把本地为空时的远端取数、写库状态（如 subscribed = false）与写库后的重新读取写成独立的数据流与验收条目，并在目标实现。
2. 规格没写而源码有的回退分支，按源码实现并在回报里列为规格缺口，不以本地查询为空直接进入空态。

## 可选检查

- 对首次访问是否覆盖有疑问时，清空应用数据后从搜索或发现页打开一个未收藏条目，应能看到详情与子项。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f5237295e94b3dfacf6e](../../../store/cases/case-f5237295e94b3dfacf6e/3f3240cdef272988e4a3e3791e01a85f3cc0737d166003464734b79a9bf8ecfd.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3f3240cdef272988e4a3e3791e01a85f3cc0737d166003464734b79a9bf8ecfd`
