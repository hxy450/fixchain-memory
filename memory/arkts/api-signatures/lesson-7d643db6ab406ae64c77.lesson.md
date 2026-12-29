# 向 @BuilderParam 槽传内容时用箭头闭包只调用 @Builder：不传 this.xxx 方法引用，也不在闭包里直接实例化自定义组件

ID：`lesson-7d643db6ab406ae64c77` · 版本：8

[本主题](index.md)

## 何时使用

界面实现、收敛改写或编译修复阶段，把页面 @Builder 内容或自定义组件交给自定义容器组件（Scaffold、Card、Surface、下拉刷新一类）的 @BuilderParam，或把原本内联在系统容器尾随闭包里的内容改交给新封装的公共组件，或为消除尾随闭包编译错误改写传参方式时

## 适用情境

目标自定义组件声明了一个或多个 @BuilderParam（如 content、topBar），页面要把自己的 @Builder 方法作为内容传入；该 builder 内部用 this 读取页面状态（如列表数据、弹窗变体）或调用其他 builder（如通用弹窗容器 contentBuilder 接收的、按变体分派内容的 builder），名字可能与子组件的 @BuilderParam 相同（如 content）。组件有多个 @BuilderParam 时尾随闭包会报 10905102，需要改成命名参数。仓内可能已有 content: this.XxxBuilder 直传的先例。也包括槽内容本身含自定义组件，如共享容器层层嵌套时把中间层组件直接写在 content: () => { Inner({...}) } 里，而工程已有 content: () => { this.xxx() } 的范例。

## 例外与边界

- @BuilderParam 带参数时（如 row: (item: T) => void），箭头闭包要保留同样的参数列表并原样转交：row: (item: T) => { this.rowBuilder(item) }；不要写成无参的 () => { this.rowBuilder() }——无参函数能赋给带参类型，编译照常通过，参数却被丢掉。
- 只管以 this.xxx 传入的成员 @Builder；直接传全局 @Builder 函数（不经 this）不涉及 this 改绑，不必为此改成闭包。
- 向 bindMenu、bindContextMenu、bindSheet 等组件属性方法的 CustomBuilder 参数传 @Builder 时不按本条包箭头闭包：直接写 this.xxx() 或 this.xxx（见本主题 bindMenu 一条）；在已观察的工具链中箭头闭包会被原样传入，菜单不弹出。

## 原因

以 content: this.xxx 传入的方法引用在子组件内执行时，this 指向子组件（编译产物为 this.content.bind(this)()）：builder 里的 this.content() 解析成子组件自己的 @BuilderParam，形成无限递归，运行时 RangeError: Stack overflow；builder 读取的 this.items 等页面状态则变成子组件上不存在的成员，抛 TypeError；按状态分派的 builder 读不到变体后落入调用其他成员 builder 的分支，报 Cannot read property bind of undefined。编译照常通过，只在进入该页时崩溃。来源中构建修复者以 Scaffold({ content: this.scaffoldContent }) 传入后进入个人页即栈溢出；另一应用把 Refresh 尾随闭包里读 this.items 的内容抽成成员 @Builder，以 content: this.RefreshContent 交给新的下拉刷新组件，写前读到了“方法当值传递会丢失 this”的通用规则与仓内同形先例，自写的 grep 测试还把这种写法定为契约，编译和边界测试都通过，真机进入页面即崩溃。在来源工具链中，普通箭头闭包体内直接实例化自定义组件同样得不到所需的构建转换，运行期报 class constructor cannot called without 'new'，编译照常通过；多层嵌套时只给最内层抽出 @Builder、漏掉中间层最常见。

## 做法

