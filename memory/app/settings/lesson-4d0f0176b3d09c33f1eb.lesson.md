# 迁移设置开关、设置保存与持久化的界面状态时为每项落实运行期消费方：只调持久化 setter、只写远端设置不算完成

ID：`lesson-4d0f0176b3d09c33f1eb` · 版本：15

[本主题](index.md)

## 何时使用

功能接线阶段实现设置页开关与偏好仓库，或页面转换遇到按偏好切换的渲染与行为分支时；迁移设置页的保存逻辑，或切换即持久化的界面状态（如首页视图位置）时；规格提取阶段为页面或渲染组件写状态接口、列出它读取的偏好（含经 CompositionLocal 等隐式下发、由共用文本函数读取的排版设置）时

## 适用情境

源端设置用 DataStore/SharedPreferences 持久化，并被主题、计时器、反馈等运行期代码实时读取；目标端的设置页、偏好仓库、主题状态和消费页面由不同任务编写，靠占位登记传递“持久化并立即生效”的契约。也包括源端设置保存除远端同步外还更新本地配置缓存并发刷新事件（如排序设置保存后各列表按新配置排序），目标只写远端设置；以及源端切换视图即写偏好、启动时读取恢复，目标只改内存状态。也包括应用内语言选择只调用持久化的偏好语言接口（含选“跟随系统”时只设 'default'），而规格要求保存后立即切换。 也包括偏好名像播放行为（repeat、loop），源端却只在构建控制栏时读取它、决定是否加入某个切换按钮。 也包括同一篇内容有 WebView 样式表与原生组件渲染器两条渲染路径读取同一组排版偏好，目标已把偏好接进其中一条（如 CSS 变量），另一条由另一段代码另写。 也包括读方页面持有经 AppStorageV2 等共享的可观察偏好副本，副本只在首次装载时从持久化读一次（带已装载快捷分支），设置页保存只写持久化键；以及同一偏好有多个消费组件（日期表头与两种行组件、两张自绘图表），组件参数带默认值，调用处不传也能编译和显示。

## 例外与边界

- 主题设置里有“跟随系统”一项时，目标对应设成未设置颜色模式（COLOR_MODE_NOT_SET），由系统深浅色决定，不在启动时读一次系统当前模式再固定成深色或浅色；只有用户选了明确的深色、浅色才设成对应模式。源端某项设置本来只在启动时读一次（改完要重启才生效）时，目标照源端的生效时机，不必为它补即时生效。

## 原因

设置页只调持久化 setter 时，开关看起来能切换，行为却不变；消费方在另一个文件，编译和结构审计都不检查。来源中主题与波浪计时器开关只写偏好，主题状态类除默认值外无人读写；步骤提示音与振动开关同样没有消费方，振动封装也没移植；页面转换者以“偏好未知”为由只写了进度样式的一个分支，还是源端默认值之外的那个。另一应用的排序设置保存只写远端设置，列表查询不读任何本地排序配置，重构时又原样抽进 ViewModel；首页视图位置的持久化规格获批后没有排期，视图选择只写内存，重启总回默认视图。 同一组偏好有多条渲染路径时，已接好的那条让按键名检索的收尾核对显示“有读取点”，另一条路径仍用固定值或只接了部分字段，切到该模式后设置照样不生效。

## 做法

