# 源端 ACTION_SEND 加 createChooser 分享改用 systemShare 拉起系统分享面板，不用 sendData 隐式 Want

## 何时使用

功能实现阶段，把源端分享按钮或“系统分享面板”占位接成鸿蒙分享能力时

## 适用情境

源端用 Intent(ACTION_SEND) 设 type 为 text/plain、EXTRA_TEXT 为 URL 或文本，再经 Intent.createChooser 打开系统选择器；目标 ArkTS 页面的按钮回调需要拉起系统分享面板。也包括源端 ACTION_SEND 带 EXTRA_STREAM 和读授权分享导出的文件（如系统文件选择器返回的 Uri）。

## 例外与边界

- 源端是应用内自绘的分享面板（逐渠道按钮）时按应用内弹层迁移，不以系统分享面板替代

## 原因

ohos.want.action.sendData 隐式 Want 交给 startAbility 只是请求某个声明了该动作的 Ability，不会弹出系统分享面板；没有匹配方或被拒时走 catch，错误提示掩盖了面板从未出现，编译与静态检查都能通过。

## 做法

1. 用 ShareKit：new systemShare.SharedData({ utd, content }) 构造数据（链接用 HYPERLINK 类型，纯文本用 PLAIN_TEXT 类型），再 new systemShare.ShareController(data).show(context, options) 拉起面板；分享文件（源端 EXTRA_STREAM）时 SharedRecord.uri 填应用沙箱内文件的 URI：系统选择器返回的 file://docs/… 先按该 URI 打开、复制到应用缓存目录（保留原文件名），再用 fileUri.getUriFromPath(副本路径) 填 uri，这条记录的 utd 按文件扩展名取（uniformTypeDescriptor.getUniformDataTypeByFilenameExtension，从 @kit.ArkData 导入，扩展名带点号，如 '.json'；没有预定义类型的扩展名返回 flex. 开头的动态类型）；直接传时面板打开即关（系统分享进程日志 1003703001），应用侧未见异常。写前在 SDK 的 @hms.collaboration.systemShare.d.ts 核对 SharedRecord 字段与 utd 取值，失败分支用源端的分享失败文案。
2. 接这类占位前读占位指向的源端分享实现，确认分享的是文本、链接还是文件 URI；把拉起系统界面的调用列入真机探测，或做一次最小真机点击；文件分享以面板弹出并停留为通过，编译通过和应用侧无异常说明不了面板可用。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码；AOSP android-16.0.0_r4（Intent）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 Intent.ACTION_SEND 投递数据但不指定投给谁，由接收方让用户选发往哪里；用 EXTRA_TEXT 携带要发送的字面文本（可能是带样式的 CharSequence）时 MIME 类型应为 text/plain。Intent.createChooser(target, title) 把目标 Intent 放进 ACTION_CHOOSER 的 EXTRA_INTENT：选择器总是列出全部可选的 activity，即使其中一个已设为首选也照样列出，用户也不能在里面设首选；title 只在目标动作不是 ACTION_SEND、ACTION_SEND_MULTIPLE 时显示（至少 android-36.1 的说明如此，更早版本未核）
- 〔原因〕'ohos.want.action.sendData' 只在 @ohos.ability.wantConstant 的 Action.ACTION_SEND_DATA（发送单个数据记录的操作）里定义，这个模块 API 6 起、API 9 起废弃；替换它的 @ohos.app.ability.wantConstant 里没有这个动作
- 〔原因〕不指定 abilityName 的隐式 Want 交给 startAbility 时，系统按各应用 skills 声明匹配：没有满足条件的组件时启动失败（错误码 16000019，No matching ability is found）；只匹配到一个时直接启动它；匹配到多个 UIAbility 时弹出选择框让用户选
- 〔原因〕在卡里那台真机上，经 startAbility 发出 action 为 'ohos.want.action.sendData'、type 为 'text/plain'、uri 为链接的隐式 Want，点分享按钮后页面停在原处，没有出现分享面板，也没有应用选择框，调用进了失败分支
- 〔做法第 1 步〕systemShare 从 '@kit.ShareKit' 导入（import { systemShare } from '@kit.ShareKit'，HarmonyOS 4.1.0(11) 起，Stage 模型）：new systemShare.SharedData(record: SharedRecord) 用第一条记录构造分享数据，addRecord(record: SharedRecord) 追加记录（超过上限报 1003700001），getRecords() 取全部记录。SharedRecord 里 utd: string 必填（统一类型描述符）；content?: string 放不需授权的内容，包括文本、HTML 文本和 URL；另有 uri?、title?、label?、description?: string，thumbnail?: Uint8Array，thumbnailUri?: string（5.0.0(12) 起），extraData?（不经权限授权转给目标应用）
- 〔做法第 1 步〕utd 取 uniformTypeDescriptor.UniformDataType 的值（import { uniformTypeDescriptor } from '@kit.ArkData'，枚举成员首段 @since 为 API 10）：HYPERLINK = 'general.hyperlink'（超链接）、PLAIN_TEXT = 'general.plain-text'（纯文本）、TEXT = 'general.text'（文本）
- 〔做法第 1 步〕new systemShare.ShareController(data: SharedData) 后调 show(context: common.UIAbilityContext, options: ShareControllerOptions): Promise<void> 拉起系统分享面板（HarmonyOS 4.1.0(11) 起）：context 的声明类型是 UIAbilityContext；options 必传，字段都可选——selectionMode?: SelectionMode（SINGLE 0、BATCH 1）、anchor?: ShareControllerAnchor | string（面板锚点或组件 ID）、previewMode?: SharePreviewMode（DEFAULT 0、DETAIL 1）、excludedAbilities?: Array<ShareAbilityType>（5.0.0(12) 起）。show 可能报 401（参数错误）、1003702001（记录类型不支持：批量和多选模式只支持文件类记录）、1003702002（IPC 数据过大）。on('dismiss', callback) 在面板关闭时回调；on('shareCompleted', callback)（5.1.0(18) 起）在分享操作完成时回调，回调参数带目标 Ability 信息
- 〔适用情境〕安卓 ACTION_SEND 的数据放在 EXTRA_TEXT 或 EXTRA_STREAM：EXTRA_STREAM 是承载数据流的 content: URI，这时 MIME 类型应是该数据的类型（未知用 */*）。API 16 起数据也可经 ClipData 提供，这样能配 FLAG_GRANT_READ_URI_PERMISSION 分享 content: URI；没设 ClipData 时，startActivity 时系统会替它复制进去
- 〔做法第 1 步〕卡里鸿蒙设备上，SharedRecord.uri 直接填系统选择器返回的 file://docs/… 时，分享面板立即关闭，应用侧没有记到异常，系统分享进程日志是 Both content and uri are empty / Parse data failed 1003703001；uri 填应用缓存目录里文件的 getUriFromPath 地址（另带文件名作 title）时，面板正常出现（用 JSON 文件验证）
- 〔做法第 1 步〕uniformTypeDescriptor.getUniformDataTypeByFilenameExtension(filenameExtension: string, belongsTo?: string): string（import { uniformTypeDescriptor } from '@kit.ArkData'；API 11 起）：扩展名要带点号；有多个匹配时返回第一个，查不到预置类型时返回以 'flex.' 开头的动态类型
- 〔做法第 1 步〕常见扩展名对应的预置类型 ID：.json 是 general.json，.csv 是 general.comma-separated-values-text，.ics 是 general.ics，.zip 是 general.zip-archive，.txt 是 general.plain-text，.db、.sqlite 是 org.sqlite.database
- 〔做法第 1 步〕文档选择器 select() 返回的 URI 只带临时读写权限，应用退到后台后失效；返回后用 fileIo.openSync(uri, fileIo.OpenMode.READ_ONLY) 打开得到带 fd 的 File
- 〔做法第 1 步〕复制到缓存目录用到的声明：fileIo.copyFileSync(src: string | number, dest: string | number, mode?: number): void（src 可传 fd，默认完全覆盖目标）、fileUri.getUriFromPath(path: string): string（两者都从 '@kit.CoreFileKit' 导入）；缓存目录是 context.cacheDir，原文件名取 new fileUri.FileUri(uri).name
