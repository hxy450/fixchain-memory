# 源 SharedPreferences 在首次读取前已就绪或各调用点缺省不同，保留读写时序与键存在性

ID：`lesson-be6ef251c2ab20f01b10` · 版本：1

[本主题](index.md)

## 何时使用

源启动时取 SharedPreferences 并在首屏直接同步 get，或同键在多个位置给不同默认值、关闭分支走 remove、点击时即时读取。目标异步预热期间返回 fallback、缓存点击谓词、把默认塞进唯一键表或把 remove 写成 false 时适用。

## 适用情境

用于普通同进程偏好层的装载、单次写入与读取调用点。区分装载状态、调用方缺省、键是否存在以及内存提交和落盘。

## 例外与边界

- 源本来允许加载中显示默认、显式缓存快照或接受分批延迟时，按该窗口和更新信号处理。源依赖批事务、commit 成败或多进程一致性时保留其额外合同。

## 原因

SharedPreferences 的读取会等待载入，apply 先更新内存再异步存盘。以 fallback 表示尚未加载、把缺项存成 false，或在点击之前记快照都会让菜单和筛选看到旧或错值。

## 做法

1. 列出首次读取、真正的写入入口和每个 get 的 fallback。源在启动后允许马上读时，在 Stage API 10 起用对应 UIAbility Context 的 XML Preferences getPreferencesSync 预热，直接读 getSync 或同步 getAllSync 初始化唯一缓存。异步打开必须门控依赖读取与写入直到就绪，保持相同的首个可读时点。
2. 一般单次写入按源调用顺序用 putSync、deleteSync、clearSync 更新同一份缓存，clear 同时清持久层待提交状态，apply 语义用 flush 异步存盘而 commit 结果语义按源等持久化结果。额外缓存需要共用更新入口或监听已经验证通知时机的变更，避免重放时覆盖新写。
3. 每个读取点传入源各自缺省值，或使用按读取意图命名的访问器。源按钮回调每次即时读取时在该次回调读已提交值。展示快照单独维护。源 remove 删除键就用 deleteSync，下一次由该读点的 fallback 决定结果。源写 false 或空串时保留实际值。

## 可选检查

- 从已有值冷启，在未存键与写入 false 两种状态分别跑相关读取点，再按写、读、删除、clear、重开的顺序核键和可见值。

来源支持：2 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-a293ed8cf3fa860f8330](../../../store/cases/case-a293ed8cf3fa860f8330/5b59203d875d7187e99f77129cb00b802dad0c45e4571c82b666606995535ad5.json) · 结论：diagnosis, recommendation:4
  卡片版本：`5b59203d875d7187e99f77129cb00b802dad0c45e4571c82b666606995535ad5`
- [case-fb9e44071c44d06a6c71](../../../store/cases/case-fb9e44071c44d06a6c71/bf5d6bb212ef911888c7191fcdb2bb9477ac016ab3189fa909d1117ecde2f69b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`bf5d6bb212ef911888c7191fcdb2bb9477ac016ab3189fa909d1117ecde2f69b`
