# 桌面“编辑”拉起的卡片配置 UIAbility：formConfigAbility 写 ability:// 加 ability 名（不拼包名），用 want.parameters 的 'formId' 取卡片 ID

ID：`lesson-65d7bad8f32401e9b37d` · 版本：3

[本主题](index.md)

## 何时使用

规格提取与服务卡片实现阶段，把小部件配置 Activity 映射到 formConfigAbility 指向的 UIAbility、填写 form_config.json 的 formConfigAbility 取值、从启动 Want 取被编辑卡片 ID 时

## 适用情境

源端小部件带配置 Activity（从 intent 的 EXTRA_APPWIDGET_ID 取实例号，取不到就结束），目标用 form_config.json 的 formConfigAbility 指向一个 UIAbility 承接桌面长按卡片菜单里的“编辑”。 也包括多种卡片共用一个配置入口、打开哪种配置页按卡片名区分。

## 原因

不同拉起场景传卡片 ID 的 Want 键不同，SDK 常量 formInfo.FormParam.IDENTITY_KEY 的名字看不出它用在哪个场景；按常量名类推时桌面“编辑”入口取到空串，配置页按“没有实例号”分支打开即退出。把卡片名也当作 Want 必带参数时打开配置页的条件永远不成立，停在首页。

## 做法

1. 在该 UIAbility 的 onCreate 与 onNewWant 里用 want.parameters?.['formId'] 取被编辑卡片 ID；不用 formInfo.FormParam.IDENTITY_KEY（ohos.extra.param.key.form_identity）代替，它用于卡片提供方 onAddForm、卡片 router 事件拉起的 Want。编辑入口只以卡片 ID 为必要条件：卡片种类（卡片名）由本应用按 ID 查（onAddForm 时记下的记录，或 API 20 起的 formProvider.getPublishedRunningFormInfos），不要求系统随 Want 带来。
2. 规格把配置 Activity 映射到 formConfigAbility 时，连同参数名 'formId' 与取值时机一起写进映射条目，不只写“配置页接收 formId”。
3. form_config.json 的 formConfigAbility 写 ability:// 加 module.json5 里声明的 ability 名（Stage 模型，如 ability://EntryAbility；OpenHarmony 文档 arkts-ui-widget-configuration.md 示例），不拼包名、模块名或路径：设备上桌面把 ability:// 之后整段当 ability 名拉起；构建只校验 ^ability://(.*)$，带包名的写法照样编过。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-41dbe5fd9de72850693c](../../../store/cases/case-41dbe5fd9de72850693c/9a171effdb68faf80c0d691a6d37fd7881b685dbd8befb9e385c3205e84f1d53.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9a171effdb68faf80c0d691a6d37fd7881b685dbd8befb9e385c3205e84f1d53`
- [case-b4d990b3a3fdd3cf0592](../../../store/cases/case-b4d990b3a3fdd3cf0592/4a792deb49012596a091d1892af0ce881a0d6b2f352e6cdfcb8678000cc1437b.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4a792deb49012596a091d1892af0ce881a0d6b2f352e6cdfcb8678000cc1437b`
- [case-ec77d4db60f51362e2c4](../../../store/cases/case-ec77d4db60f51362e2c4/aa9fe8671966a1354eddb9f8faa64df137e7bf36f8acc9958a28f19f43985416.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`aa9fe8671966a1354eddb9f8faa64df137e7bf36f8acc9958a28f19f43985416`
