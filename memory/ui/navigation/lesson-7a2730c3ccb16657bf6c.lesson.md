# 源模态抽屉默认可拖时，从常驻宿主接开合，按真实行程跟手归位

ID：`lesson-7a2730c3ccb16657bf6c` · 版本：2

[本主题](index.md)

## 何时使用

源 ModalNavigationDrawer 省略 gesturesEnabled 或显式传 true，或 AndroidX DrawerLayout 有可拖的未锁定侧栏。目标规格漏了拖动，或自绘抽屉只有开态左滑、把 Compose 正文起手缩到窄边、越阈值立刻切换、遮罩恒定或返回直接退页。

## 适用情境

用于单个 Stage 页面或 Navigation 壳自绘的模态侧栏，覆盖闭合起手、拖动、松手、遮罩、退出和需要保存的抽屉内容状态。

## 例外与边界

- 源显式禁用手势或锁定时，按原程序开合、点外和返回分支处理。DismissibleNavigationDrawer 或 PermanentNavigationDrawer 的正文联动沿各自容器契约。
- 源使用带 drawerState 的系统返回或预测式返回时保留实际处理层与进度。已有等效开合、命中与状态保存时沿用。

## 原因

开抽屉的手势属于闭合时仍存在的宿主。只在已开面板装手势会漏掉从正文或边缘打开，松手才改布尔值也会丢掉跟手与回弹；恒定遮罩或错误的返回所有权会改变点外关闭和退出结果。

## 做法

1. 在规格写出闭合态从哪里起手、打开后如何拖关、松手阈值和遮罩及返回入口。ModalNavigationDrawer 省略手势开关即允许从整个源包裹内容区起手；未锁定 DrawerLayout 的闭合打开从面板所在侧的边缘起手，打开后拖动实际面板。
2. 已关闭的面板卸载时仍在常驻根 Stack 接水平 PanGesture，方向按源面板侧和 RTL 翻转；源只让根路由拖动时，在活动根且导航栈为空才受理。子节点有优先横滑时用普通 gesture 保留优先级；源由根先接且无子冲突时用 priorityGesture。
3. 源常驻内容保持组合状态，闭合时离屏且退出命中。目标条件挂载时，手势识别后即挂载并按 offsetX 更新位移，归位结束才隐藏无需常驻的面板；关闭后还须恢复的内容状态留在常驻宿主。
4. 在实际关闭锚点与打开锚点之间钳位。Material3 1.3.1、1.4.0、1.5.0 的标准手势用 0.5 行程和 400vp/s，快滑按速度方向，慢拖按行程；DrawerLayout 则按该面板宽度及同档最小速度归位，速度被钳为零时用开度大于一半判定打开。
5. 松手后从当前位移动画归位并按源取消或禁止变更规则回到有效锚点。Compose Material3 1.4.0、1.5.0 的模态抽屉用当前 MotionScheme 的 defaultSpatialSpec 打开和拖后落定、fastEffectsSpec 程序关闭；锁定版实际使用 256ms TweenSpec 且未覆写时用 `Curve.FastOutSlowIn` 同时长归位。
6. 按开度乘有效遮罩 alpha，源标准遮罩值为 0.32 时以当前浅深主题的 scrim 角色乘 0.32 和开度。拦截与点外按 `isOpen`、`gesturesEnabled`、`confirmStateChange` 或源锁定分支决定；源面板规格已给 360dp 上限及结束侧 16dp 圆角且未覆写时，窄屏按可用宽，锚点使用量得的宽度。
7. 将面板面色接到源有效浅深 `surfaceContainerLow` 或显式覆盖资源，系统栏余量由源内容面板承担。保留实际内容槽、Row 间距与 `LocalContentColor`；只有源存在 Divider 或第二行有限制时才加对应线宽或行数。
8. 子层不能消费系统返回时，在活跃 @Entry 的 onBackPress 或实际 NavDestination.onBackPressed 接源 BackHandler。源要求先出栈、再关已开抽屉、最后退出确认时一次只处理一项；跨文件将已开态和关闭回调接到实际壳层返回入口并登记。

## 可选检查

- 分别从闭合的正文或源边缘起手，在打开态测试短拖、快速轻扫、RTL、点外、返回与重开状态。源只在根路由响应时核二级导航可正常横滑或返回。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-4bf86a33fa811a053b60](../../../store/cases/case-4bf86a33fa811a053b60/1431e10a56cfe5950c4c559a3a1c311bb24ddb6ed3ff1ef6b37ddfa3a1eddaa1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`1431e10a56cfe5950c4c559a3a1c311bb24ddb6ed3ff1ef6b37ddfa3a1eddaa1`
- [case-be2a579e8fcdcb8b0a16](../../../store/cases/case-be2a579e8fcdcb8b0a16/9c98f133d2d180ce8945ef872ba85a87c32bae1189de1efd3949fb241137d4c5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`9c98f133d2d180ce8945ef872ba85a87c32bae1189de1efd3949fb241137d4c5`
