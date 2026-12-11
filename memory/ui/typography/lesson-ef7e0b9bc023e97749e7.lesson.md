# 应用语言可切换且命令式取资源时，用资源所属上下文的数字 ID

ID：`lesson-ef7e0b9bc023e97749e7` · 版本：3

[本主题](index.md)

## 何时使用

源自绘、测量或其他命令式 UI 调用 Resources.getString(R.string.*)，目标同屏组件用 $r 已切换语言，但 getStringSync($r(...)) 返回基础文案，或缓存的画布文案在语言切换后不重读。 源 stringResource(nameResId) 被迁入只收 string 的 PopupOptions.message，编译整改替换成英文枚举名，或移植 getString(id, arg) 的助手用 replace(pattern, arg) 误解释用户名称中的 $ 时也适用。 同一界面数组菜单仍混入基础语言，或同一管理器里 getStringArrayValue、复数、颜色用 Resource 对象而文本 helper 已用数字 ID 时也适用。

## 适用情境

用于 Stage 内当前模块 app.string 文案需以 string 传给画布、文本宽度计算等接口时。系统语言跟随和应用偏好语言都以实际应用资源配置为准。 覆盖命令式提示、带占位的本地化标题，以及需用同一次解析给测量或绘制的消息。 也用于同一模块中命令式取字符串数组、复数和资源配色，保持资源所属上下文与界面一致。

## 例外与边界

- 能直接接收 Resource 且语言更新已经等效的声明式属性继续用现有绑定。跨模块或跨包时先取得实际拥有资源的上下文，数字 ID 只在正确 ResourceManager 下解析。

## 原因

把资源引用立即解析为字符串后，画布不会跟随组件资源重解析。API 23 观察到的应用偏好语言下，同一管理器传 Resource 与传数字 ID 还可能分到不同语言。 运行时枚举名字绕开了当前语言；把用户实参放进替换串会把 $$、$& 等读作替换指令。 单个字符串和菜单数组都在读取时确定结果，语言切换时部分读取路径用错重载会让同屏出现混合语言。

## 做法

1. 源按应用资源配置取值或目标有应用内语言选择时，定位命令式调用以及已缓存的值。用资源所属 UIAbility／模块的 context.resourceManager 按数字 ID 读取，例如 getStringSync($r('app.string.x').id)。只收 string 的 PopupOptions.message 用该方式解析原字符串；接受 Resource 且可等效刷新的自定义槽和声明式属性继续直接绑定。
2. 普通数字 ID 同步取值自 API 9 支持，API 10 起有数字 ID 加格式实参的重载，源 getString(id, args) 有占位参数时沿用匹配的本地化模板与参数。测量和绘制共用本次解析的字符串。 单一的普通 %1$s 位置插入可在已解析模板上用 replace(/%1\$s/g, () => arg) 或 split('%1$s').join(arg)；模板还含 %%、宽度、精度或其它占位分支时用匹配契约的格式化重载，按源索引和格式求值。
3. API 9 起异步数组用 getStringArrayValue(resource.id)，API 10 起同步数组用 getStringArrayValueSync(resource.id)。API 18 起整数复数同步取值用 getIntPluralStringValueSync(resource.id, count, ...args)。同模块的主题色走相同管理器的 getColorSync(resource.id)（API 10 起），以当前配置解析。跨模块或跨包先取得真正拥有该资源的上下文。
4. 有配置变化或应用语言选择入口时，在有效资源配置更新后重读缓存字符串，重做依赖文字的尺寸再重绘。能在渲染时读取当前值的路径直接用当前资源管理器。

## 可选检查

- 用同一具有译文的 locale 分别走系统语言与应用偏好语言，比较组件、画布文字和该串的测量结果。目标配置仍留基础字符串时，比较当前 ResourceManager 下两个重载的返回值。
- 自写脚本列出应用资源管理器命令式取值中传整个 Resource 的调用，只核受实际语言、文字或主题配置影响的命中。切到不同于系统语言的译文，检查抽屉、选择器、复数和已缓存的标题。

来源支持：3 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

## 来源（按需复核）

- [case-3b8b620c1c7fa2848a34](../../../store/cases/case-3b8b620c1c7fa2848a34/2c8f9548575702e3dd4840957d2d99053daa0e3fe45f93f40765b5cabcb618bd.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`2c8f9548575702e3dd4840957d2d99053daa0e3fe45f93f40765b5cabcb618bd`
- [case-605ca2c835a2d8b2950f](../../../store/cases/case-605ca2c835a2d8b2950f/5885d2629daf3e1bd7b6e0ace40ac6b4389e87598667a069721cffe49353fd43.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5885d2629daf3e1bd7b6e0ace40ac6b4389e87598667a069721cffe49353fd43`
- [case-e5f37ee4dce62e2a89c2](../../../store/cases/case-e5f37ee4dce62e2a89c2/cfc2f9d4e53b46cfdb5e86019de86a07b3b017943071b313dfef677b91efd9a6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cfc2f9d4e53b46cfdb5e86019de86a07b3b017943071b313dfef677b91efd9a6`
