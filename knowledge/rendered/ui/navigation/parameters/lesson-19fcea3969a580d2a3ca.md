# 本应用 Activity 声明了某 MIME 的 VIEW intent-filter 时，点该类型文件先路由到应用内页面，其余再交系统打开

## 何时使用

功能实现阶段，实现文件列表条目点击和“打开方式/按类型打开”的分类型路由时；规格提取阶段写文件打开映射时

## 适用情境

安卓文件管理器点击文件或在打开方式里选类型时发 ACTION_VIEW（或经选择器），本应用自己的 Activity（如文本编辑器）在 AndroidManifest 声明了 text/* 等 MIME 的 VIEW intent-filter，所以这些类型在安卓上回到应用内页面；目标里对应的页面是 Navigation 下的 NavDestination。

## 原因

隐式 Want 只匹配在 module.json5 skills 里声明了受理能力的 Ability，NavDestination 页面不参与匹配；把所有文件一律交给系统打开，本应用自己处理的类型就落到系统预览或“没有可用应用”，应用内页面没有任何入口。

## 做法

1. 从 AndroidManifest 列出本应用 Activity 的 VIEW intent-filter（mimeType、扩展名），打开逻辑先按 MIME 或扩展名把这些类型 pushPathByName 到对应的应用内页面，其余类型再用隐式 Want 交给系统；“打开方式”里按类型打开（如选 Text）同样进应用内页面。
2. 规格写文件打开映射时，把本应用自己处理的 MIME 和进入的页面写进验收与对接点，不只写“交给系统打开”；外部应用拉起本应用页面的入口另按 intent-filter 映射 skills。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（另取 AOSP android-13.0.0_r83、android-13.0.0_r84、android-14.0.0_r1 的 ResolveIntentHelper 与 android-16.0.0_r1 的 SaferIntentUtils、ResolveIntentHelper）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓隐式 Intent 的解析是拿 Intent 去和已安装各应用包里的全部 <intent-filter> 匹配，发起调用的应用自己的 Activity 也在其中（Android 14 即 API 级别 34 起的系统上、发起方 targetSdk 为 34 及以上时，没有 setPackage、setComponent 的隐式 Intent 启动 Activity 只匹配 exported 的 Activity，自己应用里未导出的也被滤掉；Android 13 及以下没有这道过滤）；参与匹配的类型是 Intent 自己设的类型，没设类型时 content: URI 取它的提供方 getType 返回的类型，其他 scheme 按无类型算；过滤器的 <data android:mimeType> 写成 "text/*" 这类「主类型/*」时，按主类型匹配任一子类型（text/plain、text/html 等都命中）；Intent 的类型写 */* 时，类型这一项和任何声明了数据类型的过滤器都对得上，写 text/* 这类时和列了任一 text/ 子类型的过滤器对得上；声明了数据类型的过滤器不接无类型的 Intent，没声明数据类型的过滤器不接带类型的 Intent；类型之外 scheme 也要对得上：过滤器只写 mimeType、没写 scheme 时，只接 content:、file: 或不带 URI 的 Intent，写了 scheme 的要列出 Intent 数据的 scheme；框架的 MIME 匹配区分大小写；要被 startActivity 发出的隐式 Intent 找到，Activity 的过滤器通常要含 android.intent.category.DEFAULT
- 〔原因〕隐式 Want（不填 abilityName）由系统拿 want 的 action、entities、uri、type（以及 parameters 里的 linkFeature）去和已安装应用组件在 module.json5 skills 标签里声明的 actions、entities、uris 匹配；skills 标签标识的是 UIAbility 或 ExtensionAbility 组件能接收的 Want，Navigation 里的 NavDestination 页面不是这类组件、没有 skills，不参与匹配；parameters 里没有 linkFeature 时，action、entities、uri、type 四项都匹配通过，该组件才会出现在应用选择器里
- 〔原因〕用隐式 Want 启动时：没有匹配的应用组件则启动失败，UIAbilityContext.startAbility（如 startAbility(want: Want, options?: StartOptions): Promise<void>，API 9 起）报错误码 16000019（No matching ability is found）；只匹配到一个则直接启动它；匹配到多个 UIAbility 时弹出选择框让用户选
- 〔原因 / 做法第 1 步〕用 startAbility 打开文件时，action 写字符串 'ohos.want.action.viewData'（当前的 @ohos.app.ability.wantConstant 里没有这个常量，只有自 API 9 起废弃的 @ohos.ability.wantConstant 里有 Action.ACTION_VIEW_DATA）；uri 必填，格式 file://<bundleName>/<沙箱内路径>，可用 fileUri.getUriFromPath(path: string): string（从 @kit.CoreFileKit 导入，API 9 起）由沙箱路径换得；type 可选，推荐 UTD（如 'general.plain-text'），也兼容 MIME（如 'text/xml'、'image/*'），不支持 '*/*'，不传时系统按 uri 的后缀判断文件类型去匹配，传了就要与 uri 的文件类型一致，否则匹配不到应用；要给目标方读写授权，在 flags 里加 wantConstant.Flags.FLAG_AUTH_READ_URI_PERMISSION（0x00000001）、FLAG_AUTH_WRITE_URI_PERMISSION（0x00000002）（wantConstant、Want 从 @kit.AbilityKit 导入）
- 〔原因 / 做法第 1 步〕文件打开的应用选择弹框里不列出调用方自己，除非另设：want.parameters 的 showCaller 缺省 false，调用方本身作为目标方匹配成功时也不在弹框里展示，设为 true 才展示；ohos.ability.params.showDefaultPicker 缺省 false，由系统策略或默认应用设置决定直接拉起应用还是弹框，设为 true 时总是弹框
- 〔做法第 1 步〕NavPathStack.pushPathByName(name: string, param: unknown, animated?: boolean): void（API 10 起；animated 自 API 11 起，缺省 true）把 name 对应的 NavDestination 入栈并传入 param；另有带返回结果回调的重载 pushPathByName(name: string, param: Object, onPop: Callback<PopInfo>, animated?: boolean): void（API 11 起）；name 要先在路由表（系统路由表 router_map.json 或自定义路由表）里注册，传入未注册的名字时跳转失败；pushDestinationByName(name: string, param: Object, animated?: boolean): Promise<void>（API 11 起）同样入栈，以 Promise 返回结果，错误码有 100005（Builder function not registered）、100006（NavDestination not found）
- 〔做法第 1 步〕按扩展名或 MIME 判文件类型可用 @kit.ArkData 的 uniformTypeDescriptor（API 11 起）：getUniformDataTypeByFilenameExtension(filenameExtension: string, belongsTo?: string): string 的扩展名要带点（如 '.txt'），有多个匹配时返回第一个，查不到预置类型时返回以 'flex.' 开头的动态类型；getUniformDataTypeByMIMEType(mimeType: string, belongsTo?: string): string 按 'type/subtype' 查；getTypeDescriptor(typeId: string): TypeDescriptor 取得的 TypeDescriptor 用 belongsTo(type: string): boolean 判断是否归属某类型（与所给类型相同也返回 true，如判断是否属于 'general.text'），其 mimeTypes（API 12 起）列出关联的 MIME
- 〔做法第 2 步〕让其他应用以文件打开方式拉起本应用：文档要求在 module.json5 对应 UIAbility 的 skills 里写 actions ["ohos.want.action.viewData"]，uris 里写 scheme "file"、type（推荐 UTD，也可 MIME）和 linkFeature "FileOpen"（必填、区分大小写）；被拉起的 UIAbility 从 want.uri 取文件 URI：首次创建时在 onCreate(want, launchParam) 里取，已经启动的实例再次被拉起时系统调 onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam)
- 〔原因〕用隐式 viewData Want 把文件交给系统打开时，卡里的测试设备上 .txt 文件只进入系统的预览界面，没有编辑和保存入口；无扩展名、以点开头的文件只得到系统提示 No options to open with（没有可用的打开方式）
