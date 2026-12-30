# 桌面“编辑”拉起的卡片配置 UIAbility：formConfigAbility 写 ability:// 加 ability 名（不拼包名），用 want.parameters 的 'formId' 取卡片 ID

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 框架源码取 AOSP android-16.0.0_r1；widgetFeatures 另比对 android-8.1.0_r81、9.0.0_r61、11.0.0_r48、12.0.0_r34。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓从桌面小部件选择器添加带配置页的小部件时（widgetFeatures 含 configuration_optional 的除外，宿主可以不启动配置页），以 ACTION_APPWIDGET_CONFIGURE 启动配置 Activity，实例号放在 extra EXTRA_APPWIDGET_ID；返回 RESULT_OK 小部件才被添加，返回 RESULT_CANCELED 时宿主取消添加并发 ACTION_APPWIDGET_DELETED；应用自己调 AppWidgetManager.requestPinAppWidget（API 26 起）请求固定时，启动器不显示配置页，配置页要由应用在请求前或成功回调里自己打开
- 〔适用情境〕widgetFeatures 含 reconfigurable（Android 9 起）的小部件添加后可再次打开配置 Activity，启动 Intent 同样带 EXTRA_APPWIDGET_ID；含 configuration_optional（Android 12 起）时宿主可以在添加时不启动配置页
- 〔适用情境〕form_config.json 的 formConfigAbility 是桌面点击“编辑”后要拉起的 ability，URI 格式如 "ability://<ability 名>"，缺省为空；桌面按它决定长按卡片的菜单里是否显示“编辑”
- 〔适用情境〕formConfigAbility 也可指向 FormEditExtensionAbility（半模态编辑，API 18 起；module.json5 的 extensionAbilities 里 type 为 "formEdit"）：此时官方示例在 onSessionCreate(want, session) 里读 want.parameters?.cardId（预览卡片 ID 为 previewCardId），键名与指向 UIAbility 时不同
- 〔做法第 1 步〕formConfigAbility 指向 UIAbility（全屏卡片编辑）时，卡片使用方经 Want 的 parameters 带入被编辑卡片 ID；官方示例在 onCreate(want: Want, launchParam) 和 onNewWant(want: Want, launchParam)（已运行时再次拉起）里读 want.parameters?.formId as string
- 〔做法第 1 步〕桌面长按卡片点“编辑”拉起配置 UIAbility 时，want.parameters 里有 "formId"（数字串），没有 ohos.extra.param.key.form_identity 键，也不带卡片名
- 〔做法第 1 步 / 原因〕formInfo.FormParam.IDENTITY_KEY（import { formInfo } from '@kit.FormKit'）的值是 'ohos.extra.param.key.form_identity'；文档示例在 FormExtensionAbility.onAddForm(want) 和卡片 router 事件拉起的 UIAbility 的 want.parameters 里用它取卡片 ID
- 〔做法第 1 步〕FormExtensionAbility.onAddForm(want) 里 want.parameters?.[formInfo.FormParam.NAME_KEY]（键值 'ohos.extra.param.key.form_name'）是卡片名，卡片 ID 用 formInfo.FormParam.IDENTITY_KEY 取
- 〔做法第 1 步〕formProvider.getPublishedRunningFormInfos(): Promise<Array<formInfo.RunningFormInfo>>（API 20 起，formInfo、formProvider 从 @kit.FormKit 导入）返回本应用所有已加桌的卡片，每项含 formId、formName、moduleName、abilityName、dimension 等；按单个 ID 查用 getPublishedRunningFormInfoById(formId: string): Promise<formInfo.RunningFormInfo>（API 20 起），ID 不存在时错误码 16501001
- 〔做法第 3 步〕Stage 模型 form_config.json 的 formConfigAbility 是 URI 格式的字符串（可缺省）；官方示例都是 ability:// 后直接跟 ability 名：配置文件示例 "ability://EntryAbility"，全屏卡片编辑 "ability://FormEditAbility"，半模态卡片编辑（type 为 "formEdit" 的 ExtensionAbility）"ability://EntryFormEditAbility"；带包名的 "ability://<包名>/.<Ability 名>" 是 FA 模型（config.json）文档的示例写法
- 〔做法第 3 步〕构建用的 form_config.json 校验模式对 formConfigAbility 只要求是匹配 ^ability://(.*)$、长度不超过 127 的字符串，不核对 ability:// 后面的内容是不是本应用声明的 ability 名
- 〔做法第 3 步〕设备上 formConfigAbility 写成 ability://<包名>/<模块名>/<ability 名> 时，桌面把 ability:// 之后的整段当作 ability 名去拉起（hilog 为 StartAbility ability:<包名>/<包名>/<模块名>/<ability 名>），点“编辑”后停在桌面、配置页打不开，构建照常通过
