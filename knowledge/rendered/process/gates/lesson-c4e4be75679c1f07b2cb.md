# 接线或收尾时整文件 Write 重写已有页面：写后与上一版逐段 diff，派工范围外的既有写法原样保留

## 何时使用

跨文件接线与收尾阶段，为接入组件槽位、回调而以整文件 Write 重写已有页面或服务时

## 适用情境

收尾者的派工只要求替换组件槽位或接回调，页面里已有前序任务写好的避让区读数、单位换算、条件守卫等与本次任务无关的行；收尾者没有局部 Edit，而是重新输出整个文件。

## 原因

整文件重写会把全部行重打一遍，思考里没讨论过的既有行也可能被悄悄改掉（如把导航指示器避让区的 bottomRect 写成 topRect）；编译照常通过，接线验收只看接线点，回归要到设备上才暴露。

## 做法

1. 能用局部 Edit 完成的接线不整文件重写；必须重写时先留存上一版，写后逐段 diff：不在本次派工清单内的变化逐行还原，确需改动的在回执里写明理由。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕UIContext.px2vp(value: number): number（首段 @since 12）把 px 值换成 vp；全局函数 px2vp（首段 @since 7）自 API 18 起废弃、改用 UIContext.px2vp，全局函数按当前 UI 实例所在屏幕的虚拟像素比换算。
- 〔原因〕window.AvoidArea（从 @kit.ArkUI 导入 window）有 leftRect、topRect、rightRect、bottomRect 四个 Rect，分别是中心位于窗口两条对角线左侧、顶部、右侧、底部的矩形区（visible 字段无实际意义）；Rect 的 left、top、width、height 单位是 px、为整数。屏幕底部导航条（手势条）的避让区落在 bottomRect，topRect 是顶部的矩形区，读 topRect 得不到底部导航条的高度。API 23 起声明里另有以 vp 为单位的 UIEnvWindowAvoidAreaInfoVP（注释为供 ArkUI 环境变量用的避让区信息，statusBar、cutout、keyboard、navigationIndicator 各是一个 UIEnvAvoidAreaVP，其中的矩形为 RectInVP）。
- 〔原因〕Window.getWindowAvoidArea(type: AvoidAreaType): AvoidArea（首段 @since 9）按类型取当前窗口的避让区，窗口没创建或已销毁时抛 1300002。AvoidAreaType 取 TYPE_SYSTEM(0，系统默认区域，含状态栏和三键导航栏)、TYPE_CUTOUT(1，挖孔)、TYPE_SYSTEM_GESTURE(2，侧边返回手势区，当前所有设备都没有这类区域)、TYPE_KEYBOARD(3，固定态软键盘)、TYPE_NAVIGATION_INDICATOR(4，API 11 起，底部导航区域；三键导航显示时底部导航避让区始终存在)；文档 master 另有 TYPE_FLOAT_NAVIGATION(5，三键导航区域)，起始版本 26.0.0，超出本机 SDK 的 API 23。
- 〔原因〕窗口内容做沉浸式布局时，落在避让区域里的内容被遮挡，且无法响应用户点击事件。
- 〔原因〕全屏窗口里底部工具栏没有按底部导航条避让区抬高、贴到屏幕底部与手势条重叠时，设备上点按钮图标中心没有响应，点按钮上缘（手势条区域之外）才响应。
