# 源卡片按实际宽高选版式时，由 FormExtensionAbility 提供测量值并响应拖拽

ID：`lesson-1cbafcadf9ea476016ce` · 版本：1

[本主题](index.md)

## 何时使用

源 Glance 用 SizeMode.Exact 与 LocalSize 按宽高断点选单一版式，目标 ArkTS 卡片把 FormDimension 当宽高，或在卡片根使用通用 onAreaChange 并因卡片编译限制删掉。

## 适用情境

API 20 起且设备支持尺寸回调的 ArkTS 卡片，卡片提供方取得实际 vp 尺寸，V1 页从绑定数据派生版式。

## 例外与边界

- 源是 SizeMode.Single 或按预定义集合挑选的 Responsive 时，保留各自单尺寸或预设划分语义。
- 低于 API 20、设备不支持或初始尚无有效矩形时，用经目标实测的档位暂选可用版式，明确实际宽高选择只在有效尺寸可得时生效。

## 原因

FormDimension 表示宫格档位，选择版式需要的却是当前宽高。删掉不受支持的根组件事件后只剩档位，跨阈值拖拽时卡面可能一直选错分支。

## 做法

1. 看到 Exact 与真实宽高断点时，保留源边界和比较符号。先依据档位在缺尺寸时暂选，得到有效矩形后按实际宽高计算；对齐源分别对宽度和高度的条件。
2. API 20 起从 @kit.FormKit 使用 formProvider 和 formInfo。添加后异步 getFormRect(formId)，在 onSizeChanged(formId, newDimension, newRect) 接收变化，将 rect.width 和 rect.height 的 vp 值随 formBindingData.createFormBindingData(...) 用 formProvider.updateForm(formId, data) 下发。
3. 按 formId 管理更新，尺寸回调已给出更新结果时以新矩形为准，移除后跳过过时的异步查询回包。
4. V1 卡片用 @LocalStorageProp 绑定同名宽高，按绑定数据实际类型归一化成有效数值。由 build() 调用普通方法选择版式。根组件通用 onAreaChange 无卡片支持时，使用上述提供方尺寸链路。

## 可选检查

- 分别查添加后与拖拽跨断点时卡片收到的宽高和值选出的版式；V1 派生值异常时核对编译产物仍保留被 build 调用的方法。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-77c6596fcdf362f9e832](../../../store/cases/case-77c6596fcdf362f9e832/c81c56fb66d294cfd767c2c43e5bcfb480ef9cccbdcfc212d5d607410c13675a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:6
  卡片版本：`c81c56fb66d294cfd767c2c43e5bcfb480ef9cccbdcfc212d5d607410c13675a`
