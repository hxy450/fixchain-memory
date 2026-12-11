# 源面板留在固定底栏上方且显隐与 peek 状态独立时，在布局内实现三态和返回

ID：`lesson-3ccfd45f885cf73e49f8` · 版本：1

[本主题](index.md)

## 何时使用

源 CoordinatorLayout 内的 BottomSheetBehavior 提供 peek 与展开，外层可 GONE，隐藏后复位 COLLAPSED；固定导航仍可见。目标以 Hidden 作为永久初值，或用窗口 bindSheet(LARGE) 盖住底栏、把关闭当停播。

## 适用情境

用于有常驻宿主的非模态面板，展开、折叠与外层显隐各保留源业务作用。

## 例外与边界

- 源真正以 BottomSheetDialog 打开且遮盖底栏时，走窗口弹层。源 HIDDEN 有另一个可达出口或确有结束动作时，按源分支执行。

## 原因

窗口级弹层不能继承页内几何，混写外层显隐与手势状态会使面板无法第一次出现，或收起就停止业务。

## 做法

1. 由外层显隐和面板状态分别控制构建与位置。源初始化 COLLAPSED 就用它作初值，源 hide 和 HIDDEN 回调会隐藏并折回 peek 时，写成统一出口，下一次显示从 peek 开始。
2. 将面板放在底栏上方有界 Stack 的顶部。展开时位移 0，收起时下移可用高减 peek 高，完全隐藏时退出显示区。裁剪超出区域，保留底栏为可见同级，沿源手势阈值回弹。返回先收展开层，再交给壳；停播走源对应动作。
3. peek 外观取源 peek 层的实际底色、阴影与图标主题色；源没有阴影时省去目标阴影。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-590e7a719e7ced6a558d](../../../store/cases/case-590e7a719e7ced6a558d/a06d50e4608fc813ee38b5709db5b02832a251760aec789ba9ab960201db143a.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:5
  卡片版本：`a06d50e4608fc813ee38b5709db5b02832a251760aec789ba9ab960201db143a`
