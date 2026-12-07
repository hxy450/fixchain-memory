# 源端 Fragment 在 onAttach 把宿主强转为 Listener 时，目标页的导航回调不写成默认空实现的可选 @Event

## 何时使用

页面转换与功能切片实现阶段，把源端由宿主统一接收的导航回调（Listener 接口）落到目标页面组件、而宿主接线可能交给其他任务时

## 适用情境

源 Fragment 在 onAttach 中把宿主 Activity 强转为自定义 Listener，结果、建议、历史等点击都经 listener 打开详情；目标页面被多个宿主挂载（主框架浮层、其他页的浮层、Navigation 路由），写页面的任务只有页面文件写权，宿主接线按流程交给后续任务。

## 例外与边界

- 源端用安全转换（as? Listener）或空检查调用、宿主可以不实现且未实现时点击本就无响应的，照源端保留可选回调。

## 原因

onAttach 强转意味着每个宿主都必须实现回调；译成带空默认值的 @Event 后，漏接的挂载点照常编译、点击静默无效，跨文件接线只在回执散文里移交时，没有后续任务会补上。

## 做法

1. 源端导航由宿主在 onAttach 统一接收时，优先让页面经工程已有的共享导航栈自行打开目标（如宿主已持有的 NavPathStack，用 pushPathByName(目标名, 实体键)）；保留回调时用 @Require 让挂载点必须传入，漏接的挂载点在编译期报错；只去掉默认值不够，@Event 没有初始化时会自动生成空回调，漏传照常编译。@ComponentV2 页面里 @Require 只能和 @Param、@BuilderParam 一起用，写 @Require @Event 编译报错，必须传入的导航入口写成 @Require @Param（如 NavPathStack，或带打开方法的 class 对象）；@Component 页面可把回调写成 @Require 普通成员变量（API 12 起校验）。
2. 宿主绑定要交给其他任务时，按工程移交约定在页面里登记带负责方、绑定内容和 grep 验证式的移交项；返回前用一条命令列出组件的全部挂载点连同其后几行参数（例如 grep -rn -A8 '组件名(' 页面目录），只看没出现回调名或导航栈参数的挂载点，有未接的就把对应验收记为未完成；回调或导航栈已用 @Require 声明的，漏接由编译报错暴露。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1；androidx.fragment:fragment 1.0.0、1.9.1，org.jetbrains.kotlin:kotlin-stdlib 2.4.21（源码包）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕安卓 android.app.Fragment（框架里的这一版已弃用，注释推荐 androidx Fragment）的 onAttach(Context) 在 fragment 首次附着到它的 context 时调用，之后才调 onCreate；FragmentManager 传入的是宿主 FragmentHostCallback 的 context，由 Activity 承载时就是这个 Activity；子 fragment 的 FragmentManager 挂在同一个宿主上，子 fragment 的 onAttach 拿到的也是宿主 Activity，不是父 fragment
- 〔适用情境 / 原因〕androidx.fragment.app.Fragment 的 onAttach(Context) 同样在首次附着时调用，传入的是宿主 FragmentHostCallback 的 context；FragmentActivity 承载时这个 context 就是该 FragmentActivity；子 fragment 共用同一宿主，onAttach 拿到的也是宿主 Activity（fragment 1.0.0 与 1.9.1 相同）
- 〔原因〕Kotlin 的 as 是强制转换：在 onAttach(context) 里写 context as Listener、而宿主 Activity 没有实现 Listener 时，这一句在 fragment 附着时抛 java.lang.ClassCastException（Kotlin/JVM 上 kotlin.ClassCastException 是它的类型别名）
- 〔原因〕子组件把 @Event 导航回调写成空函数默认值、各挂载点构造时都没传时，工程照常编译、安装运行；真机上点结果、建议、历史项调用的是空函数，页面停留原处，不打开任何详情
- 〔原因 / 做法第 1 步〕@Event（@ComponentV2 中使用，API 12 起）装饰组件对外输出的回调方法：没有初始化时自动生成一个空函数作为默认回调；未被父组件传入、本地写了默认函数时用本地默认函数。@ComponentV2 子组件上，编译器只对带 @Require 的成员查父组件有没有传，父组件不传 @Event 照常编译。在 @Component 中写 @Event 编译报错
- 〔做法第 1 步〕@Require（声明首段 @since 11，const Require: PropertyDecorator）：被它装饰的成员要求父组件构造子组件时必须传参，否则编译报错，本地写了初始值也一样要传；API 11 起校验 @Prop、@BuilderParam，API 12 起校验 @State、@Provide、@Param 和普通变量（无状态装饰器的成员）
- 〔做法第 1 步〕编译器（鸿蒙 SDK 6.1.0.105 的 ets-loader）对 @Require 的报错：@ComponentV2 里 @Require 只能和 @Param、@BuilderParam 一起用，和其他装饰器组合（如 @Require @Event）报「In a struct decorated with '@ComponentV2', '@Require' can only be used with '@Param' and '@BuilderParam'.」（10905325）；父组件构造子组件时漏传 @Require 成员，在构造处报「'@Require' decorated 'xxx' must be initialized through the component constructor.」（子组件是 @ComponentV2 时 10905321，是 @Component 时 10905359）；@Param 既没有本地初始值又没加 @Require 时，在子组件这个成员上报「When a variable decorated with '@Param' is not assigned a default value, it must also be decorated with '@Require'.」（10905327）
- 〔做法第 1 步〕@Param（@ComponentV2 中使用，API 12 起）允许本地初始化，不在本地初始化时要和 @Require 一起用、必须从外部传入；文档列出的可装饰类型是 Object、class、string、number、boolean、enum 等基本类型和 Array、Date、Map、Set 等内置类型，支持 null、undefined 和联合类型，没有列函数类型
- 〔做法第 1 步〕NavPathStack.pushPathByName(name: string, param: unknown, animated?: boolean): void（首段 @since 10，animated 自 API 11）把 name 指定的 NavDestination 入栈，param 作页面参数，animated 默认 true；重载 pushPathByName(name: string, param: Object, onPop: Callback<PopInfo>, animated?: boolean): void（API 11 起）另在入栈页出栈时回调 onPop，只有 pop、popToName、popToIndex 设了 result 参数时才触发。NavPathStack 是 ets/component/navigation.d.ts 里的全局声明（declare class），不用 import
- 〔做法第 1 步〕自定义组件（@Component 与 @ComponentV2 都继承 BaseCustomComponent）可调 this.queryNavigationInfo(): NavigationInfo | undefined（首段 @since 12），从自身向上找最近的 Navigation 父节点；返回的 uiObserver.NavigationInfo 带 navigationId 和 pathStack（NavPathStack），取不到时返回 undefined
