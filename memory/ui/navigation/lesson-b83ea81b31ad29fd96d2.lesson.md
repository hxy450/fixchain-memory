# 业务 Activity 基类回调有查找或状态守卫时，先按各子类布局和回调分支接副作用

ID：`lesson-b83ea81b31ad29fd96d2` · 版本：3

[本主题](index.md)

## 何时使用

源页只继承自定义 Activity 基类、仅覆写页面名或调用 super，而基类有 onCreate/onDestroy、可见周期、返回或 dispatchTouchEvent 的业务行为；目标 struct 只有显式埋点、共享对象无逐页调用，或触摸只剩计数。 基类在 onResume/onPause 开关 NFC、在 onNewIntent 消费标签，而目标只在某一页注册、按 struct 存活订阅或收到后广播给多页时也适用。 findViewById 判空、instanceof 或标志位被抄成所有子类都执行的义务，或迁移页在源缺少受查子节点时仍启动整页动画，也适用。

## 适用情境

用于写业务基座与接入目标页面。页面可能先于共享帮助对象产出；事件映射以源端触发、页面身份及目标宿主实际生命周期为准。 NFC 的系统监听归实际 UIAbility，应用内分发归当前有效页。

## 例外与边界

- 源基类没有该副作用、该路径已获准裁剪或目标宿主已在相同触发上执行等效动作时，沿用当前行为。生命周期实例、前后台可见性或代理触摸由实际宿主拥有时，把相应动作接在该宿主。

## 原因

ArkUI 自定义组件 struct 没有继承关系，共享类存在也不会收到页面回调。少接一次实例、返回来源或触摸命中，就会丢展示与退出事件、停留计时或点外收键盘。 同一 UIAbility 下页面被盖住时组件仍可能存活，按组件建销订阅会让后台页面收到标签，单页注销也可能停掉其他页的收卡。 接线义务来自实际进入的分支；继承只让方法可达，条件未成立的页会因无条件接线多出动画或其他动作。

## 做法

1. 沿实际继承与 super 链逐方法列触发、守卫及全部副作用。遇到 findViewById 后判空、类型判断或标志位时，按每页实际装载的布局树（含 include、运行时添加及横竖等限定版本）和该回调的实参、状态逐支填生效条件，仅为成立分支登记页面义务；不成立填不适用。
2. 源 onCreate/onDestroy 按页面实例发生时，在与该页同建同销的自定义组件用 aboutToAppear 初始化时间及上报页面身份，在 aboutToDisappear 以非响应式数据结算；若复用外层组件，在 API 12 起可用 NavDestination 的 onWillAppear/onWillDisappear 绑定候选页实例边界。源要求每次可见变化时，router @Entry 用 onPageShow/onPageHide，NavDestination 从 API 10 起用 onShown/onHidden。
3. 按源页面身份和返回来源产出退出事件，源按整秒计就用起止毫秒差整除取整。系统返回在 NavDestination.onBackPressed、router @Entry.onBackPress 确认真实返回分支后标记，保留原拦截与返回值，自定义按钮在其对应分支单独归因。
4. 源 dispatchTouchEvent 刷新时间并在 ACTION_DOWN 计数与点外收键盘时，给页面实际能收触摸的宿主接 onTouch，把时间更新、TouchType.Down 计数与点外判断按源分支执行一次。点外判断使用已获焦输入框的当前窗口矩形与同坐标系触点；在 Stage API 10 起可用 onAreaChange 的区域及 TouchObject.windowX/windowY，登记当前输入框及其区域，失焦、移除或页面退出时清除登记，点内和未编辑按源继续。
5. 原生 TextInput 点外需要结束编辑时，在有对应控制器且支持 API 10 的宿主调用 stopEditing；源还要求失焦时同时按源焦点语义处理，API 12 起可用 FocusController.clearFocus 将焦点交回页面根。使用自绘输入法会话时，已有 attach/showTextInput 的路径用其配对 hideTextInput；保持触摸原来的消费和子项点击。
6. 如果共享帮助对象还未产出，给受影响的每个目标页登记具体回调、目标方法和接线写者；帮助对象完成后把接法写入公共契约。自己写脚本比对源继承页面、现有目标页的实际回调与调用，只处理缺页、缺回调、仅有帮助对象或仅有标记的项。 接线尚无共同基类或当前切片不能写页面时，先导出页面可调用的显示、隐藏和默认事件入口，并逐页登记接线人和消费点；核实际调用后收口。 给每条有守卫的逐页接线附上生效布局、运行条件或不适用的根据，混合配置保留同一谓词。
7. Stage API 10 起由有效 UIAbility 在 onForeground 用 tag.registerForegroundDispatch(elementName, discTech, callback)，在 onBackground 和必要的销毁兜底用同一 elementName 注销。页显示或隐藏只更新可见页登记。源另有待接收页面状态时独立维护，不把它并到注册里。
8. 回调成功时只把 TagInfo 送给当前可见且具资格的顶页，按源执行真的新标签事件和默认不支持分支。源在同一实例收新 Intent 有暂停、交付、恢复顺序时在页业务层仿真；已有页显示本身不等于收到新标签。任意技术的标签先保留完整 TagInfo 作为发现状态，需要兼容技术的业务再取对应技术对象。

## 可选检查

- 核本次页面创建和退出各发生一次对应事件、非返回退出归因保持原规则，以及有焦点时点内、点外和子项点击仍按原分支。

来源支持：4 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-104a365629bd48069967](../../../store/cases/case-104a365629bd48069967/a1627b0c872858a162cd2b9e32351195aee56ffb8e1323502a880ad30919b798.json) · 结论：diagnosis, recommendation:1
  卡片版本：`a1627b0c872858a162cd2b9e32351195aee56ffb8e1323502a880ad30919b798`
- [case-3735da03c6e544339df6](../../../store/cases/case-3735da03c6e544339df6/38c6e0dfc90fd2fe86eb204ba199a8fd1d8df2fc6b790f9073ac59a0c02a29f8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`38c6e0dfc90fd2fe86eb204ba199a8fd1d8df2fc6b790f9073ac59a0c02a29f8`
- [case-636e89ec76020b176ca2](../../../store/cases/case-636e89ec76020b176ca2/a931bd200894f925bf3b4ff63d3107bcb20248b758bad8c3bd38155d27b36bb6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a931bd200894f925bf3b4ff63d3107bcb20248b758bad8c3bd38155d27b36bb6`
- [case-f174a2d6aee5f1a0f42d](../../../store/cases/case-f174a2d6aee5f1a0f42d/c6de872fd3565503e5ce64d08fbbba8b10d3590e3dedf2ab6326f2358c7905d4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c6de872fd3565503e5ce64d08fbbba8b10d3590e3dedf2ab6326f2358c7905d4`
