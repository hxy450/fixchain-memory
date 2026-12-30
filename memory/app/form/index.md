# app/form

服务卡片：卡片页可用的事件与写法限制（@form 标注、V1 卡片页的派生值）、由 FormExtensionAbility 取实际尺寸并派生布局档位，以及 form_config 规格、缩放与刷新从源 appwidget-provider 换算

[上一级](../index.md)

## 本级经验

- [form_config 的规格、默认规格、缩放与刷新从源 appwidget-provider 换算，不凭默认档位填写](lesson-bc48518f40742add0054.lesson.md)
  - 时机：编排或服务卡片实现阶段，写 form_config 的 supportDimensions、defaultDimension、resizable、刷新与预览配置时
  - 情境：源端 appwidget-provider 与 dimens 声明目标格数、最小/最大尺寸、可调尺寸、缩放模式和刷新周期，决策账本可能已批准静态预览；上游回报只说“具体档位待回填”。
  - 例外：updateEnabled 设为 false 只关掉定时、定点这类周期性刷新；源端在数据变化时由应用主动推送小部件更新的，这条更新路径照样保留，改由卡片提供方主动刷新（formProvider.updateForm），不因为没有刷新周期就一并去掉
- [固定尺寸服务卡片要把超高内容整体缩小时，缩放系数按实测高度算，且内容节点不受卡片高度约束](lesson-b09ded76a2215fdfff08.lesson.md)
  - 时机：服务卡片实现阶段，决定怎样让可自由拉伸的小组件内容放进固定尺寸卡片（缩放系数从哪来、缩放挂在哪个节点）时
  - 情境：源端是可自由拉伸的 RemoteViews 小组件，内容按字号、图标等叠成多行；目标是只有固定几档尺寸的 ArkTS 服务卡片，内容高于卡片时打算整体缩小显示。
- [服务卡片按实际宽高选布局：由 FormExtensionAbility 取尺寸下发，V1 卡片页的派生值写成普通方法](lesson-7ad5a7d149de5bcec7da.lesson.md)
  - 时机：服务卡片实现阶段，卡片需要按实际宽高选择布局档位，或在 V1 @Entry 卡片页里由尺寸等状态派生布局值时
  - 情境：源端 Glance AppWidget 用 SizeMode.Exact/LocalSize 按卡片实际宽高选布局（宽度断点、按高度显示标题栏等）；目标为 ArkTS 服务卡片（V1 卡片页 + FormExtensionAbility + form_config 离散规格），实现者准备在卡片页用通用尺寸事件取宽高，或只按 FormDimension 档位一档对一形态。
  - 例外：getFormRect 与 onSizeChanged 自 API 20 起才有，且 getFormRect 在能力不支持时抛错误码 801：工程最低兼容版本低于 API 20 或调用失败时拿不到实际宽高，这时保留第 2 步按离散规格换算出的档位作为卡片的初始数据，不让卡片因缺尺寸停在默认分支
- [服务卡片用字符串键传类别、卡片页 switch 选资源时，提供方与卡片页引用同一组键常量](lesson-afeacd3c5fa3f4b1ad87.lesson.md)
  - 时机：服务卡片实现阶段，编写提供方的卡片数据构造与卡片页按类别选资源的分支时
  - 情境：源端按同一个类型枚举分别选一套或多套资源（如大占位图与列表小图标）；目标把类型压成字符串经 formBindingData 下发，卡片页用带 default 分支的 switch 选 $r，键值在两个文件里各写字面量，或两套资源共用一个键函数。
- [桌面“编辑”拉起的卡片配置 UIAbility：formConfigAbility 写 ability:// 加 ability 名（不拼包名），用 want.parameters 的 'formId' 取卡片 ID](lesson-65d7bad8f32401e9b37d.lesson.md)
  - 时机：规格提取与服务卡片实现阶段，把小部件配置 Activity 映射到 formConfigAbility 指向的 UIAbility、填写 form_config.json 的 formConfigAbility 取值、从启动 Want 取被编辑卡片 ID 时
  - 情境：源端小部件带配置 Activity（从 intent 的 EXTRA_APPWIDGET_ID 取实例号，取不到就结束），目标用 form_config.json 的 formConfigAbility 指向一个 UIAbility 承接桌面长按卡片菜单里的“编辑”。 也包括多种卡片共用一个配置入口、打开哪种配置页按卡片名区分。
- [源小部件用 ListView/GridView 列出全部数据时，卡片页用 List 全量渲染，不自设行数上限](lesson-3f3dfba54100e286d29d.lesson.md)
  - 时机：规格提取、迁移计划与服务卡片实现阶段，为 RemoteViews 集合小部件确定卡片页承载方式与下发条数时
  - 情境：源端桌面小部件用 ListView 或 GridView 加 RemoteViewsService 列出查询到的全部数据并可滚动，代码里没有条数上限；目标是 ArkTS 服务卡片。
  - 例外：源端在查询或 RemoteViewsFactory 里自己限制了条数时，按源端条数下发
- [源小部件默认无背景、文字直接叠壁纸时，服务卡片根容器按文字色铺反差底色](lesson-e8bd223a58d33c3eb50c.lesson.md)
  - 时机：规格提取与服务卡片实现阶段，把默认不画背景的桌面小部件映射为卡片页、决定根容器底色时
  - 情境：源端 AppWidget 根布局不设背景、背景层默认隐藏（或由默认关闭的开关控制），浅色或深色文字靠阴影直接叠在桌面壁纸上；目标是第三方应用的 ArkTS 服务卡片。
  - 例外：应用为系统应用或已取得背板透明卡片能力、并在 form_config 开启透明时，按源端保持无背景
