# 沙箱图片文件交给 Image 字符串 src 前用 fileUri.getUriFromPath 转成 file:// URI；文件读写与 fd 消费者用原路径

## 何时使用

界面实现阶段，把图片服务下载或缓存到应用沙箱的文件交给 Image 组件显示时；编写图片服务交给界面的结果契约时

## 适用情境

图片由应用自己下载、缓存在 context.cacheDir 或 filesDir 下，服务结果携带原始文件系统路径（/data/storage/… 形式，如 localPath 字段）；界面以 Image(字符串) 渲染并在 onError 回退占位图；同一文件可能另有 fileIo.open 或文件描述符消费者（如服务卡片的 formImages）。

## 例外与边界

- src 已是 file:// URI、网络 URL、$r/$rawfile 资源或 PixelMap 时原样传入，不再转换

## 原因

Image 用字符串加载应用沙箱文件时要 file:// 形式的 URI；把原始路径直接交给它会加载失败、进入 onError，占位图让问题看起来像下载失败。契约只写“原始路径”而不写由谁转换时，复制已有组件的加载片段会把同一写法带到其他组件。

## 做法

1. 在交给 Image 的边界转换：加载成功时 src = fileUri.getUriFromPath(localPath)（@kit.CoreFileKit），失败时回到占位；fileIo.open、文件描述符、formImages 等文件消费者继续使用原路径。
2. 图片服务契约分开写“文件系统路径”与“可直接给 Image 的 URI”，并写明由哪一层转换；从已有组件复制图片源表达式时按同一规则核对。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 例外与边界〕Image 的 src 类型是 PixelMap | ResourceStr | DrawableDescriptor；string 源支持网络图片地址、Base64 字符串、相对路径（不支持跨包/跨模块调用该 Image）和 file:// 前缀的应用沙箱 URI（file://<bundleName>/<sandboxPath>），文档写明沙箱路径要先用 fileUri.getUriFromPath(path) 转成应用沙箱 URI 再传入，并要保证文件可读；ArkTS 卡片里的 Image 不支持 http:// 等网络前缀和 file:// 前缀的字符串
- 〔原因〕应用沙箱 cacheDir 下已有下载好的图片文件时，把它的原始文件系统路径（/data/storage/… 形式，不带 file:// 前缀）直接作 Image 的字符串 src，设备上不显示该图片、显示 onError 里回退的占位图
- 〔做法第 1 步〕fileUri.getUriFromPath(path: string): string（API 9 起，模块 @ohos.file.fileuri，用 import { fileUri } from '@kit.CoreFileKit' 导入）同步返回应用自己的文件 URI，格式 file://<bundleName>/<path>；路径中的中文及非数字字母的特殊字符会被百分号编码；参数无效时抛错误码 401；文档写明应用自行拼接的 URI 系统不保证可用，推荐用这个接口取 URI
- 〔做法第 1 步〕fileIo.open、fileIo.openSync(path: string, mode?: number) 的 path 可以是应用沙箱路径或 URI；fileIo.accessSync、fileIo.unlinkSync 的 path 只写应用沙箱路径；fileIo.statSync(file: string | number) 接受沙箱路径或已打开的 fd，自 API 22 起也接受 URI
- 〔做法第 1 步〕卡片数据 formBindingData.createFormBindingData(obj?) 里图片以 'formImages' 为键，值是「图片标识 → 图片文件描述符 fd」的键值对（{'formImages': {'key1': fd1}}）；卡片里的 Image、backgroundImage 用 'memory://<key>' 显示这类图片
- 〔原因〕Image 的 onError(callback: ImageErrorCallback)（API 9 起）在图片加载异常时触发，src 为 AnimatedDrawableDescriptor 时不触发；回调的 ImageError 带 componentWidth、componentHeight（px）、message（API 10 起），API 20 起另有 error（BusinessError，code 为错误码），如 101000 图片源类型无法识别（URI 格式错误或不支持的类型）、102050 沙箱文件路径过长、102051 沙箱文件读取失败（文件不存在或不可读）