1. 向 @BuilderParam 传页面 builder 时写箭头闭包：Comp({ content: () => { this.pageBody() } })，由闭包保留页面的词法 this；不写 content: this.pageBody。只声明了一个 @BuilderParam、且该 @BuilderParam 不带参数的组件优先用尾随闭包 Comp({...}) { 原内容 }（尾随闭包写法下该组件不支持通用属性，调用处要给它写通用属性时改用命名参数加箭头闭包），内联内容迁过来时保持原样放进尾随闭包。
2. 多 @BuilderParam 组件报 10905102（尾随闭包要求组件只有一个 @BuilderParam）时，改为命名参数加箭头闭包，不改回尾随闭包，也不换成方法引用。
3. 仓内已有 content: this.Xxx 写法只说明能编译，不作为运行时正确的依据；边界测试不要把直传方法引用固化为契约，应断言尾随闭包或箭头包装。
4. 改动了 builder 或 @BuilderParam 接线的页面，编译通过后至少启动并进入一次该页再收口；编译 PASS 排除不了这类 this 错绑。
5. 槽内容含自定义组件时，把组件树放进本组件的 @Builder 方法，闭包体只写 this.<builder>()；多层共享组件嵌套时逐层各有一个 @Builder 承载，不只给最内层抽取。示意：content: () => { Inner({...}) } 改为 @Builder innerBody() { Inner({...}) } 加 content: () => { this.innerBody() }，方法名仅为示意。

## 可选检查

- 不确定时查编译中间产物：出现 this.xxx.bind(this)()，且该 builder 内部调用了与子组件成员同名的 this.yyy() 或读取页面独有的状态，即有错绑风险。

来源支持：7 张卡 · 7 次迁移 · 6 个应用

## 来源（按需复核）

- [case-09b88fde1629ba4bf4b7](../../../store/cases/case-09b88fde1629ba4bf4b7/cd9b3c927eb31d065a5a635f0f38e090b2c0d890617e47d8c755d4d922747960.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cd9b3c927eb31d065a5a635f0f38e090b2c0d890617e47d8c755d4d922747960`
- [case-24118d7af444a7062829](../../../store/cases/case-24118d7af444a7062829/b5ef64f13a8051e3735ff5bdbe7896f35b08587806895fa01d6d04a15cc104d4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`b5ef64f13a8051e3735ff5bdbe7896f35b08587806895fa01d6d04a15cc104d4`
- [case-6781d80f0d751dabef2e](../../../store/cases/case-6781d80f0d751dabef2e/56942ef5b6775147d71d53404609e75913fa5aee00a4e675d890d187d7aea2bd.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`56942ef5b6775147d71d53404609e75913fa5aee00a4e675d890d187d7aea2bd`
- [case-8081ee8b9265d77fd5a8](../../../store/cases/case-8081ee8b9265d77fd5a8/866c31dc60ec91d05c427268c44d100d24dcf85f8a548ee5e1dfb24320fe252d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`866c31dc60ec91d05c427268c44d100d24dcf85f8a548ee5e1dfb24320fe252d`
- [case-b8d8ad7f9c0873897c26](../../../store/cases/case-b8d8ad7f9c0873897c26/aa84fe570a3f135b31b60ac15368c50e5ba47c5acda008d9809b824d33559b11.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`aa84fe570a3f135b31b60ac15368c50e5ba47c5acda008d9809b824d33559b11`
- [case-cab75c5ad6ac4efaafe9](../../../store/cases/case-cab75c5ad6ac4efaafe9/fa886b5045fb9b7ca61461991b6f6b16796a346cb90f45a3874ed76903a9a1d9.json) · 结论：diagnosis, recommendation:1
  卡片版本：`fa886b5045fb9b7ca61461991b6f6b16796a346cb90f45a3874ed76903a9a1d9`
- [case-d6536d7aa52e9dabad0e](../../../store/cases/case-d6536d7aa52e9dabad0e/0cab3c8cd3481fccc37962b4b4549e46f4c59d777ff7b8758591523180fbef4c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0cab3c8cd3481fccc37962b4b4549e46f4c59d777ff7b8758591523180fbef4c`