1. 为每个开关写出“键 → 读取点 → 效果”：主题类接到全局主题状态（@ObservedV2/@Trace），由应用入口在启动与用户切换处应用（如 ApplicationContext.setColorMode）；onConfigurationUpdate 只按 newConfig 刷新主题状态、不调 setColorMode（它实测会同步回调 onConfigurationUpdate，互相递归到栈溢出）；渲染样式类接到对应组件的分支；反馈类在事件分支里读开关再播放或振动。 “读取点”按源码实际读取的位置取，不按键名推断效果：源端只在构建控制栏时读取的偏好只决定按钮是否出现，接到该按钮的可见性参数（不写成常量 false）；按钮切换的会话内状态（如单曲循环）由按钮点击维护，不把偏好直接设成播放器的循环属性。
2. 页面转换遇到按偏好切换的渲染分支时，两个分支都实现并以源端默认值为初值，或在该位置登记指向设置切片的前向占位；不要静态只写一个分支。同一组偏好由多条渲染路径（如 WebView 样式表与原生渲染器）各自消费时，以设置模型字段或已写好的样式变量表为清单，按路径逐项写出读取点或注明源端该路径不读；源端可配置的值（字重、字距、边距）不用固定数值代替。
3. 反馈类：本地提示音用 rawfile 加 AVPlayer（resourceManager.getRawFd 设给 fdSrc）；振动移植源端封装，并在 module.json5 的 requestPermissions 声明 ohos.permission.VIBRATE。
4. 收尾 grep 偏好 getter 与状态字段：除默认值和 setter 外没有读取点的开关就是没完成；有多条渲染路径时按路径分别核对，一条路径的读取点不算另一条已接。 带默认值的组件参数（如每周首日、逆序显示）要在每个调用点传入偏好值：把这个参数的本地默认值去掉并加 @Require（@Prop 自 API 11 起可加，@Param 和普通成员变量自 API 12 起可加），编译报出的就是没传它的调用点，逐个补上偏好值；读方持有共享偏好副本时，写入方保存成功后更新同一副本实例或通知它重读，按“装载旧值 → 修改并保存 → 在同一实例上读到新值”核对。
5. 迁移设置页保存逻辑时列出源端保存处理的全部副作用（远端同步、本地配置缓存、刷新事件），每一项在目标端指明消费者；配置键或加载函数在仓库、查询服务中没有调用点就是未接通。
6. 切换即持久化、启动恢复的界面状态，写入与恢复两端都落地：切换时先持久化再更新状态，恢复放在偏好异步加载完成之后，非法值按源端规则回退。
7. 应用内语言切换核对所选 API 的生效时机：偏好语言接口 setAppPreferredLanguage 不论传什么都只影响本应用、不改系统语言；传具体语言 ID 时，运行中的应用界面随即切换为该语言，之后启动也按该偏好加载资源；传 'default' 时只在应用冷启动后生效。要求保存后立即切换时，另外刷新已用 getStringSync 等取出、存在代码里的文案（这些字符串不会自己变）；另一种即时生效写法是 ApplicationContext.setLanguage（来源采用；调用后应用不再支持订阅系统语言变化，系统语言再变也不触发 onConfigurationUpdate），以 SDK 声明或真机确认。 选“跟随系统”时，setAppPreferredLanguage('default') 只在应用冷启动后生效：先调 setAppPreferredLanguage 传 i18n.System.getSystemLanguage() 返回的系统语言，让运行中界面即时切到系统语言，再设 'default' 清除应用偏好覆盖：不重启即显示系统语言，冷启动后继续跟随系统；不用 ApplicationContext.setLanguage 代替第一步（setLanguage 设置的语言在冷启动后是否保留，声明和文档都没写；调用后应用不再支持订阅系统语言变化）；只设 'default' 时运行中界面停在原语言。

来源支持：18 张卡 · 12 次迁移 · 12 个应用

## 来源（按需复核）

