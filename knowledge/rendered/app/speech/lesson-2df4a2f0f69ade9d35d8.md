# 安卓 TTS 按正文语言朗读迁到 CoreSpeechKit 时按语言选 person 音色、未安装先下载，不沿用 zh-CN 示例的 person 0

## 何时使用

功能实现阶段，把安卓 TextToSpeech 的按语言朗读迁到 CoreSpeechKit textToSpeech、确定 createEngine 的 language 与 person 参数时

## 适用情境

安卓源端按正文检测语言后调用 setLanguage(Locale)，由系统挑该语言的语音；目标改用 textToSpeech.createEngine，CreateEngineParams 的 language、person、online 都必填，手头参考示例只给了 zh-CN 搭配 person 0 一组取值；要朗读的正文可能不是中文。

## 例外与边界

- 应用只朗读一种语言，且所用 language 与 person 组合已在目标设备上创建引擎并发声时，固定这一组即可

## 原因

安卓只设语言，音色由系统按语言挑选；CoreSpeechKit 的 person 是与 language 并列的独立必填参数，createEngine 对不支持的 person 抛 1002300003（The person is not supported），对不支持的语言抛 1002300002。把示例里 zh-CN 的 person 0 原样用于 en-US，引擎创建失败，英文正文无法朗读，只剩初始化失败提示。设备上的音色还有安装状态，未安装的音色由 downloadVoice 下载。

## 做法

1. 把 language 与 person（连同 style）当作一组决定：用 listVoices 查当前设备支持的音色（API 19 起可直接调 textToSpeech.listVoices，不需先建引擎；更早版本只有已创建引擎上的 engine.listVoices），按检测出的语言取对应的 person 传给 createEngine（CreateEngineParams 只声明了 language、person、online 和可选的 extraParams，没有 style 字段，不能直接写 style；style 是 downloadVoice 参数里的字段），不把示例中 zh-CN 的 person 0 用于其他语言。
2. API 19 起 VoiceInfo 带 status：所需音色的 status 不能确认为已安装时（status 只声明为可选字符串、没有列出取值，不按猜测的常量名判断未安装）先调 textToSpeech.downloadVoice({ requestId, language, person, style }, callback) 触发系统的语音包下载确认，在回调给出的 DownloadResponse 上收到 'complete' 事件后再 createEngine；下载失败抛 1002300008，已下载过抛 1002300010（按已安装继续）。
3. 下载被取消、下载失败或引擎创建失败后，提示并让朗读入口回到可再次点击的状态，不把按语言创建引擎的失败当成一次性的初始化失败锁死。
4. 失败日志打出 BusinessError 的 code 与 message，不只按 error instanceof Error 取消息，否则引擎创建失败被记成未知错误，看不出是音色不支持。

## 可选检查

- 中文、英文正文各点一次朗读，确认两种语言都走到发声或系统下载确认。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（android.speech.tts.TextToSpeech）；不涉及依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕textToSpeech.createEngine(createEngineParams: CreateEngineParams): Promise<TextToSpeechEngine>，另有回调重载 createEngine(createEngineParams, callback: AsyncCallback<TextToSpeechEngine>): void，用 import { textToSpeech } from '@kit.CoreSpeechKit' 导入，API 11（4.1.0）起；声明列出的错误码：401 参数错误、1002300002 语言不支持、1002300003 音色（person）不支持、1002300005 引擎创建失败
- 〔适用情境 / 做法第 1 步〕CreateEngineParams 声明的字段：language: string、person: number、online: number 三个必填（online 注释：0 表示在线、1 表示离线），另有可选的 extraParams?: Record<string, Object>；没有 style 字段，声明也没写 extraParams 认哪些键
- 〔做法第 1 步〕查音色有两种写法：API 19（5.1.1）起的模块函数 textToSpeech.listVoices(queryParams: VoiceQuery): Promise<VoiceInfo[]>，不需要先建引擎；API 11 起已创建引擎上的 TextToSpeechEngine.listVoices(params: VoiceQuery)，有 Promise<Array<VoiceInfo>> 与 AsyncCallback 两个重载；两者都声明 401 参数错误。VoiceQuery 的字段是 requestId: string（注释要求唯一）、online: number 和可选 extraParams，没有按语言过滤的字段，返回的每个 VoiceInfo 自带 language
- 〔做法第 1、2 步〕VoiceInfo 的字段：language: string、person: number、style: string、gender: string、description: string（API 11 起），以及 API 19 起的可选 status?: string（注释只写 Indicates status of the voice）；声明没有列出 status 的取值，也没有对应的枚举类型
- 〔做法第 1、2 步〕卡里那台设备上 listVoices 列出的已安装中文音色是 person 13，英文音色 Laura 是 person 8、未安装，status 记为 GA；这些是该设备 listVoices 返回的数据，英文音色的编号不是 zh-CN 示例里的 0
- 〔原因〕卡里上机实测：language 为 'en-US'、person 沿用 zh-CN 示例的 0 时，createEngine 在设备上失败，英文正文无法朗读（当时的日志没有取出错误码）
- 〔做法第 2 步〕textToSpeech.downloadVoice(downloadParams: VoiceDownload, callback: AsyncCallback<DownloadResponse>): void，API 19（5.1.1）起，只有回调形式；VoiceDownload 的 requestId: string（注释要求唯一）、language: string、person: number、style: string 四个字段都必填；声明列出的错误码：1002300008 下载失败、1002300009 参数错误、1002300010 音色已下载过
- 〔做法第 2、3 步〕downloadVoice 回调给出的 DownloadResponse 带 requestId，并用 on/off 订阅下载过程（API 19 起）：on('start', Callback<string>) 开始下载、on('progress', Callback<string>) 进度变化、on('complete', Callback<VoiceInfo>) 下载完成并给出音色信息、on('cancel', Callback<string>) 用户取消下载、on('error', ErrorCallback<BusinessError>) 下载出错；每种都有对应的 off(type, callback?)
- 〔做法第 2、3 步〕卡里上机实测：对未安装的英文音色调 downloadVoice，系统弹出要求下载该语音包的确认（提示 A Laura voice package is required）；用户取消后可以再次调用并再次弹出确认；卡里那台设备上确认下载后得到 1002300008（下载失败）
- 〔做法第 4 步〕BusinessError<T = void> 声明为继承 Error 的接口，带 code: number（错误码）和可选的 data?: T，message 继承自 Error；可用 import { BusinessError } from '@kit.BasicServicesKit' 导入类型
- 〔适用情境 / 原因〕安卓 TextToSpeech.setLanguage(Locale)：引擎对该 locale 的 isLanguageAvailable 结果为 LANG_AVAILABLE（0）及以上时，取引擎给这个 locale 的默认语音（getDefaultVoiceNameFor）并加载，当前语音随之换成它，之后应用未另设语音（setVoice）时朗读都用这个语音；结果为 LANG_MISSING_DATA（-1，语言数据缺失）或 LANG_NOT_SUPPORTED（-2）时不换语音、直接返回这个值；找不到默认语音或加载失败时返回 LANG_NOT_SUPPORTED；TextToSpeech 还没绑定引擎或连接没建立、locale 为 null、或取不到三字母的 ISO 639-2 语言码或 ISO 3166 国家码时，也直接返回 LANG_NOT_SUPPORTED、不换语音
