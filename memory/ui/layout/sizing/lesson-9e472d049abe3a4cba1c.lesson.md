# 源 wrap_content 容器带 padding 而目标写固定宽高时，尺寸取内容加两侧内距

ID：`lesson-9e472d049abe3a4cba1c` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，把带内距的 wrap_content 容器写成定宽或定高的 ArkUI 节点时

## 适用情境

源端容器 wrap_content 加 paddingHorizontal/Vertical，内含定尺寸子项；目标准备给容器写数值 width/height 并保留 padding。

## 例外与边界

- 目标不写该轴尺寸、只写 padding 让内容撑开时不用换算（Column、Row 不写尺寸时随子节点；Flex 主轴不写长度时默认撑满父容器，不属于这一支）

## 原因

ArkUI 的 width/height 包含 padding；把内容尺寸直接当容器尺寸会让内距从内容区里扣掉，整组比源端窄或矮。

## 做法

1. 固定尺寸写「内容尺寸 + 两侧内距」，或不写该轴尺寸只写 padding。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-8cfd3db19aeb2357ce1d](../../../../store/cases/case-8cfd3db19aeb2357ce1d/2120614badc667c0bd79f6bc2b7374623f315f01e4a3aa60d826391810a2e5b7.json) · 结论：diagnosis, recommendation:4
  卡片版本：`2120614badc667c0bd79f6bc2b7374623f315f01e4a3aa60d826391810a2e5b7`
