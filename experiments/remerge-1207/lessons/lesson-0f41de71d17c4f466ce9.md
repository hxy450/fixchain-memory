<!-- lesson-0f41de71d17c4f466ce9 · 由 lesson-8b145360b447a10d52ef 那组卡重新归并 · 新建 -->

# 源端内容插槽可省略时，ArkUI 的 @BuilderParam 字段以匹配签名的 @Builder 引用写默认值

## 何时使用

将 Android 容器中由宿主选填的内容区迁成 ArkUI 自定义组件插槽，并在 @Component 或 @ComponentV2 的 struct 内写 @BuilderParam 字段默认值时。

## 适用情境

源端允许宿主省略插槽内容，省略时可以留空或显示容器自带的内容。目标在字段声明的等号右边用普通箭头函数、普通函数引用或构建函数调用来表达默认内容。

## 例外与边界

- 父组件在 Child({ slot: ... }) 中提供自己的成员 @Builder 且需要父组件的 this 时，用 slot: () => { this.body() } 形式传参，有参槽按原形参转交。
- 源端规定内容必传且目标槽已声明 @Require 时，由父组件构造时提供内容。
- 已有且能编译的 @LocalBuilder 成员引用或 WrappedBuilder、MutableBuilder 的 .builder 引用，保持原有初始化形式。

## 原因

字段初始化受 ArkUI 构建器语法检查，普通函数表达式即使符合槽的函数类型，也会被拒绝。全局函数声明会占据其所在的声明位置，插到组件装饰器与 struct 之间会使原 struct 失去装饰。

## 做法

1. 源端内容可省略且目标 @BuilderParam 字段的等号右侧是普通箭头函数、普通函数引用或 builder 调用时，换成签名匹配的 @Builder 函数名或本组件的 this.defaultSlot 方法引用。有参槽的默认 builder 保留对应参数列表和类型。
2. 源端省略内容时没有默认 UI，就用 @Builder function emptySlot() {} 作为无参槽默认值并写 = emptySlot，有参空槽用带对应形参的空 @Builder。已有默认 UI 时把原内容放入默认 builder，需要访问组件状态的内容放进组件内的 @Builder 方法并用 = this.defaultSlot。
3. 新增全局 @Builder 函数时，把完整函数放到该 struct 的整组组件装饰器之前。核对落盘的字段等号右侧是选定的 builder 引用，并按原槽位的挂载条件调用 this.slot(...)。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔何时使用 / 适用情境〕ArkUI 的内置 declare const BuilderParam: PropertyDecorator 和 declare const Builder: MethodDecorator 均自 API 7 起可供 @Component 使用，在自 API 12 起的 @ComponentV2 中也可用来声明可由宿主提供内容的插槽。
- 〔标题 / 原因 / 做法第 1 步〕API 23 SDK 的 ets-loader 在 @Component 与 @ComponentV2 中对未标 @Require 的 @BuilderParam 字段校验显式初值，接受全局 @Builder 函数名和组件内 @Builder 方法引用，对普通函数引用、箭头函数或直接调用 @Builder 的表达式报错。
- 〔原因 / 做法第 1 步〕工程的目标与兼容 API 均为 24 时，为 @ComponentV2 的 @BuilderParam 字段赋空箭头函数作初值，探针编译报 @BuilderParam property can only initialized by @Builder function。
- 〔做法第 1、2 步〕有参和无参的 @BuilderParam 字段均可引用匹配类型的 @Builder 作为默认值，例如无参槽可取 this.customBuilder，带参槽可用 ($$: Tmp) => void 引用接收同一类型参数的全局 builder。
- 〔做法第 2、3 步〕对未标 @Require 的槽，宿主构造组件时省略槽参数便采用字段初值，调用 this.slot(...) 时由该 builder 构建默认 UI，空 @Builder 的调用体没有 UI 节点。
- 〔原因 / 做法第 3 步〕工程的目标与兼容 API 均为 24 时，把顶层 @Builder 函数声明插在 @ComponentV2 和目标 struct 之间，编译时原组件装饰器附到了插入的函数声明上。
- 〔例外与边界〕在父组件构造子组件时，插槽实参写成调用父组件成员 @Builder 的箭头闭包时，词法 this 指向父组件，直接传 this.xxx 方法引用时，执行 builder 的 this 指向接收它的子组件。
- 〔例外与边界〕与 @BuilderParam 搭配的 ArkUI 内置 declare const Require: PropertyDecorator 自 API 11 起校验构造传参，字段已有本地默认值时也要求调用方传入内容。
- 〔例外与边界〕API 23 SDK 的字段初值校验还识别同一组件的 @LocalBuilder 方法引用（declare const LocalBuilder: MethodDecorator，API 12 起）、最低 API 至少为 11 时的 WrappedBuilder.builder，以及 API 22 起的 MutableBuilder.builder。
