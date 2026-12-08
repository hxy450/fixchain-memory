<!-- lesson-cb26737b8ad48ee774fa · 由 lesson-22432022455bff6f849b 那组卡重新归并 · 新建 -->

# 源端按当前配置取文案或色值，ArkTS 代码用所属模块管理器按 ID 取，中间码或字节码 HAR 自身资源 ID 无效时按名取

## 何时使用

迁移 Android 按当前资源配置读取的文案或颜色，目标要在 ArkTS 页面、渲染器或服务中取得具体值，且取值代码把 Resource 对象直接传给 resourceManager 时。

## 适用情境

源端通过 Context.getString、Resources.getString/getStringArray/getQuantityString 取本地化文案，同一条字符串可能用于画布测量和绘制。目标端经 $r 构造引用，其中一部分由组件直接显示，另一部分在代码内解析成字符串、数组或复数文案。工程可能只随系统语言，也可能用 setAppPreferredLanguage。命令式渲染需要从已迁移的 color 资源取数值时，同样使用对应模块的资源管理器。

## 例外与边界

- 组件属性本身接收 Resource 时，保留声明式 $r 绑定。
- 显式指定另一种资源配置的调用沿用其配置和管理器，已经按正确模块的有效 ID 或名称取值的调用沿用现有写法。

## 原因

Resource 描述符带包名和模块名，数字 ID 由接收调用的资源管理器在其访问范围内解析。应用偏好语言已生效时，同一个管理器上的对象重载仍可能返回 base 文案，代码内取值便会与同屏的声明式文案分叉。

## 做法

