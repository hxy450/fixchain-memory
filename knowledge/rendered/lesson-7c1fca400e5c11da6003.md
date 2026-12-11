# stateStyles 出现键值对象、坏引用或单独 pressed 时，用合法样式并成对写回静止属性

## 何时使用

源按压、禁用或选中状态有独立样式，目标 stateStyles 状态项写成 { backgroundColor: value }，或 ArkUI 编译只在部分 this.xxx 成员引用报 10905203。 目标用 stateStyles.pressed 更改背景或其它通用样式但没有在 normal 恢复，按住再松手会滞留按下外观时也适用。

## 适用情境

用于 ArkUI API 8 起的 stateStyles 通用属性，覆盖首次实现和报错点修复。selected 限 Stage API 10 起且组件有受支持的选中属性。

## 例外与边界

- 已登记且能生效的 this.xxx 继续使用。只修复实际报错引用及确实遗漏静止样式的 pressed，已等效恢复的成对写法沿用。
- 组件私有属性或直接写在 @Builder 里无法触发更新的路径按平台限制处理。私有属性在支持时可用 API 11 起的 attributeModifier，自定义 Builder 把 stateStyles 放到 Builder 创建的自定义组件内部。

## 原因

stateStyles 的内联值由 ArkUI 当作属性调用处理。键值对象即使放行，属性名也可能未进入实际调用，打开页面会抛错或丢掉状态样式。 只有 pressed 赋值时，容器离开按压态可能保留最后一次设置的属性。

## 做法

1. 发现键值对象，或成员 @Styles 在该处报 10905203 时，把该状态的值写成点号属性块并沿用原状态键和有效实参。看到单独 pressed 时同时写 normal，例如 normal: { .backgroundColor(Color.Transparent) }、pressed: { .backgroundColor(按下色) }；有原底色或其他变化属性时逐项写回本组件静止值。
2. 用成员写法时，状态值绑定到同一组件已登记的 @Styles 方法 this.xxx。需共享且无需读取实例字段时，可定义全局 @Styles function 并传其函数名。某处成员引用无法解析时优先在该处用内联块，其余状态逐项按各自的实际引用处理。 使用 @Styles 引用的 pressed 与 normal 也各绑定到相应已声明的方法。

## 可选检查

- 只核这次改动的状态项，内联值的每个样式以点号调用，成员或全局引用确实指向登记的样式。 按下并释放本次修改的可点击控件，核每个被 pressed 改动的属性回到实际静止值。
