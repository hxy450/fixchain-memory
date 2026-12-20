# 源端失败处理把异常交给日志、界面错误字段取本地化资源时，目标不把 Error.message 当界面文案：原始异常只进 hilog

## 何时使用

功能实现阶段，迁移服务或 ViewModel 的 catch 与失败处理（fail、onError 一类），决定写进界面状态的错误文案与日志内容时

## 适用情境

源端 catch 把异常交给 Log.e 等诊断日志，界面状态的 error 字段取字符串资源（如“播放失败”），取消一类异常另行重抛或忽略；目标播放条、提示行直接渲染状态里的错误文本；目标 catch 准备优先用非空的 Error.message，资源文案只作兜底。

## 原因

异常消息是写给开发者的技术文本，没有本地化，内容随底层实现变化（如文件描述符错误显示成 Bad file descriptor）；写进界面状态后用户看到原始异常，源端的本地化失败提示只在消息为空时才出现。

## 做法

1. 沿源端 catch 到失败处理分别核对两个去向：日志参数收原始异常（按工程的 hilog 约定记录 String(error)，或 BusinessError 的 code 与 message），界面错误字段取与源端同一个字符串资源（代码内取值传 $r('app.string.x').id）；不写“Error.message 优先、资源兜底”。
2. 保留源端的分流：取消一类异常照源端重抛或提前返回，过期请求不改当前状态，只有当前请求的失败才写失败状态。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（android.util.Log）；不涉及平台资源和依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕设备上有一例语音合成失败时，catch 到的异常 message 是英文技术文本 'Bad file descriptor'，不是面向用户的本地化提示；这段文本放进界面状态时，界面原样显示它（设备 UI dump 里看到）
- 〔原因〕Core File Kit 基础文件 IO 错误码 13900008 的错误信息是固定的英文文本 'Bad file descriptor'（错误描述为异常的文件描述符，可能原因是文件描述符已关闭或读写权限不匹配）
- 〔原因〕应用取资源时，系统按当前设备状态（语言、区域、横竖屏、设备类型、颜色模式、屏幕密度等限定词）优先从匹配的限定词目录里找这个资源；没有匹配的限定词目录、或目录里没有这个资源时才取 base 目录；rawfile 和 resfile 不按设备状态匹配
- 〔做法第 1 步〕hilog.error(domain: number, tag: string, format: string, ...args: any[]): void（从 '@kit.PerformanceAnalysisKit' 导入 hilog）：domain 取 0x0–0xFFFF，超出范围时日志打印不出来；tag 按声明超过 32 字节的部分被截断（文档建议不超过 31 字节、不用中文）；format 里的参数写成 %{public}s、%{private}d 这类，%s 支持 string、undefined、boolean、null，%d、%i 支持 number、bigint，%o、%O 打印 object、undefined、null（API 20 起）；参数个数和类型要和格式串里的标识一一对应
- 〔做法第 1 步〕hilog 格式参数不写隐私标识时缺省为 private：非 debug 应用里 private 参数输出为 <private>，只有标了 {public} 的参数明文输出；debug 应用没有隐私管控，不论参数标的是哪种隐私标识，都明文输出
- 〔做法第 1 步〕BusinessError<T = void> extends Error（@ohos.base，从 '@kit.BasicServicesKit' 导入）：code: number 是错误码，data?: T 是附加信息，message 继承自 Error
- 〔做法第 1 步〕ResourceManager.getStringSync(resId: number): string（API 9 起）同步返回资源 ID 对应的字符串，resId 写 $r('app.string.x').id（Resource.id: number）；参数类型错抛 BusinessError 401，资源 ID 无效抛 9001001，按 ID 找不到匹配的资源抛 9001002，资源循环引用抛 9001006；带占位符的字符串用 getStringSync(resId: number, ...args: Array<string | number>)（API 10 起，支持 %d、%f、%s、%%、%1$s 这类，格式化失败另抛 9001007）；入参为 Resource 对象的 getStringSync(resource: Resource) 自 API 20 起废弃，替代是入参为 resId 的这个
- 〔做法第 1 步〕Context.resourceManager: resmgr.ResourceManager（API 9 起）是取资源的入口；application.getApplicationContext(): ApplicationContext（API 14 起，只在 Stage 模型下用，从 '@kit.AbilityKit' 导入 application）不依赖 Context 基类就能取到应用上下文，内部错误抛 16000050，重复调用时每次生成新的 ApplicationContext 对象
- 〔做法第 1 步〕跨 HAP/HSP 包获取资源时，要先用 application.createModuleContext 创建对应 module 的 context，再调用入参为 resName 或 resId 的资源管理接口；入参为 Resource 对象的接口比入参为 resName、resId 的耗时更长
- 〔做法第 1 步〕HAR 模块访问 HAR 自身资源时：API 22 及之前，中间码 HAR、字节码 HAR 通过资源 ID 相关接口访问资源会因 ID 无效抛异常；从 API 23 起，compatibleSdkVersion 配成 23 及以上时，在当前 Module 的 AbilityStage 的 onCreate() 回调执行之后，中间码 HAR、字节码 HAR 通过资源 ID 相关接口可以正常访问（文档只写了 compatibleSdkVersion 配成 23 及以上这一种情形）
- 〔做法第 1 步〕$r 取到的 Resource 对象里的资源 ID 在应用重新编译时会变，不是固定值；文档不建议缓存资源 ID，确需缓存时要先固定资源 ID
- 〔适用情境 / 做法第 1 步〕Android 源码（android-36.1）里，android.util.Log.e(tag, msg, tr) 先输出 msg，再输出 tr.printStackTrace() 的完整堆栈（含 cause 链）；沿 cause 链先遇到 UnknownHostException 时不输出堆栈，先遇到 DeadSystemException 时只输出一行 'DeadSystemException: The system died; earlier logs will point to the root cause'；两个参数的 Log.e(tag, msg) 只输出 msg
