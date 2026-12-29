# 自定义组件的成员不与组件通用属性方法同名（position、width、height、animation、id、visibility、enabled、zIndex、opacity 等）

ID：`lesson-c1968bdf112ed3e6b259` · 版本：5

[本主题](index.md)

## 何时使用

规格提取阶段为组件状态接口表命名 @Local/@Param 变量，或界面实现阶段在自定义组件 struct 中声明成员时

## 适用情境

把源端事件或模型的字段名（如播放进度事件的 position）直接转写成组件成员；规格的状态接口表就是实现的成员表，实现者按表照写。 也包括为新建组件声明尺寸参数或动画实例字段（width/height、animation），或按另一处先写好的调用点参数名声明 @Param。只约束自定义组件 struct（@Component、@ComponentV2）自己的成员——它们的基类带着这些通用属性方法；普通类、接口、事件和数据模型的字段不继承这些方法，照源端命名，不跟着改名。

## 原因

自定义组件继承的 CustomComponent 上已有同名的通用属性方法，成员与之同名时赋初值会被当成给该方法赋值，编译报 Type 'number' is not assignable to type '(value: Position | Edges | LocalizedEdges) => CommonAttribute' 一类错误。来源中规格作者与实现者都预载了列出这些保留名的规则，仍沿用源字段名 position；偏差先在规格表形成，实现者照写时又没有对照。

## 做法

1. 把源字段名转成成员名前对照组件通用属性清单（position、width、height、id、visibility、enabled、zIndex、opacity 等），同名就改为带语义前缀的名字（如 playbackPosition），并在规格表里写出成员名与源字段的对应。
2. 实现时即使规格已给出成员名也再对照一次；该限制适用于所有自定义组件 struct，不只页面。发现规格名冲突时改名并回写规格。
3. 尺寸参数用 contentWidth/contentHeight 一类名字，动画实例沿用工程已有组件的命名（如 animationItem）；先写调用点、替其他组件约定参数名时同样对照这份清单。

来源支持：4 张卡 · 4 次迁移 · 4 个应用

## 来源（按需复核）

- [case-536607b4395faf0224d6](../../../store/cases/case-536607b4395faf0224d6/7690067f2b06e77302c2b1b4bc4561c0b1dcc75dd8bb2a8c1803c7f8eab5247e.json) · 结论：diagnosis, recommendation:4
  卡片版本：`7690067f2b06e77302c2b1b4bc4561c0b1dcc75dd8bb2a8c1803c7f8eab5247e`
- [case-5f5a856b7e04d91c8df6](../../../store/cases/case-5f5a856b7e04d91c8df6/4fb2d6b0eab8c9195e718b8fbec6788c8492b1288f758182f20e16e5272bb554.json) · 结论：diagnosis, recommendation:2
  卡片版本：`4fb2d6b0eab8c9195e718b8fbec6788c8492b1288f758182f20e16e5272bb554`
- [case-d33b282e5bf383e03328](../../../store/cases/case-d33b282e5bf383e03328/98e99b53586b626706a311f6de18bbd25e67ca60f9fb9103e490981a495c2faa.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`98e99b53586b626706a311f6de18bbd25e67ca60f9fb9103e490981a495c2faa`
- [case-dd5f0f4e5ff1b76253a8](../../../store/cases/case-dd5f0f4e5ff1b76253a8/fe26d1f9f6eba2840b2c44463e3989e569c03f2aa799cab68b7911779265c205.json) · 结论：recommendation:3
  卡片版本：`fe26d1f9f6eba2840b2c44463e3989e569c03f2aa799cab68b7911779265c205`
