# 带参 $r 字符串资源里的字面百分号不照搬 Java 的 %% 转义：组件经 $r 传参显示时写单个 %

## 何时使用

界面实现阶段，为动态文本新建或转写带 %d/%s 占位的 string.json 资源，并在 Text 等组件中用 $r('app.string.x', 参数) 显示时

## 适用情境

源端用字符串拼接（如 "$n %"）或 String.format/getString 生成含字面百分号的文本，Android 格式串里字面百分号写作 %%；目标在 base/element/string.json 建带占位符的资源，由组件的 $r(name, args) 格式化显示。

## 例外与边界

- 资源值不带格式参数、按原文直接显示时，百分号不参与格式化，按源文案原样写

## 原因

Java/Android 的 String.format 用 %% 表示字面百分号；照搬进 ArkUI 资源后，在已观察的 HarmonyOS 6.1（API 23）设备上 Text($r('app.string.x', n)) 只替换 %d，%% 原样显示，进度一类文本变成“0 %%”。编译和资源校验都不报错，只确认资源键能解析发现不了。

## 做法

1. 组件经 $r 传参显示的资源值里，字面百分号写单个 %（例：%d %）；资源值改由 resourceManager 的 getStringSync(resId, ...args) 或 getStringByNameSync(resName, ...args) 带参格式化（不经组件 $r）时，这两个接口的文档写 %% 转义为 %，字面百分号按文档写 %%；源端本是字符串拼接时，资源值按源端拼出的字面结果写，不套用 String.format 的转义。
2. 转写完成后检索工程里其余带格式参数且含 %% 的资源值（rg -n "%%" entry/src/main/resources/*/element/string.json），其中经组件 $r 传参显示的同样改写，经 resourceManager 带参接口格式化的按第 1 步保留 %%。

## 可选检查

- 新建带参资源后，用规格样值（如 0、50、100）看一次组件实际渲染的整段文本

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 源码 android-36.1（java.util.Formatter、android.content.res.Resources、android.content.Context）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 做法第 1 步〕ArkUI 全局函数 $r(value: string, ...params: any[]): Resource（首段 @since 7，不用导入）：value 写 'app.string.<资源名>'，params 依次替换资源值里的占位符（文档示例：资源值含 %1$s、%2$d 时写 $r('app.string.label', 'aaa', 444)）；返回的 Resource 把这些参数放在 params?: any[]（首段 @since 9）
- 〔适用情境〕安卓 java.util.Formatter（String.format 用的格式化器）里 %% 是一个转换，输出一个字面 '%'；格式串里其他的 % 都被当作格式说明符的起点，按「[参数索引$][flags][宽度][.精度]转换符」往后解析：% 落在串尾时抛 UnknownFormatConversionException（End of String），后面的字符拼不成合法说明符时也抛 IllegalFormatException 的子类（多为 UnknownFormatConversionException）
- 〔适用情境 / 例外与边界〕安卓 Resources.getString(int id, Object... formatArgs) 用 String.format(当前配置的首选 Locale, 资源原文, formatArgs) 格式化，Context.getString(int, Object...) 转调它，%% 在这一步才变成 %；不带格式参数的 getString(int id) 直接返回资源文本（getText(id).toString()），不经格式化，资源值里的 %% 原样保留为两个字符
- 〔原因 / 做法第 1 步〕组件经 $r 传参格式化这条路径，文档（资源访问「方式一」的说明块）只写了资源值含 %1$s、%2$d 这类占位符时用 $r('app.string.label', 'aaa', 444) 依次替换，没有写 %% 怎么处理；资源分类表 string 一项写「若想在字符串中添加占位符并对其进行格式化，请参考 getStringSync 接口」，指向的是 resourceManager 同步接口的说明
- 〔原因 / 做法第 1 步〕在 HarmonyOS 6.1.0（API 23）设备上，string.json 资源值为 `%d %%` 时，Text($r('app.string.x', 0)) 显示「0 %%」：只替换 %d，%% 原样显示；资源值为 `%d %` 时显示「0 %」
- 〔做法第 1、2 步〕resourceManager 同步接口 getStringSync(resId: number, ...args: Array<string | number>): string 与 getStringByNameSync(resName: string, ...args: Array<string | number>): string（首段 @since 10；resourceManager 从 @kit.LocalizationKit 导入，实例取 context.resourceManager）按 args 依次替换格式化占位符：文档写支持 %d、%f、%s、%%、%数字$d、%数字$f、%数字$s，%% 转义为 %（如 %%d 格式化后为 %d），%数字$ 里的数字是从 1 开始的参数索引（%1$d 用 args[0]）；格式化失败时 getStringSync 抛 9001007、getStringByNameSync 抛 9001008；文档没写单个 % 在这条路径上怎么处理。复数的 getIntPluralStringValueSync 等 Sync 接口（API 18 起）的 args 说明相同；以 Resource 对象为入参的 getStringSync(resource, ...args) 自 API 20 废弃
- 〔做法第 1 步〕Text(content?: string | Resource, value?: TextOptions)（首段 @since 7）：content 可以是 $r 返回的 Resource，也可以是直接拼好的字符串，不传时默认 ' '；组件含 Span 子组件且没有设置属性字符串时 content 不生效、显示 Span 的内容
