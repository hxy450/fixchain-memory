# 确认框或操作菜单显式构造 Button 时，为按钮文案和文字颜色提供有效值

ID：`lesson-a87c4f2e7da7bdd33bad` · 版本：1

[本主题](index.md)

## 何时使用

源 AlertDialog 或选项菜单依赖生效主题给按钮文字定色，目标迁为 UIContext.getPromptAction() 的 showDialog 或 showActionMenu，创建的 buttons 给 color 填空串、缺省或把颜色资源名当普通字符串。

## 适用情境

用于既有对话框、操作菜单的按钮参数和索引分派。来源文案、取消与确认分支以及各按钮的实际文字颜色分别进入同一配置。

## 例外与边界

- 已有按钮数组的文案、颜色、选择顺序和处理结果等效时沿用。完全由另一种弹窗 API 渲染按钮且它使用自身主题时，按该 API 的参数约定。

## 原因

Button 的字符串类型可容纳空串，实际运行还会检查参数。确认框因此可能在弹出前报错，用户无法确认或取消。

## 做法

1. 源保留取消、确认或选项按钮且 Stage API 10 起选用 UIContext.getPromptAction().showDialog 或 showActionMenu 时，为每个 Button 同时给有效 text 和 color。text 传源本地化的字符串或 Resource，color 传对应的主题颜色 Resource 或源确为固定值时传合法色值，去掉空串占位。
2. 按钮着色沿源实际按钮样式、对话框主题覆盖和代码设置逐层取值。生效项确实取 colorPrimary 时，把该角色的浅深值映射到目标同名 base/dark 资源并传 $r()。不同按钮的有效样式另有语义色时按按钮各自绑定。
3. 保留同一按钮顺序和返回索引到业务回调的映射，确认项才执行原需确认的动作，取消、弹窗调用失败各走对应分支。showActionMenu 的按钮形态只容纳前六项，源有更多选项时沿用已有可显示全部项的菜单承载。

## 可选检查

- 从消费公共封装的实际确认路径触发，核弹出、取消不提交、确认提交及按钮主题切换。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-9491de233b979721b512](../../../store/cases/case-9491de233b979721b512/3b22ee8ec2fc96be78dc732b5a6ddf360051bb7505792f2028a311013f442e14.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3b22ee8ec2fc96be78dc732b5a6ddf360051bb7505792f2028a311013f442e14`
