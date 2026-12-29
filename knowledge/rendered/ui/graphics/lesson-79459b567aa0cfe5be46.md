# 界面里画应用自身图标时，不把 layered_image 名字交给 Image：它是分层图标描述文件，不是图片

## 何时使用

界面/主题实现阶段，为应用内界面要显示的应用自身图标（源端 applicationInfo.loadIcon 或 @mipmap/ic_launcher）选定目标资源、把资源名交给 Image 时

## 适用情境

源端在应用内界面（如图标包/提供方列表、关于页）把应用启动图标当图片画出来；目标工程 resources/base/media 下同时有 app.json5 应用图标用的 layered_image.json（内容为 layered-image 前景/背景引用的 JSON 描述文件）和普通图标图片文件，界面按资源名经 $r('app.media.<名>') 交给 Image。

## 原因

按资源名取图的接口把分层图标描述文件当图片名返回时，编译通过，Image 那个位置渲染为空白。

## 做法

1. 返回资源名的接口和 Image($r('app.media.…')) 用工程里实际的图标图片文件；确需分层效果时按文档用 resourceManager.getDrawableDescriptor 取 LayeredDrawableDescriptor 再交给 Image（这条路本次未实测）。
2. 给按名字取资源的接口填返回值前打开 resources/base/media 看同名文件：是 .json 描述文件就不当图片名用。

## 可选检查

- 打开实际显示该图标的界面确认该位置有图（编译通过不证明能画出来）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码与平台资源 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 applicationInfo.loadIcon(pm) 返回应用图标的 Drawable；应用清单没给可取的图标资源时回落到系统默认活动图标；pm 所属用户是带角标的子用户（如工作资料）时，返回的图标另加角标
- 〔适用情境〕安卓 ApplicationInfo.icon 按设备框架资源 config_useRoundIcon 取值：为 false（平台默认，设备没有另设时）取清单的 android:icon；为 true 且应用声明了 android:roundIcon 时取 roundIcon，loadIcon 随之返回 roundIcon 那一份
- 〔适用情境〕安卓 API 26 起 <adaptive-icon> 图标是 AdaptiveIconDrawable：前景、背景两层各 108×108dp，按设备配置的蒙版（config_icon_mask，平台默认是圆角方形，设备可另设）裁切，可见区只是中间 72×72dp，固有尺寸是图层尺寸的 2/3
- 〔原因〕鸿蒙分层图标资源是 media 目录下的 json 文件，内容为 {"layered-image": {"background": "$media:…", "foreground": "$media:…"}}，在 app.json5 或 module.json5 的 icon 里用 "$media:<json 文件名>" 引用
- 〔原因〕ArkTS 里 $r('app.media.<名>') 按资源类型和资源名引用 media 资源，名字里不带扩展名，看引用处分不出指向的是图片还是分层图标 json
- 〔原因〕Image 的数据源是 PixelMap、ResourceStr（含 Resource）或 DrawableDescriptor，支持 svg，其他需要解码的格式以 ImageSource 的 supportedFormats 为准；文档没有写 $r 直接指向分层图标 json 时怎样显示
- 〔原因〕Image($r('app.media.<名>')) 指向 media 目录里的分层图标描述 json 时，编译不报错，Image 所在位置是空白
- 〔做法第 1 步〕resourceManager.getDrawableDescriptor(resId: number, density?: number, type?: number): DrawableDescriptor（API 10 起，同步）：经 this.getUIContext().getHostContext()?.resourceManager 调用，传 $r('app.media.<名>').id；type 缺省 0 取应用自身图标资源、1 取主题资源包里的应用分层图标；失败抛 9001001（资源 ID 无效）或 9001002（没有匹配资源）
- 〔做法第 1 步〕传入的资源是含前景和背景的分层图标 json 时得到 LayeredDrawableDescriptor，是普通图片时得到 DrawableDescriptor；从 '@kit.ArkUI' 导入 DrawableDescriptor、LayeredDrawableDescriptor，用 instanceof 区分，得到的对象可直接交给 Image(...)
- 〔做法第 1 步〕LayeredDrawableDescriptor 的 getForeground()、getBackground()、getMask() 各返回一个 DrawableDescriptor（可交给 Image 或再取 getPixelMap()），自 API 10 起；默认绘制顺序是背景、蒙版、前景
- 〔做法第 1 步〕LayeredDrawableDescriptor.getMaskClipPath(): string 返回系统内置的图标裁切路径，文档示例用 Image(...).clipShape(new Path({ commands: LayeredDrawableDescriptor.getMaskClipPath() })) 把一张普通图片裁成该外形
- 〔做法第 1 步〕bundleManager 返回的 ApplicationInfo 用 iconId（编译时按配置的 icon 生成的资源 id）和 iconResource 表示应用图标；icon 配成分层图标时它们指向的就是那个 json 资源
- 〔做法第 2 步〕构建时 AppScope 目录下的资源文件合入模块相同路径的资源目录，两边有重名文件时以 AppScope 的为准：同名图标资源可能只在 AppScope/resources/base/media 里，或被它覆盖
- 〔做法第 1 步〕DrawableDescriptor 的文档示例效果以真机运行为准，DevEco Studio 预览器不支持
