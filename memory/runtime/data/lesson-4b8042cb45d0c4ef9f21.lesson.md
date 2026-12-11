# 源控制器就绪即绑定视频面时，按当前页的面和播放器就绪接线并补齐后到回调

ID：`lesson-4b8042cb45d0c4ef9f21` · 版本：1

[本主题](index.md)

## 何时使用

源 Media3 PlayerView 在控制器就绪后直接 setPlayer，同功能旧页面才按 surfaceCreated 和 PLAYING 双守卫。目标把双守卫放进新页所有绑定入口，先进入页时只出声。

## 适用情境

用于共享播放器服务与 XComponent(SURFACE) 独立就绪的 ArkUI 播放页，规格中的生命周期规则按实际源页面分别落地。

## 例外与边界

- 源实际要求双守卫时保留该契约并在 PLAYING 边沿补挂；底层 AVPlayer 的第一次 surfaceId 初始化仍遵循 initialized 状态。
- 纯音频路径沿用其无视频面配置。旧 surface 或旧控制器已失效时丢弃过期回调。

## 原因

控制器与显示面可以任一先到，播放状态既不代表面就绪，也不保证会再次触发绑定。把旧页规则套到新页会错过首个可渲染时点。

## 做法

1. 读目标页面对应的源 setPlayer 或 surfaceCreated 并标记作用范围，规格分别写控制器就绪即挂与确需双守卫的页面。发现前者写了 PLAYING 门时把附面条件改为当前控制器和 surface ID 有效。
2. 从 XComponent 面就绪、控制器就绪与页面再显示进入同一个挂接入口，只处理当前播放实例和视频面。AVPlayer 首次在 initialized 设置 surfaceId，再 prepare，先到的面或播放器等另一方就绪。已设置过的实例可在 prepared、playing、paused、completed 或 stopped 换面。
3. 只对源确实要求 PLAYING 的路径保留双守卫，并在状态变到 PLAYING 时调用挂接。控制器晚到时在实际就绪边沿更新绑定。

## 可选检查

- 检查先开页面与先起控制器两种顺序，以及返回再显示是否都能交付当前 surface ID。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-5e35bb283520acf3bd35](../../../store/cases/case-5e35bb283520acf3bd35/954c420a6eb53234d9a40e9851863e13e6a2b9e3e2195abc6f71fcfe048dcf4f.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`954c420a6eb53234d9a40e9851863e13e6a2b9e3e2195abc6f71fcfe048dcf4f`
