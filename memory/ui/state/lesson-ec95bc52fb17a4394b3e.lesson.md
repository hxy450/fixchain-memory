# 源端只在 onConfigurationChanged 里按方向改界面时，目标挂载时不补执行该动作

ID：`lesson-ec95bc52fb17a4394b3e` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，把源端方向变化回调里改界面状态的逻辑接到目标监听、决定页面挂载时的初始状态时

## 适用情境

源 Activity 以 configChanges（含 orientation、screenSize）接管旋转，页面只在 onConfigurationChanged 里按新方向改控件状态（如横屏收起卡片），视图创建路径只按偏好或默认值初始化；目标用 mediaquery 或窗口尺寸变化监听实现。

## 例外与边界

- 源端视图创建路径本身读取方向，或有 layout-land 变体时，挂载时照源端按当前方向取初始状态

## 原因

该回调只在配置变化发生时执行；挂载时按当前方向补跑一次，事件动作就变成了进入页面的初始状态，盖过保存的偏好。

## 做法

1. 这段动作只放进方向或窗口变化监听；挂载时只按偏好或默认值初始化，不按当前 matches 补执行回调分支。
2. 规格和派工带触发时机写成两条验收（转到横屏时收起且不落盘、转回按偏好恢复；横屏下直接进入按偏好显示），不缩写成“横屏强制收起”。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-7e4a66ac9182632936e8](../../../store/cases/case-7e4a66ac9182632936e8/3bdece58f800f8cd9b437428daf75b5a4736d00562c3bf4482e65efc9ce847d8.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3bdece58f800f8cd9b437428daf75b5a4736d00562c3bf4482e65efc9ce847d8`
