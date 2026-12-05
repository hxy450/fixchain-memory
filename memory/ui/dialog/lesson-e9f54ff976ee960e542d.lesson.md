# openCustomDialog 的 builder 把正在编辑的对象作为参数或非响应式快照传入，关闭路径不同步清空它读取的 @Local 状态

ID：`lesson-e9f54ff976ee960e542d` · 版本：2

[本主题](index.md)

## 何时使用

界面实现阶段，用 openCustomDialog 的 builder 实现带输入框或选项列表的设置/编辑弹窗，并编写保存、取消后的关闭与状态清理时

## 适用情境

源端 PreferenceDialogFragmentCompat、DialogPreference 等含 EditText 或单选/多选列表的偏好弹窗迁到 ArkUI，用 promptAction.openCustomDialog 的 builder 渲染当前编辑项；保存或取消时调 closeCustomDialog，并把组件里记录当前项的状态重置为 undefined。

## 原因

弹窗关闭过程中，内容节点仍可能在同一轮状态更新里按它读取的状态刷新；builder 直读可空的 @Local 当前项、只靠外层 if 收窄类型时，关闭路径同步置空后的刷新会解引用 undefined，JS 崩溃使应用退出（键盘打开时点确认即可触发）。

## 做法

1. 把当前编辑对象（key、kind、标题等）作为 @Builder 参数或打开时的非响应式快照传给 builder，构建器只读这份稳定值（打开时把当前项取到普通局部变量再按值传入；当前项是 @ObservedV2 类的实例时，按值传入后它的 @Trace 属性被改仍会刷新 builder，要一份不随状态刷新的快照就拷成普通对象再传；不要把读取 @Local 状态的对象字面量作为唯一参数传入——单个对象字面量参数按引用传递，字面量里读的状态变量变化时 builder 会跟着刷新）；草稿文本、勾选项、测试结果等需要刷新的值才放 @Local/@Trace。
2. 关闭路径（closeCustomDialog、onWillDismiss、保存成功后关闭）不同步把 builder 读取的响应式状态置为 undefined；确需清理时改为普通字段，或放到 onDidDisappear 之后（弹窗退场动画没走完时——例如同时触发弹窗关闭和页面切换——onDidDisappear 不触发，这类关闭路径只用普通字段）。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-5a449be99c37f8b4167b](../../../store/cases/case-5a449be99c37f8b4167b/c8a6f6ad37cc44ff15816a1086f2820e1f793426906af28f37b7ef91711363c2.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c8a6f6ad37cc44ff15816a1086f2820e1f793426906af28f37b7ef91711363c2`
