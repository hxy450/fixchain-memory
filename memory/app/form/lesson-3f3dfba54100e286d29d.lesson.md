# 源小部件用 ListView/GridView 列出全部数据时，卡片页用 List 全量渲染，不自设行数上限

ID：`lesson-3f3dfba54100e286d29d` · 版本：2

[本主题](index.md)

## 何时使用

规格提取、迁移计划与服务卡片实现阶段，为 RemoteViews 集合小部件确定卡片页承载方式与下发条数时

## 适用情境

源端桌面小部件用 ListView 或 GridView 加 RemoteViewsService 列出查询到的全部数据并可滚动，代码里没有条数上限；目标是 ArkTS 服务卡片。

## 例外与边界

- 源端在查询或 RemoteViewsFactory 里自己限制了条数时，按源端条数下发

## 原因

卡片高度只决定一屏看见几行，不决定应下发几条；未查证就认定卡片页承载不了长列表而设上限，超出的条目在桌面上滚动也看不到。

## 做法

1. 卡片页用 List + ForEach 按源顺序渲染提供方下发的全部行并可纵向滚动（ArkTS 卡片自 API 9 起支持 List，不支持左右滑动控件）。
2. 只有 SDK 声明或官方文档查到具体限制、迫使截断时，才把限制、保留条数和用户看不到什么写成待批决策。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-d2af95bbdf5a9de4175f](../../../store/cases/case-d2af95bbdf5a9de4175f/5dfc2f09abdf556310f62eea6dbfdcb106136c00d251ed5452da623f27393f7c.json) · 结论：diagnosis, recommendation:1
  卡片版本：`5dfc2f09abdf556310f62eea6dbfdcb106136c00d251ed5452da623f27393f7c`
- [case-e3b46429c412648bcb61](../../../store/cases/case-e3b46429c412648bcb61/07589820cfb607e704fe6bd4fd80fc59b05729575c38e1aecae968224162470a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`07589820cfb607e704fe6bd4fd80fc59b05729575c38e1aecae968224162470a`
