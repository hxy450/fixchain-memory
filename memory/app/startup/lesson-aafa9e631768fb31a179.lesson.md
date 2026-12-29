# 源主页 onCreate 申请授权后紧接 finish() 跳首启引导：目标引导完成后再申请

ID：`lesson-aafa9e631768fb31a179` · 版本：1

[本主题](index.md)

## 何时使用

规格提取与启动链路设计阶段，把源主 Activity onCreate 里的权限申请与首启引导跳转落成目标启动顺序时

## 适用情境

源主 Activity 在 onCreate 里先发起运行时权限或通知授权申请，随后首启分支 startActivity(引导页) 并 finish()，引导完成后再新建主 Activity；目标只有一个 UIAbility，引导页与主页在同一窗口内切换。

## 原因

按代码行序是先申请、后跳引导，但首启引导期间用户看不到授权框，要到引导完成、新建的主 Activity 重跑 onCreate 时才看到；目标照行序写，授权框会在引导之前弹出，且页面切回主页不会重跑入口初始化。

## 做法

1. 启动契约分两条写：首启不申请、直接进引导页，引导完成进入主页时再申请（对应源端新建主 Activity 的 onCreate 重新执行）；非首启按源端顺序在主页内容加载后申请。不按代码行序写成“先申请、再压引导页”。
2. 页面 replace 回主页不会重跑 onCreate 和 onWindowStageCreate：源端随新建主 Activity 执行的初始化（权限申请等）做成可调用方法，由引导完成分支显式调用；引导可被返回键退出时记下待办，下次回前台补做。

## 可选检查

- 清数据首启：引导各页期间不出现授权框，点完成后按源端顺序出现；再次启动在主页直接申请。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-b61628487201c75ab05a](../../../store/cases/case-b61628487201c75ab05a/d93fd686f2d46ffaf81599a4ec2f35f8be25d06dbc44e0047f05e6cf910913f6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d93fd686f2d46ffaf81599a4ec2f35f8be25d06dbc44e0047f05e6cf910913f6`
