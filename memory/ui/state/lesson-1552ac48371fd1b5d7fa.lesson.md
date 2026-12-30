# build 读普通对象或全局偏好时，版本号自增不会重算它：每个取值点读同一状态变量

ID：`lesson-1552ac48371fd1b5d7fa` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，用 @State/@Prop 版本号或全局刷新承接源端的观察者回调与设置订阅，决定 build 里的派生列表、条件分支和偏好怎样取值时

## 适用情境

目标的数据或偏好放在模块级普通对象、单例或私有缓存字段里；build、@Builder 或它们调用的方法直接读取（ForEach 数据源、if 分支、列数与方向、主题色），期望页内切换、点收藏或设置页改值后靠版本号自增、app.refresh() 一类全局刷新重画；源端靠观察者、订阅或通知当前页换内容，目标页常驻不重建。

## 例外与边界

- build 读的本来就是状态变量或 @Trace 字段时不涉及；数据在 @ObservedV2 模型里的给被读字段加 @Trace 并直接读，不另设版本号或本地副本

## 原因

ArkUI 只重算读到了发生变化的状态变量的表达式。读普通对象、全局偏好或私有缓存不建立依赖：清缓存、版本号自增、父级传入新版本号都不会让没读它的节点重算，界面部分更新、部分停在旧值。

## 做法

1. 依赖可变非状态数据的每个节点（文字、图标、颜色、if 分支、ForEach 数据源、子项过滤、列数与方向）都读同一状态：组件内用 @State 镜像，在改值处或版本号的 @Watch 回调里赋值后读镜像；或把版本号写进取值表达式，如 ForEach(this.groups(query, this.revision), …)。
2. 只给被点击的控件接版本号、只让 @Watch 的滚动方法用它、或经 @Builder 值参传它，其余节点仍不刷新；后来才加版本状态时回头检查之前写好的派生方法和缓存。
3. ForEach 键带上决定条目内容的偏好和日期（天数、方向、该列日期）；只用序号或刻度值作键时，键不变的子项不按新值重建。

## 可选检查

- 对绑定有疑问时，点一次页内切换项，或在设置页改值后不重启切回原页，看页面主体、列头和分组是否随之改变。

来源支持：5 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-0a2ab4799a896b8e7b95](../../../store/cases/case-0a2ab4799a896b8e7b95/4e0bc260d91266f53f2acd06cf36bd8db7c373a6ace0ead3459481e72489e4c7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4e0bc260d91266f53f2acd06cf36bd8db7c373a6ace0ead3459481e72489e4c7`
- [case-0f1c9ddcd5555488f9d6](../../../store/cases/case-0f1c9ddcd5555488f9d6/c0b5a7a6eb87f6be137a075ca85937c7b3cf5907ae6b6ede8f550d9857cfef38.json) · 结论：recommendation:2
  卡片版本：`c0b5a7a6eb87f6be137a075ca85937c7b3cf5907ae6b6ede8f550d9857cfef38`
- [case-42fe58f026ce9fb9135b](../../../store/cases/case-42fe58f026ce9fb9135b/0175aae48298222860c872423878e52d5b1031bc7650d535b7358d3e3116c203.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0175aae48298222860c872423878e52d5b1031bc7650d535b7358d3e3116c203`
- [case-efe6d41ac6af2020e0ce](../../../store/cases/case-efe6d41ac6af2020e0ce/a7119b7507587c424790fa487ab1f93534a5fd46a6af7d2a3d0b13417a2eab78.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`a7119b7507587c424790fa487ab1f93534a5fd46a6af7d2a3d0b13417a2eab78`
- [case-f9e257b4d1b8b8d1b9ab](../../../store/cases/case-f9e257b4d1b8b8d1b9ab/52098fa58f78d3d33253a3777079c8b9bb9696591b20706e7636e311c9aa31ba.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`52098fa58f78d3d33253a3777079c8b9bb9696591b20706e7636e311c9aa31ba`
