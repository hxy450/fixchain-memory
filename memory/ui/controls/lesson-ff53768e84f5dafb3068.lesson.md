# 源 Snackbar 有动作、关闭钮、结果或宿主排队时，保留同一层提示和逐条结束

ID：`lesson-ff53768e84f5dafb3068` · 版本：2

[本主题](index.md)

## 何时使用

源调用提供 actionLabel、withDismissAction 或读取 SnackbarResult，目标用 showToast、Toast 加确认框，或把所有消息定时放入同一单槽。 源 Material3 SnackbarHostState.showSnackbar 先后提交带或不带 actionLabel 的消息，或显式指定 duration，目标共用单槽 4 秒计时并用新消息覆盖前一条。

## 适用情境

用于同一个宿主中逐条显示的操作结果、恢复提示和带动作的消息。完成需要通知原调用者结果时，保留 ActionPerformed 或 Dismissed。

## 例外与边界

- 源用了显式替换、主动取消或自己的时长规则时按该路径。实际时长受源无障碍推荐时间影响时保留该放宽或有效策略。

## 原因

系统 Toast 没有对应的动作、关闭控件及 SnackbarResult 通道。用另开确认弹窗代替会改变用户动作与排队。 时长缺省取决于动作是否存在，宿主只显示队首并等待它完成。统一短定时或覆盖会让用户来不及操作，或丢失前一条提示。

## 做法

1. 从每个源 showSnackbar 调用取 actionLabel、withDismissAction、duration、结果消费和宿主位置。任一需要动作、关闭、结果或宿主队列时使用同宿主的 Snackbar；纯文字提示只有不依赖这些行为且位置时长等效时可用 Toast。显式 duration 优先；省略时无 actionLabel 用 Short（普通 4000ms），有 actionLabel 用 Indefinite（按事件关闭）。显式 Long 普通 10000ms，有限时长按源无障碍计时策略取有效值。
2. 每个实际 Snackbar 宿主保留一个队列，只为队首显示及计时。用源的主题背景、文字与按钮颜色绘制，显示实际 actionLabel 和关闭钮；当前动作返回 ActionPerformed，手动关闭或超时返回 Dismissed，调用取消清理它自己的条目。完成后展示下一条，业务动作以源返回值为条件。
3. 用贴近源的页内或叠加宿主承载提示。源为底栏或悬浮按钮保留空间时，按实际布局定位和避让尺寸设底部偏移，沿源入退场动效。源共享入口能力缺项时补齐入口并让调用方消费结果。

## 可选检查

- 排两条独立消息，分别测动作、关闭、取消和超时；在有底栏或悬浮按钮的页面核提示和原控件都可操作。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-0848ab137044cb92d1bc](../../../store/cases/case-0848ab137044cb92d1bc/1b8dbd30951aec40912fda717800da9383cdc52429f479cbae2d27c1fd708e37.json) · 结论：diagnosis, recommendation:4
  卡片版本：`1b8dbd30951aec40912fda717800da9383cdc52429f479cbae2d27c1fd708e37`
- [case-16e909b950f12edb0251](../../../store/cases/case-16e909b950f12edb0251/28d112a27b9b47906a4e3406f86c88a5bea25e266e222866401d9558335f86b6.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`28d112a27b9b47906a4e3406f86c88a5bea25e266e222866401d9558335f86b6`
