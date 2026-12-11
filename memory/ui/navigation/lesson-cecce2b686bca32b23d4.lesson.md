# Compose 在切屏分支外清理共享资源时，把切换和释放条件分别写进规格

ID：`lesson-cecce2b686bca32b23d4` · 版本：1

[本主题](index.md)

## 何时使用

源在同一 Composable 内用 if 或 when 切换内容，任务、播放器或订阅的 DisposableEffect 在分支外。目标拆成 Navigation 多页，规格只写某一子页退出就取消、停止或注销。

## 适用情境

用于写共享资源的迁移规格及验收条件，尤其是切换到另一个屏仍要持续的播放、任务或外层订阅。

## 例外与边界

- 源的 effect 在将被移除的分支内，或其键在切屏时会变，规格保留该切换触发的清理或重建。

## 原因

DisposableEffect 的清理取决于 effect 是否离开组合或键是否变化。把外层 effect 的清理写成子页退出，可能在同一功能内部切屏时停止仍在使用的资源，也可能漏掉真正离开宿主的释放。

## 做法

1. 沿 onDispose 找到 effect 所在的组合位置和全部键。切换内容但 effect 仍挂载且键未变时，写明对应导航保留任务和资源。effect 退出或键变时，写下所需取消、停止、释放或重建。
2. 把共享释放写给覆盖相同生命周期的宿主。功能树随 UIAbility 一起结束时，最终释放归该 UIAbility.onDestroy。功能树可单独移除时，归承载这些页面的 Navigation 外层自定义组件销毁。
3. 把子页自己的监听和共享资源的释放分开写。监听只在栈页可见期间有效时用 NavDestination.onHidden 解除，随组件销毁才解除时用 aboutToDisappear。Navigation 首页可见性变化与栈页显隐分别写明。
4. 把切换到同一宿主内子页仍继续运行、退出宿主才取消并释放、重新进入能重新工作的条件写进验收。源键变化要求重建的，增加相应重建判据。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f4de4c0baf567b736a95](../../../store/cases/case-f4de4c0baf567b736a95/4a91ed6ed85947112fda96591e5edd557cb0dd09e6db25063b92355193ac95c6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4a91ed6ed85947112fda96591e5edd557cb0dd09e6db25063b92355193ac95c6`
