# 源入口首启打开全屏引导页并 finish 自己时，目标按首启标记选根页，权限推迟到引导后，不在首页上 pushUrl 叠引导

ID：`lesson-a40dd398579ad70d66cd` · 版本：1

[本主题](index.md)

## 何时使用

规格提取与实现阶段，决定首启引导页怎样呈现、首启时系统权限何时申请时

## 适用情境

源入口 Activity 在 onCreate 里按首启标记 startActivity 打开全屏引导页并 finish 自己，同一 onCreate 还申请通知、联系人等运行时权限；目标是单 UIAbility，用 loadContent 装根页、router 切页。

## 例外与边界

- 源端引导页压在仍存活的主界面之上（没有 finish）时，按源端的栈关系叠放

## 原因

源端主界面已 finish，首启用户看到的是引导页。目标先装首页、在装载回调里 pushUrl，不能认定引导页会在上层（模拟器实测：引导页已创建，首启看到的仍是首页）；权限请求留在启动链上又在首屏直接弹框。

## 做法

1. 装载前读首启标记选根页：首启 loadContent 引导页，引导完成后换成首页；不写成先 loadContent 首页、再在回调里 pushUrl 引导页。
2. 首启路径不在根页装载回调里申请会弹系统框的权限：挂到引导完成处；中途按返回离开引导的路径另接申请点（如下次回到前台）。
3. 源端把权限请求写在打开引导页之前时，不按语句顺序定目标时点：规格写清首启先看到哪一屏、授权框何时出现。

## 可选检查

- 清数据冷启动：第一屏是引导首页且没有授权框

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-caf6dd2cdc8e1054689e](../../../store/cases/case-caf6dd2cdc8e1054689e/53a4524eca5d0b1fa6630a6f67f67a8d0578bd91478df747b3f3ea7e546d5cc7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`53a4524eca5d0b1fa6630a6f67f67a8d0578bd91478df747b3f3ea7e546d5cc7`
