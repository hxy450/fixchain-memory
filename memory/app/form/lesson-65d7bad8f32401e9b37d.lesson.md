# 桌面“编辑”拉起的卡片配置 UIAbility，用 want.parameters 的 'formId' 取卡片 ID

ID：`lesson-65d7bad8f32401e9b37d` · 版本：1

[本主题](index.md)

## 何时使用

规格提取与服务卡片实现阶段，把小部件配置 Activity 映射到 formConfigAbility 指向的 UIAbility、从启动 Want 取被编辑卡片 ID 时

## 适用情境

源端小部件带配置 Activity（从 intent 的 EXTRA_APPWIDGET_ID 取实例号，取不到就结束），目标用 form_config.json 的 formConfigAbility 指向一个 UIAbility 承接桌面长按卡片菜单里的“编辑”。

## 原因

不同拉起场景传卡片 ID 的 Want 键不同，SDK 常量 formInfo.FormParam.IDENTITY_KEY 的名字看不出它用在哪个场景；按常量名类推时桌面“编辑”入口取到空串，配置页按“没有实例号”分支打开即退出。

## 做法

1. 在该 UIAbility 的 onCreate 与 onNewWant 里用 want.parameters?.['formId'] 取被编辑卡片 ID；不用 formInfo.FormParam.IDENTITY_KEY（ohos.extra.param.key.form_identity）代替，它用于卡片提供方 onAddForm、卡片 router 事件拉起的 Want。
2. 规格把配置 Activity 映射到 formConfigAbility 时，连同参数名 'formId' 与取值时机一起写进映射条目，不只写“配置页接收 formId”。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-41dbe5fd9de72850693c](../../../store/cases/case-41dbe5fd9de72850693c/9a171effdb68faf80c0d691a6d37fd7881b685dbd8befb9e385c3205e84f1d53.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9a171effdb68faf80c0d691a6d37fd7881b685dbd8befb9e385c3205e84f1d53`