1. 源端按当前配置取单串、字符串数组、复数文案或单个色值，目标把 $r(...) 或 Resource 形参直接当作 resourceManager 取值调用的首参时，用资源所属模块的管理器，传 $r(...).id 或 resource.id。ID 尚不可用的中间码或字节码 HAR 自身资源按名取，组件属性直接接收的 $r 保持原样。
2. 用有效 ID 替换资源实参并复用已有的按 ID 取值辅助函数。单串用 getStringSync(id)，API 10 起带格式实参时用 getStringSync(id, ...args)，数组保留 getStringArrayValueSync 或 getStringArrayValue 的原有调用形式，API 18 起的复数保留 getIntPluralStringValueSync 或 getDoublePluralStringValueSync 及原数量与格式实参，数值色用 getColorSync(id)。
3. 同应用跨 HAP/HSP 取值时，API 12 起先 await application.createModuleContext(context, moduleName)，API 9–11 用 context.createModuleContext(moduleName)。再用返回的 context.resourceManager 按有效 ID 或资源名读取该模块的资源。
4. 中间码或字节码 HAR 取自身资源时，运行平台和 compatibleSdkVersion 均至少为 23 且本模块 AbilityStage.onCreate 已执行才走 ID。其余情况用同一资源管理器的 ByName 对应接口，以资源定义的 name 为参数，如 getStringByNameSync('name', ...args)，数组保留同步或异步形式，复数保留数量和格式实参。
5. 语言配置生效后重新读出已存成普通值的文案并更新显示，画布用同一批字符串测量和重绘。命令式颜色继续使用原资源键，已有深浅色限定资源的沿用同名定义。
6. 批量改动时自己写脚本找这些取值接口的首参仍为 $r(...) 或 Resource 形参的调用，逐处处理脚本报出的直接调用和包装函数。已有按名、按 ID 及显式指定其他资源配置的调用按各自分支保留。
7. 分别在跟随系统语言以及应用偏好语言不同于系统语言、目标资源有译文时验收，同屏对照组件文案、画布测量和绘制所用字符串，并逐页查看受影响的抽屉、选择器和弹层。没有应用内语言入口时，可在测试构建中临时调用 i18n.System.setAppPreferredLanguage 并等配置生效，在同一管理器记录 locale 和同一资源两种重载的结果，测试后恢复原偏好，恢复 default 时冷启动。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Android SDK 框架源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 适用情境 / 做法第 1 步〕Android 的 View.getResources() 返回该 View 持有的 Resources，Context.getString 委托给该 Context 的 Resources，而 Resources.getString(id) 将当前资源配置下按 ID 查得的文本转成纯字符串。
- 〔适用情境 / 做法第 1、2 步〕Android 的 Resources.getStringArray(id) 用同一 Resources 的 AssetManager 读取字符串数组，Resources.getQuantityString(id, quantity) 按该 Resources 的语言复数规则选条目并返回纯字符串，带格式实参的重载还会按其配置的首选 locale 格式化。
- 〔原因 / 例外与边界 / 做法第 1 步〕ArkUI 全局 $r(value: string, ...params: any[]): Resource 自 API 7 提供，组件可直接引用 $r('app.type.name')，Resource 自 API 9 声明 bundleName: string、moduleName: string 与 id: number。
- 〔原因 / 做法第 1、5、7 步〕应用偏好语言为波斯语且同一 ResourceManager 报告 locale 为 fa_Arab_ 时，模拟器上 getStringSync(resource) 返回该键的 base 英文，getStringSync(resource.id) 返回已提供的波斯语，同屏的声明式组件也显示波斯语。
- 〔适用情境 / 原因 / 做法第 6、7 步〕应用使用 setAppPreferredLanguage 且设备上的界面已呈中文时，经 Resource 对象取值的抽屉标签和选择器文案仍可显示英文。
- 〔适用情境 / 做法第 5 步〕ArkUI Canvas 的 CanvasRenderer 自 API 8 提供 measureText(text: string): TextMetrics 和 fillText(text: string, x: number, y: number, maxWidth?: number): void，两个入口分别用传入的字符串测量和绘制。
- 〔标题 / 原因 / 例外与边界 / 做法第 1、3 步〕Stage 模型的 Context.resourceManager: resourceManager.ResourceManager 自 API 9 提供，能读取该 Context 对应 HAP/HSP 模块及系统的资源，文档推荐单 HAP 自取或用所属模块 Context 跨 HAP/HSP 取资源时走 resId 或 resName。
- 〔做法第 2、6 步〕来自 @kit.LocalizationKit 的 ResourceManager 对有效 ID 提供 getStringSync(resId: number): string（API 9 起）及 getStringSync(resId: number, ...args: Array<string | number>): string（API 10 起），后者按 args 替换占位符，两条对应的 Resource 重载自 API 20 废弃。
- 〔做法第 2、6 步〕对有效 ID，ResourceManager 自 API 9 提供 getStringArrayValue(resId: number): Promise<Array<string>> 和 getStringArrayValue(resId: number, callback: _AsyncCallback<Array<string>>): void，自 API 10 提供 getStringArrayValueSync(resId: number): Array<string>，三个对应的 Resource 重载自 API 20 废弃。
- 〔做法第 2、6 步〕API 18 起，ResourceManager 对有效 ID 提供 getIntPluralStringValueSync(resId: number, num: number, ...args: Array<string | number>): string 和 getDoublePluralStringValueSync(resId: number, num: number, ...args: Array<string | number>): string，分别按当前语言的整数或小数基数规则选词形，并用 args 格式化，两条 Resource 重载自 API 20 废弃。
- 〔适用情境 / 做法第 2、5、6 步〕API 10 起的 ResourceManager.getColorSync(resId: number): number 同步返回有效 ID 对应的颜色数值，Resource 重载自 API 20 废弃，按颜色模式提供的深浅色限定资源随当前配置参与匹配。
- 〔做法第 3 步〕同一应用跨 HAP/HSP 读取资源时，@kit.AbilityKit 的 application.createModuleContext(context: Context, moduleName: string): Promise<Context> 自 API 12 提供，Context.createModuleContext(moduleName: string): Context 自 API 9 提供并自 API 12 废弃，两者返回指定模块的 Context。
- 〔标题 / 做法第 1、4 步〕中间码 HAR 或字节码 HAR 读取自身资源时，API 22 及以下的数字 ID 接口因 ID 无效抛错，API 23 起在 compatibleSdkVersion 至少为 23 且当前模块 AbilityStage.onCreate 执行后可按 ID 读取，按名接口按资源定义的名称取值。
- 〔做法第 4 步〕ResourceManager 按名称取字符串或字符串数组时，API 9 起有 getStringByNameSync(resName: string): string、getStringArrayByName(resName: string): Promise<Array<string>> 与 getStringArrayByName(resName: string, callback: _AsyncCallback<Array<string>>): void，API 10 起有 getStringByNameSync(resName: string, ...args: Array<string | number>): string 和 getStringArrayByNameSync(resName: string): Array<string>。
- 〔做法第 4 步〕ResourceManager 按名取复数与颜色时，API 18 起有 getIntPluralStringByNameSync(resName: string, num: number, ...args: Array<string | number>): string 和 getDoublePluralStringByNameSync(resName: string, num: number, ...args: Array<string | number>): string，API 10 起有 getColorByNameSync(resName: string): number。
- 〔适用情境 / 做法第 7 步〕@kit.LocalizationKit 的 i18n.System.setAppPreferredLanguage(language: string): void 自 API 11 提供，应用优先加载所设语言的对应资源，系统语言设置本身不受影响，传入 'default' 后应用在冷启动时恢复跟随系统语言。
- 〔做法第 7 步〕ResourceManager 自 API 10 提供 getConfigurationSync(): Configuration，返回的 Configuration.locale: string 可记录当前资源配置中的语言、文字和国家或地区。
- 〔例外与边界 / 做法第 6 步〕API 12 起，ResourceManager.getOverrideResourceManager(configuration?: Configuration): ResourceManager 可用显式传入的配置读取应用自身和系统的差异化资源，该接口缺省参数时使用系统当前配置。
- 〔标题 / 何时使用 / 做法第 1 步〕Android 的 Context.getColor(id) 使用该 Context 的 Resources 和主题，Resources.getColor(id, theme) 在当前配置下将资源 ID 解析成单个整数颜色时直接返回该色值。
