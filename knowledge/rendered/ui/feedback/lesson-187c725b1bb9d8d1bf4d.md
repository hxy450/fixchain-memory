# 源端单一提示宿主（SnackbarHost、三方提示条库的全局队列）用唯一宿主按源端排队与时长展示；每个结果态要有渲染分支，catch 写入的状态要有消费方

## 何时使用

页面转换与功能接线阶段，把源端 Snackbar 结果反馈和规格里的操作状态落成 ArkUI 提示，并给成功与失败分支接通界面时；把三方提示条库（makeText(...).show() 一类全局队列提示）迁成目标提示组件时

## 适用情境

源端页面只有一个 SnackbarHost，按顺序显示操作结果，showSnackbar 可能带 actionLabel；目标规格给出含 error 的操作状态，并要求失败时报错且不留成功状态；目标页用条件渲染的底部浮层或单槽定时器实现提示。 也包括源端经三方提示条库显示（Lib.makeText(activity, 文案, 样式, 容器).show()），库内管理器全局串行排队、提供 cancelAll，应用侧只留样式常量；目标准备做成页面自持、@Param visible 驱动的单条组件。 也包括通用映射表把 Snackbar 写成 promptAction.showToast，共享提示组件据此只调用 Toast。 源端本来就用 Toast.makeText 显示的提示不在这条范围内，仍按 Toast 迁移，不并进 Snackbar 宿主。 也包括源端调用点给 Snackbar 设了锚点控件或下边距，而目标提示条由全局宿主统一绘制。

## 原因

拆成多个互不排斥的浮层会叠在一起；单槽覆盖会丢掉 SnackbarHostState 中排队等待的结果，把带动作的提示按固定秒数自动关闭会让动作来不及点；定义了 error 枚举却没有渲染分支，失败就没有任何提示；catch 只写状态不渲染，验收条目写了也等于没做。三方提示条库的队列在库内，页面自持的单条组件只能表达一次性提示，连续结果互相覆盖，也没有 cancelAll。

## 做法

1. 用一个宿主管理当前提示，任何时刻最多一条：源端 showSnackbar 挂起排队时，后续提示入队，当前提示结束（超时、点动作或关闭）后再取下一条；源端调用方显式取消旧提示，或当前决策批准只保留最新结果时，才改为新提示替换旧提示。源端 showSnackbar 带 actionLabel、withDismissAction 或读取 SnackbarResult 时，不按通用映射表改成 showToast（Toast 没有动作与关闭钮，也不回传结果），由该宿主实现动作、关闭钮与结果。
2. 源端经三方提示条库显示时，做成应用级单例队列加宿主组件（宿主放在库调用传入的容器对应位置），提供 cancelAll；显示时长、入场与出场动画、出队时机与是否拦截触摸按库实现取值（取库制品核对；例：Crouton 管理器在入场动画加显示时长后移除、出场动画结束才放下一条、不拦截触摸），不凭样式常量类自定过渡时长。
3. 时长按源端调用推导：显式传 duration 时照用；未传时 Material3 showSnackbar 无 actionLabel 为 Short（4 秒），有 actionLabel 为 Indefinite，常驻到点动作、关闭或离页；源端用的是 Material（非 3）库的 showSnackbar 时，未传 duration 一律为 Short，带 actionLabel 也不常驻；与评审口径不同时在迁移报告登记差异。
4. 状态接口列出的每个结果态都在 build 里找到渲染分支；确要留给接线阶段，在占位登记里写明“某态需渲染什么”，不只登记状态回填。每个 catch 写入的状态都要有消费它的分支，不同操作不借用同一个状态。
5. 宿主里提示条的纵向位置按源端调用点确定：没另设时照源端的缺省位置摆，不一定是屏幕最底（Compose material3 Scaffold 里的 SnackbarHost：有悬浮按钮时在悬浮按钮之上，否则在 bottomBar 之上，两者都没有才在底部窗口内缩之上；View 体系的 Snackbar 贴所在父容器——向上找到的 CoordinatorLayout 或窗口内容根——的底边，同一父容器里的底部栏不会自动避开），要避开的高度算进提示条下边距；调用处设了 anchorView（setAnchorView）时显示在该控件上方，把底部导航、日期栏等需要避让的高度算进提示条下边距。宿主与发出提示的页面分属不同执行者时，把锚点要求交给宿主实现者。

来源支持：6 张卡 · 已知 5 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 androidx.compose.material3:material3-android 1.4.0（字节码、源码包）；com.google.android.material:material 1.0.0（aar）、1.1.0、1.14.0（源码包）、1.12.0、1.14.0（样式资源）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕PromptAction.showToast 没有返回值；ShowToastOptions 只有 message、duration、bottom、showMode、alignment、offset、背景色、文字色、模糊、阴影和悬停相关几项，没有动作钮、关闭钮，也不回传用户操作结果
- 〔做法第 1 步〕文档的使用建议写明 Toast 这类即时反馈控件本身不应包含按钮、链接等可交互元素
- 〔做法第 3 步〕material3 1.4.0 中 SnackbarHostState.showSnackbar 没传 duration 时：actionLabel 为 null 取 SnackbarDuration.Short，传了 actionLabel 取 SnackbarDuration.Indefinite
- 〔做法第 3 步〕material3 1.4.0 的 SnackbarHost 把 SnackbarDuration.Short 换成 4000 毫秒、Long 换成 10000 毫秒、Indefinite 换成 Long.MAX_VALUE（不自动消失）；系统提供 AccessibilityManager 时，这个时长再按无障碍推荐超时调整
- 〔做法第 5 步〕View 体系的 Snackbar.setAnchorView（material 1.1.0 起有，1.0.0 没有）把提示条放到锚点控件上方：下外边距 = 提示条原有下外边距 + （提示条父容器底边 − 锚点顶边），设了锚点时不另加导航栏一类的底部窗口内缩；父容器是向上找到的 CoordinatorLayout 或窗口内容根 FrameLayout。MaterialComponents、Material3 主题下应用没有另设 Snackbar 样式时外边距是 8dp
- 〔做法第 5 步〕Compose material3 1.4.0 的 Scaffold 里，snackbarHost 的位置不是屏幕最底：有悬浮按钮时放在悬浮按钮之上，否则放在 bottomBar 之上，两者都没有时放在底部窗口内缩之上
- 〔做法第 5 步〕ArkUI 通用属性 align 只对齐组件绘制区域内的子内容，且只在文档列出的组件上生效（Row、Column 不在其中），不决定组件自己在父容器里的位置；Stack 里子组件的摆放由父 Stack 的 alignContent 决定，没另设时为 Alignment.Center（居中）
