# Stack 上层全尺寸容器和页面级遮罩会参与命中测试：不处理点击的覆盖层显式 Transparent，贴底内容栏直接锚定而不套全屏壳，条件遮罩与一次性动效层用根 Stack 条件子节点

ID：`lesson-4a4f8d845a204ffa244b` · 版本：9

[本主题](index.md)

## 何时使用

界面实现与巡检修复阶段，把 FrameLayout 或 Compose Box 叠放层转成 ArkUI Stack、确定各层 hitTestBehavior 与贴底栏的定位方式时；为页面加保存中、引导等全屏遮罩时；实现彩纸等一次性全屏动效的覆盖层时

## 适用情境

源 FrameLayout 中较晚声明、z 序更高的 match_parent 容器本身不可点击却覆盖下方按钮（Android 非 clickable 视图不消费触摸）；目标对应子层是 width/height('100%') 的容器；或页面要在带安全区 padding 的根容器上加全屏遮罩。也包括源 Compose Box 中返回按钮等可点击覆盖层之后，还有以 Modifier.align(Alignment.BottomCenter) 贴底、按内容定高的底栏，目标 Stack 的 alignContent 改为 TopStart 后需要另找贴底方式。也包括源端在触发瞬间向窗口根视图添加全屏、不可点击的动效层并在播完后移除，目标改成常驻挂载、带 zIndex 的全屏自定义组件，只给内部 Canvas 设 HitTestMode.None。也包括按钮之上叠有同尺寸、不可点击的自绘进度环或加载圈（源端触摸落到下层按钮），目标 Stack 保留 z 序而点击只挂在最底层图片上。

## 原因

ArkUI 中没有 onClick 的容器同样参与命中测试（HitTestMode.Default 会阻塞兄弟），全尺寸上层会吞掉下层点击，hilog 表现为 Touch test result is empty。为还原源端 z 序重排子节点后，原先“浮层设 Transparent”的标注会落在错误的层上；调整对齐或几何会放大覆盖区。.overlay() 挂条件 builder 在条件为假时仍会产生拦截触摸的层，挂在带 padding 的容器上又只覆盖内容盒、盖不到底部安全区。另一应用中巡检修复者为让底栏贴底，在返回按钮之后新增 width/height('100%') 的 Column{ Blank(); 底栏 } 作定位壳；这个后声明、默认命中模式的全屏壳盖住了左上角返回按钮，点击无响应，直到给按钮加 zIndex 才恢复。另一应用把完成彩纸组件无条件挂在日视图、月历弹层和详情弹层上（100% 宽高、zIndex 100），空闲时只清空画布；内部 Canvas 设了 None，外层组件节点仍拦截，日视图不能点击和滑动，改为仅在播放期间条件挂载才恢复。

## 做法

1. 按最终声明顺序逐层检查：位于可点击兄弟之上、覆盖其区域且自身不处理点击的容器，显式写 hitTestBehavior(HitTestMode.Transparent)；源端该层本身消费触摸（设了 clickable、longClickable，或挂了点击监听，如用来挡住下层操作的加载遮罩）时，它本来就该拦截，保持 Default，不改成 Transparent。重排子节点或修改对齐与几何后重新核对。 命中模式只作用于写它的节点：外层定位容器写 None 后，内部有尺寸的绘制子节点仍按 Default 命中，照样挡住外层容器下方的兄弟，要在这些子节点上各自写（外层写 Transparent 时下层兄弟仍参与命中）；可开合的浮层容器（如关闭态只剩平移到屏外的面板、遮罩按条件渲染的抽屉浮层）随状态切换，打开 Default、关闭 Transparent。
2. 源端按内容定高、align(BottomCenter) 贴底的底栏，在 Stack 中保持自身尺寸并直接锚到底部（position 的 bottom 边或 RelativeContainer 的对齐规则），不用满屏 Column + Blank 作定位壳；确需全屏壳时给壳设 Transparent，或让可点击的覆盖控件最后声明、提高 zIndex。
3. 页面级全屏遮罩用无 padding 的根 Stack 条件子节点实现（条件为假时不产生节点），不在带 padding 的容器上用 .overlay() 挂条件 builder；复用同仓遮罩时连同挂载层级一起复用。
4. 一次性全屏动效（彩纸、提示动画）按源端生命周期只在播放期间条件渲染，结束或取消回调里移除；不要让全屏组件常驻，只靠内部子节点的 HitTestMode.None 放行。 条件渲染只解决空闲期：源端播放期间也不拦截触摸时，在挂载实例上同样写 Transparent（写 None 只管实例这一层，组件内部按 Default 命中的节点仍会挡住下层兄弟，见第 1 步）——调用处的 width/height/zIndex 等通用属性会生成缺省命中的外层节点，组件内部根节点（含 Canvas）上的设置管不到它（见 lesson-6aeb4924b6d6ee3d15f6）。
5. 按钮上叠的进度环、加载层同样逐个决定命中：纯展示节点设 Transparent，或把 onClick 挂在整个 Stack 容器上，不只挂在最底层图片。

