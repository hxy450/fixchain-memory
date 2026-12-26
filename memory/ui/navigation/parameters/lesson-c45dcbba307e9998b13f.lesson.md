# 源端由宿主 Activity 承接子页或弹层的动作（onAttach 强转 Listener 的导航、结果提示）时，目标注入的回调不给空实现缺省

ID：`lesson-c45dcbba307e9998b13f` · 版本：3

[本主题](index.md)

## 何时使用

页面转换与功能切片实现阶段，把源端由宿主统一接收的导航回调（Listener 接口）落到目标页面组件、而宿主接线可能交给其他任务时；定义弹层、对话框共用的宿主参数对象，以及集成阶段给页面补写它的构造调用时

## 适用情境

源 Fragment 在 onAttach 中把宿主 Activity 强转为自定义 Listener，结果、建议、历史等点击都经 listener 打开详情；目标页面被多个宿主挂载（主框架浮层、其他页的浮层、Navigation 路由），写页面的任务只有页面文件写权，宿主接线按流程交给后续任务。也包括源端对话框确认后直接调 Activity 级提示方法（如 showSnackbar），目标把提示出口做成宿主参数对象的注入回调、由各页面构造时传入。

## 例外与边界

- 源端用安全转换（as? Listener）或空检查调用、宿主可以不实现且未实现时点击本就无响应的，照源端保留可选回调。

## 原因

onAttach 强转意味着每个宿主都必须实现回调；译成带空默认值的 @Event 后，漏接的挂载点照常编译、点击静默无效，跨文件接线只在回执散文里移交时，没有后续任务会补上。弹层经宿主参数对象取提示出口时同理：可省参数用空函数顶上，页面漏传照常编译，确认后的成功与无内容提示静默丢失。

## 做法

1. 源端必有行为的宿主回调（导航、确认后的结果提示）不写空函数缺省：经参数类或构造函数注入的设为必填，让漏传在编译期报错（提示类也可缺省接到应用级提示出口）。导航回调：源端导航由宿主在 onAttach 统一接收时，优先让页面经工程已有的共享导航栈自行打开目标（如宿主已持有的 NavPathStack，用 pushPathByName(目标名, 实体键)）；保留回调时用 @Require 让挂载点必须传入，漏接的挂载点在编译期报错；只去掉默认值不够，@Event 没有初始化时会自动生成空回调，漏传照常编译。@ComponentV2 页面里 @Require 只能和 @Param、@BuilderParam 一起用，写 @Require @Event 编译报错，必须传入的导航入口写成 @Require @Param（如 NavPathStack，或带打开方法的 class 对象）；@Component 页面可把回调写成 @Require 普通成员变量（API 12 起校验）。
2. 宿主绑定要交给其他任务时，按工程移交约定在页面里登记带负责方、绑定内容和 grep 验证式的移交项；返回前用一条命令列出组件的全部挂载点连同其后几行参数（例如 grep -rn -A8 '组件名(' 页面目录），只看没出现回调名或导航栈参数的挂载点，有未接的就把对应验收记为未完成；回调或导航栈已用 @Require 声明的，漏接由编译报错暴露。回调经宿主参数对象注入时，按构造点检索（new 参数类名(）逐个核对实参。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-3d7b09d9d829b0743a85](../../../../store/cases/case-3d7b09d9d829b0743a85/d373e0f9c880b6dc84231e187f99ffe01e89e2a2ee6cfe3e923e439ffed3be98.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`d373e0f9c880b6dc84231e187f99ffe01e89e2a2ee6cfe3e923e439ffed3be98`
- [case-cff712296c17f9bf8dda](../../../../store/cases/case-cff712296c17f9bf8dda/cd36230804d2b0bc7c1f852513aa623a47941bc20e7a373fae0c7ff7fe66a117.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`cd36230804d2b0bc7c1f852513aa623a47941bc20e7a373fae0c7ff7fe66a117`
