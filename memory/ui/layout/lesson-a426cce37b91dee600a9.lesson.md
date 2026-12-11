# SurfaceView 锁画布后直接绘制、同一 Thread 再 start 时，按运行态迁移失效与恢复结果

ID：`lesson-a426cce37b91dee600a9` · 版本：1

[本主题](index.md)

## 何时使用

源 SurfaceHolder 自建渲染线程在 lockCanvas 返回后立即绘制，或 surfaceCreated 对已有 Thread 直接 start。目标 Stage 页面用 Canvas 持续绘制，返回、后台、再显示或旋转草稿只写停帧和重开。

## 适用情境

用于按原行为迁移独立 Surface 绘制循环的可见性和窗口销毁契约。对返回、切后台、同一窗口回前台和 Activity 实际重建分别列运行中、已有线程结束和对话框仍在的结果。

## 例外与边界

- 源循环判空、在尝试失败前已退出，或 surfaceCreated 创建新线程时，按该分支的实际停止与恢复规则；保持已验证的等效结果。
- 仅当兼容规格确认要保留源端退出，且参照机触发该路径实测退出时，执行等效的未捕获失败；尺寸变化未使源 Surface 失效时按源重布局。

## 原因

Surface 可以停止提供画布，而一个曾启动的 Thread 终止后仍无法再次 start。把 Surface 回调等同于页面的统一停帧或无条件复位，会留下源本会退出的画面，或把源回前台的空画面与保留弹窗改成新局。

## 做法

1. 读 run 的 lockCanvas 到绘制和 finally、surfaceCreated 的线程来源、surfaceDestroyed 的停线程与 join，再用生效 configChanges 和参照机把返回、Home、回前台、横竖变化逐项落到源的运行或结束状态。目标仅在 aboutToDisappear 停帧、切回继续旧循环或所有旋转统一重开时，补齐命中的分支。
2. 源实测运行中失效后空画布绘制使进程退出，且契约要求复现时，将后台隐藏接到 @Entry 的 onPageHide，返回和实际横竖重建也接入同一个 Surface 失效入口。活动循环在源等效的下一次取画布处理失败并让异常沿入口传播，确保同一事件只触发一次。
3. 源线程已经结束而新 Surface 仍在同一 Activity 上直接 start 旧线程，且已核该回调异常会被框架记录而不退出时，onPageShow 对应重建空画布并走旧实例启动失败的记录分支；保持黑／空游戏区和仍在的弹窗。源返回先关闭当前浮层时按源顺序逐层关闭，再退出页面。
4. 源横竖改变确实重建 Activity，且旧循环正常结束时，关闭旧窗直接 show 且无重开规则的浮层，再按新窗口几何、仍有效的进入参数初始化视图和新循环。源是同实例可见性切换时继续按第 3 步；已有正常判空且会取消、重新注册的循环沿其实际时序。

## 可选检查

- 分别从运行中、结束后带浮层操作返回、Home→回来和横竖切换，核进程退出、空画面/层数、重开的窗口几何与进入参数。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-d3f1bcc562a64e5f56f7](../../../store/cases/case-d3f1bcc562a64e5f56f7/5c0afd723a88fe2ebd2bd100b43aeab602cd42264e70eb03e30e4e9cb7ea012f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5c0afd723a88fe2ebd2bd100b43aeab602cd42264e70eb03e30e4e9cb7ea012f`
