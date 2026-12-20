# 源端在入口 onCreate 首帧前按偏好设主题时，目标在 EntryAbility.onCreate 同步读取偏好并在 loadContent 前 setColorMode；恢复函数返回 Promise 而调用方不等待，就是首帧后才生效

ID：`lesson-dcb3c5e66dec2d126234` · 版本：4

[本主题](index.md)

## 何时使用

入口与应用级配置阶段，规格提取或实现冷启动时应用持久化外观设置（深浅色等）的时机，并为启动恢复写移交或接线时

## 适用情境

源入口 Activity 在 onCreate 首行（super.onCreate 之前）按 SharedPreferences 同步设置 DayNight 主题；目标 ApplicationContext.setColorMode 是进程态，偏好仓库只提供异步 init；功能规格只写“保存后即时生效”，没有冷启动恢复要求；恢复函数由一个任务写成 async，并以 HANDOFF 交给入口接线者调用。 也包括源端单 Activity 的启动门先 initialize 设置存储、再以已保存的 nightMode 调 applyNightMode 并持续观察变更；目标的偏好存储、主题服务与 EntryAbility 启动门分属不同单元，移交只写“追加初始化”，启动门只等存储初始化而不回放已保存值，或只把内存里的默认值写回 setColorMode。 也包括源列表 Activity 在 onCreate 先按已保存主题与系统深浅判定是否用暗色，暗色分支再读纯黑偏好选色板，之后才 setContentView；目标页面从共享的可观察主题状态取色，主题状态只在偏好异步读取完成后才应用，入口没有在列表 loadContent 之前可同步调用的应用入口。

## 例外与边界

- 源端存的是 AppCompatDelegate 的夜间模式整数时按含义对应、不照搬数值：MODE_NIGHT_YES（2）→ COLOR_MODE_DARK（0），MODE_NIGHT_NO（1）→ COLOR_MODE_LIGHT（1），MODE_NIGHT_FOLLOW_SYSTEM（-1）→ COLOR_MODE_NOT_SET（-1，跟随系统）；「跟随系统」不写成浅色
- setColorMode 只承接深浅色；源端按偏好切换的是主题色、字号等其他 style 时，首帧前生效的要求照样成立，但目标的承接方式另定，不套用 setColorMode：应用自有的色板（如纯黑深色）由页面从共享可观察主题状态读取时，在 EntryAbility 的同一同步路径上从同一偏好文件读出主题与色板相关的全部键，写进页面实际读取的那份主题状态，再 loadContent

## 原因

不等待的异步恢复在 loadContent 之后才完成，首帧先按系统深浅色绘制再切换；接线者只看到“请在 onCreate 调用”，按原样补调用点不会发现时序问题。源端把主题放在 super.onCreate 之前正是为了首帧生效，这一时机若只留在设计参考里、没写进功能契约，下游就收不到。来源中偏好 worker 自己注意到 setColorMode 是进程态、需跨启动恢复，仍写成 async 恢复并交接，收口者不等待地调用。

## 做法

1. 在 EntryAbility.onCreate 的同步路径用 preferences.getPreferencesSync 读取主题键，并在 onWindowStageCreate 的 loadContent 之前完成 setColorMode。
2. 规格提取读入口 Activity.onCreate 时，把 super.onCreate/setContentView 之前的调用（如 setTheme）连同“首帧前生效”的时机写进功能契约，并指定目标承接位置。
3. 为启动恢复写移交时写明时序约束（如“首帧前同步生效”）；接线者看到 onCreate 调用的是 async 函数时，先确认它是否须在首帧前完成，不只机械补调用点。
4. 接线启动门时逐项对照源端启动函数在初始化之后紧跟的调用：存储加载完成后、loadContent 之前用已保存值调一次主题应用函数，再订阅变更；grep 该应用函数的调用方，只剩用户点选路径就是冷启动回放缺失。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-626f513f0b530d04e7e1](../../../store/cases/case-626f513f0b530d04e7e1/1b3032f7a77f1f1fd2182d636f9157835e73939cab02d66ceb9e50c18bdea727.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`1b3032f7a77f1f1fd2182d636f9157835e73939cab02d66ceb9e50c18bdea727`
- [case-bb7b2ceb1fb4ef4d6229](../../../store/cases/case-bb7b2ceb1fb4ef4d6229/3b1d2fd90e01ed1c1d40fdf39fca486459a7e4266a2d924711005619aafbbb93.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3b1d2fd90e01ed1c1d40fdf39fca486459a7e4266a2d924711005619aafbbb93`
- [case-cc22f6cc1041c8cc1129](../../../store/cases/case-cc22f6cc1041c8cc1129/7662f9b6761016f3c0d312ec488625ee49a1fd9c7beca8ebd5d0d3d76261bf45.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`7662f9b6761016f3c0d312ec488625ee49a1fd9c7beca8ebd5d0d3d76261bf45`
