# 源目录可手动操作且附属动作会失败时，用主体加载和有效数据决定整页重试

ID：`lesson-1eedae5e2276f03051ad` · 版本：4

[本主题](index.md)

## 何时使用

源 XML 自带首帧，各请求分别填列表、详情、配置或账户区块，或明确允许定位拒绝、解析失败后继续手动选择。目标只接远端主接口、用任意 errorMessage 或整页 ERROR 盖住内容、清空最近成功数据或让 isLoading 遮住整页。

## 适用情境

用于页面、ViewModel 与服务间提交列表、附属动作和刷新结果，包括同实体的后补明细、分页日历、持久化定位记录和它所属的数据集合。列表与它驱动的覆盖物共用仍有效的结果。

## 例外与边界

- 源或批准契约规定各支为同一事务时按整组处理。主体缺必需输入时走原前置错误态。
- 只复用当前实体、当前查询或相同所选记录的有效数据，源要求时效时按原缓存有效期。已有等效状态与提示时沿用。

## 原因

数据成功边界由各自来源决定。把定位、权限、选择和列表失败合成一个整页条件，会让用户在仍可手动操作时只看到网络重试。刷新失败清空状态也会丢掉最近成功目录。

## 做法

1. 看到共享错误或加载字段控制整页、失败仍无条件 replaceAll，或首帧依赖未接时，沿每个 Service→ViewModel→页面调用列出主体列表与附属动作、实际顺序或并行关系、上游数据和缓存。分别提交首载、刷新、成功内容、成功空、失败。XML 规定的首帧图文同步显示，本地会话和配置按原入口加载，FWD-REF 写明来源、归属和消费者。
2. 源先交接列表、日期或概况时，从同实体的有效上游载荷取基础内容，按源从参数、共享运行时或指定加载取得。保留日期带和趋势等基础区，再补实际选中项详情，范围分页接入原实际日历。
3. 授权拒绝、定位失败、不支持所定位的项或选择编码失败时，按源原提示、静默或继续手选分支处理，保留当前选择和仍可用的目录、热门项或其他区块。独立请求分别提交自己的字段。某支缺失时用该区有效值或原有占位，提醒结果只更新其提醒，账户、配置和默认提醒各用原来源。
4. 同一查询刷新时继续展示普通列表、热门项、分组及其地图标记等最近成功快照，在受影响区显示加载。刷新失败给该区提示及重试，成功才替换同查询快照，成功且无项显示正常空态。主体加载失败且没有该查询可用数据时走主体约定的整页重试。
5. 单项详情失败时用同实体基础内容和已成功区块交付部分结果及该项错误。无缓存且获准保留骨架时继续显示由所选日期和布局确定的日期条、详情模块、小时与趋势槽，空字段按约定占位。缺必要选择时走原前置出口。
6. 源分别展示持久定位记录与已选集合时，VM 同时载入两者并映射实际字段，包括已有天气码、最低和最高温。清除以及设为推送分别按记录归属接线。已知补充接口未接时保留对应字段的验收缺口。

## 可选检查

- 模拟本次每个失败来源、有无有效缓存、首次加载失败、刷新失败及有效查询成功为空。核仍显示的目录与覆盖物、手动选择、各区提示、实际请求及选择变化后的数据归属。

来源支持：7 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-1cfad6c2eaf32070939a](../../../store/cases/case-1cfad6c2eaf32070939a/22c647b810d09efec62c8bd0f841bcc9e4f190e1a6f8e9f9a5ac20ff7e81d33d.json) · 结论：diagnosis, recommendation:3
  卡片版本：`22c647b810d09efec62c8bd0f841bcc9e4f190e1a6f8e9f9a5ac20ff7e81d33d`
- [case-2906493a39c662495a11](../../../store/cases/case-2906493a39c662495a11/5503aea0839a4e315ea963b02fa35fa9972a6a153c491c611c21b9a9e339c608.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`5503aea0839a4e315ea963b02fa35fa9972a6a153c491c611c21b9a9e339c608`
- [case-4dad731ff5682f738fa4](../../../store/cases/case-4dad731ff5682f738fa4/6168f9d70770bc1fc216ded48fcf43b43c7ca6922885699c785f7542476f9da0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`6168f9d70770bc1fc216ded48fcf43b43c7ca6922885699c785f7542476f9da0`
- [case-afea6fdc0d6edca2222e](../../../store/cases/case-afea6fdc0d6edca2222e/943782f7696306d4b8a9d5148b45d71ab364280f97477d24b7a2b0388027b0b3.json) · 结论：diagnosis, recommendation:3, recommendation:5
  卡片版本：`943782f7696306d4b8a9d5148b45d71ab364280f97477d24b7a2b0388027b0b3`
- [case-cf6e5b0120e30d1395dd](../../../store/cases/case-cf6e5b0120e30d1395dd/b9d68df544a7243c08d693c40c5cc2e10739c6b1ade0979e0a38df5aaf8e78e4.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`b9d68df544a7243c08d693c40c5cc2e10739c6b1ade0979e0a38df5aaf8e78e4`
- [case-dc0bf21d0784e98b919e](../../../store/cases/case-dc0bf21d0784e98b919e/788129a45070f5a873255b341d99c5563cffe8138e365f20cedc69e3f7ed4ab8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`788129a45070f5a873255b341d99c5563cffe8138e365f20cedc69e3f7ed4ab8`
- [case-e7af91622703010ed47f](../../../store/cases/case-e7af91622703010ed47f/ca3bef0c958a548e08983f174d26cced13cdd7ea2a57be3536b0c7ea8d2a7c32.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`ca3bef0c958a548e08983f174d26cced13cdd7ea2a57be3536b0c7ea8d2a7c32`
