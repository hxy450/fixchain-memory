# 非 inclusive 的 popUpTo(起始页) 加 launchSingleTop：保留起始页、弹掉其上页面，栈顶已是目标就不再压栈

ID：`lesson-c0a3063ad2bbd242de3e` · 版本：2

[本主题](index.md)

## 何时使用

导航实现与返修阶段，把深链、桌面快捷方式或通知入口里带 popUpTo(startDestination) 与 launchSingleTop 的跳转映射到 NavPathStack 时

## 适用情境

源端入口先处理优先级更高的分支（如带有效 ID 时直接进详情并返回），其余情况 navigate 到某目的地，带非 inclusive 的 popUpTo(startDestination) 与 launchSingleTop；目标起始页已在栈底，可能是欢迎页或某个 Tab，上面可能还压着详情页。

## 例外与边界

- popUpTo 带 inclusive = true 时起始页也一起弹出，按重建返回栈处理，不适用本条

## 原因

非 inclusive 的 popUpTo 保留起始页、只弹它上面的页面；launchSingleTop 在弹栈后的栈顶已是同一目的地时不再叠加。只写 push 会把它叠在现有的详情页或同名页上，按返回先回到旧页；弹到一层再替换栈底会丢掉起始页，起始页是欢迎页时按返回回不到它。

## 做法

1. 先弹出起始页之上的全部页面（保留起始页本身），再看栈顶：已是目标目的地就结束，否则 push；不替换起始页。用实际路由走一遍：起始页上方有详情页时，打开后按一次返回回到起始页；起始页就是该目的地时栈保持一层。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ab95b45f8aa8982a11c5](../../../../store/cases/case-ab95b45f8aa8982a11c5/20b3ceca7f7cdb4906791cff2ca3531a4f4eea446b8cb552358965633b886df7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`20b3ceca7f7cdb4906791cff2ca3531a4f4eea446b8cb552358965633b886df7`