- [case-00744a41d3b746552ef2](../../../store/cases/case-00744a41d3b746552ef2/a878914c918abde6441e5d08fec07c8ffad53651ef411319a5a2bcedb25f58f0.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`a878914c918abde6441e5d08fec07c8ffad53651ef411319a5a2bcedb25f58f0`
- [case-01ec2d49070745c52447](../../../store/cases/case-01ec2d49070745c52447/e2bd01bad8cd0299dae2c922e5202ed62497734d74539700b8e07840ffe314af.json) · 结论：recommendation:2, recommendation:3
  卡片版本：`e2bd01bad8cd0299dae2c922e5202ed62497734d74539700b8e07840ffe314af`
- [case-22af2599f65912001efb](../../../store/cases/case-22af2599f65912001efb/0fe4a1bd08964d5b27ef7c9cdb4f52e54add01d22c5ed954ff1d2cec97571865.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0fe4a1bd08964d5b27ef7c9cdb4f52e54add01d22c5ed954ff1d2cec97571865`
- [case-23fef28cc3019157e2a3](../../../store/cases/case-23fef28cc3019157e2a3/58512f57ca4eabd94fb0f089e03143648278846290ca31182aface8be04c2cd8.json) · 结论：diagnosis
  卡片版本：`58512f57ca4eabd94fb0f089e03143648278846290ca31182aface8be04c2cd8`
- [case-290eac71ee43fe336138](../../../store/cases/case-290eac71ee43fe336138/54aff526edb78f5526eb468f5aa8ae226ac36d50252aa3098d78897cf33e0efc.json) · 结论：diagnosis, recommendation:2
  卡片版本：`54aff526edb78f5526eb468f5aa8ae226ac36d50252aa3098d78897cf33e0efc`
- [case-470d704a6ec794b4c3c9](../../../store/cases/case-470d704a6ec794b4c3c9/66d11a562303ebb5d4cd826556c4fe2ef18bcfa8cc99de307b4050d2258f4efb.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`66d11a562303ebb5d4cd826556c4fe2ef18bcfa8cc99de307b4050d2258f4efb`
- [case-5a52797ec4403f08423a](../../../store/cases/case-5a52797ec4403f08423a/cc11c55b84e5d13828c29bbd590cc5c8a43d37c25bf76efc677944bcc6bcd4a7.json) · 结论：diagnosis, recommendation:1
  卡片版本：`cc11c55b84e5d13828c29bbd590cc5c8a43d37c25bf76efc677944bcc6bcd4a7`
- [case-6d4a9f4b0f33344255c3](../../../store/cases/case-6d4a9f4b0f33344255c3/d8d6fbf3c835d6513e9a06b97913bce715b317c79c5d5fcc06ee018925aa1256.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`d8d6fbf3c835d6513e9a06b97913bce715b317c79c5d5fcc06ee018925aa1256`
- [case-6ef8cf007055616efccb](../../../store/cases/case-6ef8cf007055616efccb/718ab6dcfa8cc2ad3886322bba6c17bd42d7504b5cfb6ec712bde59a827dcb57.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`718ab6dcfa8cc2ad3886322bba6c17bd42d7504b5cfb6ec712bde59a827dcb57`
- [case-7f25b9e411fd7ea08eb8](../../../store/cases/case-7f25b9e411fd7ea08eb8/fe89aba6b67096694a95d876cc11fb98ae4e52800ff07a465ac0104c9e23fac8.json) · 结论：recommendation:3
  卡片版本：`fe89aba6b67096694a95d876cc11fb98ae4e52800ff07a465ac0104c9e23fac8`
- [case-8a522021d6d10fded125](../../../store/cases/case-8a522021d6d10fded125/aafb9ed3eff98a0e7fb2895f5a9746cefafd47ed4d207e81bf6d1d798ade8095.json) · 结论：recommendation:4
  卡片版本：`aafb9ed3eff98a0e7fb2895f5a9746cefafd47ed4d207e81bf6d1d798ade8095`
- [case-aa417e7659460a46d12a](../../../store/cases/case-aa417e7659460a46d12a/70fb16ce7736014c65a1c396af453fd8f7c2aefaba0e391fb855aaec5dc01223.json) · 结论：recommendation:2, recommendation:6
  卡片版本：`70fb16ce7736014c65a1c396af453fd8f7c2aefaba0e391fb855aaec5dc01223`
- [case-b7d9540f7f2cbb9020d5](../../../store/cases/case-b7d9540f7f2cbb9020d5/d531d1c3cf7c0b354029820d7b4903981f248cc40ee04c1c664119595ced1e4c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d531d1c3cf7c0b354029820d7b4903981f248cc40ee04c1c664119595ced1e4c`
- [case-be7b7d8c0f800cf4758f](../../../store/cases/case-be7b7d8c0f800cf4758f/446d5d0fdac36ac581aa52a71ac43429b51730c4bbf32bc14b7893d9728e1910.json) · 结论：diagnosis, recommendation:3
  卡片版本：`446d5d0fdac36ac581aa52a71ac43429b51730c4bbf32bc14b7893d9728e1910`
- [case-d270526269fd925e1490](../../../store/cases/case-d270526269fd925e1490/6259097f0aed0f7a4c362a0199d56055114f6f97832520245653a3c6a4b8dc43.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`6259097f0aed0f7a4c362a0199d56055114f6f97832520245653a3c6a4b8dc43`
- [case-dc4ca722853fcc1eacbb](../../../store/cases/case-dc4ca722853fcc1eacbb/cb7929f6b8143536979b1e648d6fba77210a5cbc9693401f6bc86b6d0b6f3b06.json) · 结论：diagnosis, recommendation:4
  卡片版本：`cb7929f6b8143536979b1e648d6fba77210a5cbc9693401f6bc86b6d0b6f3b06`
- [case-e7e6a3b2cf7c786c38c8](../../../store/cases/case-e7e6a3b2cf7c786c38c8/5cf23b7561745b8cc577ecf16296944525efb089e55b3b3fd5e1f690fbbdee99.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`5cf23b7561745b8cc577ecf16296944525efb089e55b3b3fd5e1f690fbbdee99`
- [case-ea1fc6a0711a8176b79c](../../../store/cases/case-ea1fc6a0711a8176b79c/e474aa6b1ced5f050bd53894e758c8a5691e9b282cd93e1555b9724a58fedbc7.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`e474aa6b1ced5f050bd53894e758c8a5691e9b282cd93e1555b9724a58fedbc7`