## 可选检查

- 调整 Stack 对齐、上层几何或新增定位壳后，对被覆盖区域的按钮逐个实际点击（不只看节点 clickable 与 bounds），检查 hilog 有无 Touch test result is empty。
- 一次性动效层改动后，空闲态用 dumpLayout 确认该节点不存在，再实测点击、横滑与折叠。

来源支持：8 张卡 · 7 次迁移 · 7 个应用

## 来源（按需复核）

- [case-2f1588d16e333f764904](../../../store/cases/case-2f1588d16e333f764904/41137c9c24a737ad0b84d76a9778aff790e746f40c6871c34300524f64e73aa1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:6
  卡片版本：`41137c9c24a737ad0b84d76a9778aff790e746f40c6871c34300524f64e73aa1`
- [case-37ef7d33ab4655385e6f](../../../store/cases/case-37ef7d33ab4655385e6f/fdcf6c3cd31bc1665c4c5019cb403126011d55c2fef18000c729355e6c5af9ee.json) · 结论：recommendation:3, recommendation:4
  卡片版本：`fdcf6c3cd31bc1665c4c5019cb403126011d55c2fef18000c729355e6c5af9ee`
- [case-51d51ad98738e338df19](../../../store/cases/case-51d51ad98738e338df19/4b4648a54d0b19a84c842088554c0b057c5c8941db9a7d98ae885a39678a9db7.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4b4648a54d0b19a84c842088554c0b057c5c8941db9a7d98ae885a39678a9db7`
- [case-57a208ad2e9541272704](../../../store/cases/case-57a208ad2e9541272704/8d2a2903f578b837bbe4fbae23c3df7cbdd8897003895ed0d906609949fd4c6d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8d2a2903f578b837bbe4fbae23c3df7cbdd8897003895ed0d906609949fd4c6d`
- [case-6e61753b3963ee35ce9a](../../../store/cases/case-6e61753b3963ee35ce9a/6159e578ac0956e3c7f6d3aa57964cce26fe3867f1b85c958ea021a60e2bdba6.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`6159e578ac0956e3c7f6d3aa57964cce26fe3867f1b85c958ea021a60e2bdba6`
- [case-7d423b2bf98cdaabda82](../../../store/cases/case-7d423b2bf98cdaabda82/8441ff125fb267f472ee908947f3d00c83fcf6594fca7b15991b175092fe51b9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8441ff125fb267f472ee908947f3d00c83fcf6594fca7b15991b175092fe51b9`
- [case-8809177953953374a01e](../../../store/cases/case-8809177953953374a01e/0f0a55473275f4a825fd345992d4bfd1b18db95262ea8d48b11572f0c0dfc81f.json) · 结论：recommendation:1, recommendation:2
  卡片版本：`0f0a55473275f4a825fd345992d4bfd1b18db95262ea8d48b11572f0c0dfc81f`
- [case-9b8bac5680e58daada3a](../../../store/cases/case-9b8bac5680e58daada3a/07783b8487f55d819249fc632337f48a461889504642d293282c1e455ffb6591.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`07783b8487f55d819249fc632337f48a461889504642d293282c1e455ffb6591`
