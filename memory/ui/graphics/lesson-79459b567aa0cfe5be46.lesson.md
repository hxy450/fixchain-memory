# 界面里画应用自身图标时，不把 layered_image 名字交给 Image：它是分层图标描述文件，不是图片

ID：`lesson-79459b567aa0cfe5be46` · 版本：1

[本主题](index.md)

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

## 来源（按需复核）

- [case-ed65e033778cf2b65714](../../../store/cases/case-ed65e033778cf2b65714/c529965675567b91802e228b6316fa7086ee0cec1d090094e7f39d475da689a5.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c529965675567b91802e228b6316fa7086ee0cec1d090094e7f39d475da689a5`
