# 全幅空态、关闭抽屉或共享浮层盖住底页时，按实际节点与交互状态分配触摸

ID：`lesson-ea71451bcd6e7d28ba08` · 版本：12

[本主题](index.md)

## 何时使用

目标面板根写 hitTestBehavior(HitTestMode.Block)，范围或子序改过后遮罩漏挡，或全尺寸地图或透明装饰挡住底页。源覆盖动效在播放期才挂上，目标却常驻全屏 Canvas/包装层，空闲只清画布时也适用。侧滑行露出操作按钮，按钮被内容层拦截，或为放行按钮把整张内容卡设为 HitTestMode.None 后，卡片点击或反向滑动无法收起时也适用。 源按钮上方只有不可点击的进度环、加载圈或装饰，目标同尺寸 Stack 仅底层 Image 有 onClick，纯展示层挡住按钮时也适用。 用 ComponentContent 常驻挂拖拽阴影，或给自定义组件加 margin 后遮工具栏，透明宿主里的撤销条和悬浮按钮导致底层 onTouch 同时触发，也适用。 共享标题栏把面板挪进自己的 Stack 或 .overlay()，宿主仍在后声明全幅点外关闭层，点面板项只会关闭时也适用。 关闭抽屉只剩屏外面板或唤起条、渐隐条只给外包 Row 设 None、或全尺寸动效实例只有内部 Canvas 写透传时，也按实际覆盖节点处理。 空态或加载组件铺满 Stack，只在调用处设 None、内部仍有默认命中的容器时也命中。

## 适用情境

用于同一窗口中 Stack 兄弟、框架模态内容、原生地图上的 ArkUI 控件及仅在播放期存在的覆盖层。以需要存在的时段、真实重叠和交互热区决定分层。也用于同一行内共同存在的内容点击、横向滑动与露出操作热区。 也覆盖 Stage 窗口 OverlayManager 和带通用布局属性的自定义组件实例。

## 例外与边界

- 只需拦内缩内容时保持实际范围。可见范围、隐藏态和触摸等效的已有实现沿用。
- HitTestMode.Block 留给无交互后代且确需阻止祖先命中的拦截叶子。地图要拖动、缩放或点选时保留地图命中。
- 侧滑行已经支持从规定热区横滑收起、展开时点击内容收起、闭合时点击详情，且操作按钮可独立使用时，保留该分配。

## 原因

清空画布不会移除宿主组件，命中仍按整棵层级和热区收集。Block 放在内容祖先会吞掉子项触摸，常驻覆盖节点则可能在动效看不见时仍挡住点击和滑动。内容卡自身还持有点击或横滑时，None 会让同一节点的这些入口失去命中。 标题栏子树与宿主捕获层不是同一组兄弟，面板画到内容区仍可能被宿主层先命中。 None 仅取消该节点自身，内部条带仍能命中。共享组件调用处的通用属性可能生成位于内部 Canvas 之外的包装节点，其默认命中会覆盖底页。 全幅空态内的默认命中子树会让下层搜索框无法重新聚焦。

## 做法

1. 全幅空态只在调用处设 None 时，先按第 5 步处理组件内部根，按空态有无重试分别选择命中。先沿可见控件到根定位实际覆盖层，区分纯视觉、拦截层和交互内容。点外关闭层后声明且与子组件绘制的面板重叠，或以共享组件替换旧面板时，先保留锚点、层次、点内、点外及返回关系，按第 3 步把两层移到同一宿主。面板祖先的 Block 或 API 20 起的 BLOCK_DESCENDANTS 用 HitTestMode.Default 恢复子节点命中。侧滑行走第 7 步，单热区或纯装饰走第 5 步。给组件加 margin、padding 或 position 时把实际包装节点纳入命中树，只负责偏移用 None，包装内外均须响应才用 Transparent。 调用处给自定义实例写 width/height、zIndex 或 margin 时，把该实例与组件内部根各当作实际节点，替换时保留仍需要的实例命中配置。 源要求底页在关闭态或播放期可触摸时，仍覆盖底页的宿主或实例用 Transparent。无输入的装饰条给实际有热区的节点写 None。
2. 源在播放时添加全屏层、结束或取消时移除时，用可观察播放态在每个实际宿主的 Stack 条件挂载整个组件，结束、取消或离开宿主统一清理。组件在 aboutToAppear 接本次播放参数，到 Canvas.onReady 才开始绘制首帧，播放中用清画布清理前帧。 窗口级 ComponentContent 自 API 12 起在真正显示时 addComponentContent，停止、取消或退出宿主时 removeComponentContent。确须常驻且组件包装根会截获触摸时，让构建根直接是可设触摸策略的 Stack 帧节点，按当前交互态管理命中和子项可见性。 源播放期间也透传时，条件挂载只管存在期。调用处带通用属性的覆盖实例用 HitTestMode.Transparent，内部按各子节点是否响应处理。
3. 页内遮罩和可点击面板放在覆盖有效窗口、不带内缩页 padding 的同一个根 Stack，面板在遮罩后声明并保持更高层，内部空白由面板接住，遮罩只处理点外关闭并消费该次事件，可用 HitTestMode.Block 的独立拦截叶子。共享组件自身节点不能同时覆盖实际窗口和保持该顺序时，API 12 起从其 UIContext.getOverlayManager() 增删同一个 ComponentContent，Builder 内放两层并在构造前准备有效关闭回调。显示时挂载，关闭、宿主隐藏或离开时按源契约移除。已有全窗根 Stack 可用时由该同层分支承载两者。
4. 迁入同窗模态 showCustomDialog 或 showBindSheet 且框架已禁止外部交互时，移除重复自绘防穿透层、外层显隐命中切换及内容祖先的 Block。若源允许外部交互，按对应接口选项开放，面板内容仍用 Default。
5. API 9 起实际覆盖的直接子层若需保留自身或子项响应并放行低层，用 HitTestMode.Transparent。已验证打开时阻挡、关闭时透传的抽屉宿主用 `isOpen ? HitTestMode.Default : HitTestMode.Transparent`，唤起条仍按源处理。无输入的整组装饰给包层和实际有热区的叶子用 HitTestMode.None，Stage API 20 起整棵无交互后代的子树可用 BLOCK_DESCENDANTS 跳过。子序、尺寸、alignContent 或内距变化后按原绘制顺序重新找覆盖层，水印确用 overlay builder 时让最外层 Transparent。 若同尺寸播放键、环和加载圈原本是单一动作，给保持原大小的外层 Stack 挂一次 onClick，去掉底层的重复回调。较大装饰叠在较小按钮上时保留按钮自身 onClick，纯展示上层用本步的穿透或无命中方式。 对 API 20 起的 Stage 全幅空态或加载层，在内部根按当前是否有交互子项设置命中。纯展示用 HitTestMode.BLOCK_DESCENDANTS，有重试等必须接住触摸时用 HitTestMode.Default。较早 API 把纯展示根及实际有热区的后代一并设 None，节省空间且等效时也可保留原尺寸叶子叠层。调用处若另生成覆盖节点仍执行第 1 步。
6. 保存遮罩跟随真实写入，必须确认的引导独立持有关闭状态。纯视觉地图用 HitTestMode.None，有地图交互的保持命中，前景按钮保留自身事件。Swiper 只需禁手势翻页时用 disableSwipe(true) 且保持 enabled(true)。
7. 让露出的侧滑按钮只在实际操作热区命中，同一 Stack 的兄弟互挡时把按钮放到该区域上层，内容区继续接展开时收起和闭合时进详情。两区都需横滑或必须关闭内容节点自身命中时，把横向 PanGesture 用 parallelGesture 接到包住两区的可命中行容器，按钮用 Default 让祖先也能参与。若仍需点击收起，把点击接到可命中的内容热区。
8. 源条体或浮动菜单必须阻断底层 onTouch 时，在真正的拦截节点设命中模式。交互叶子可用 Block。透明宿主下整块条体须保留按钮子树且阻断低优先兄弟及祖先时，Stage API 20 起用 BLOCK_HIERARCHY 并让条体铺满实际热区。更低 API 可让面板作为直接覆盖的默认命中兄弟，必要时按源遮挡范围加单独拦截叶子，核子按钮和下层空白各自可达。 源返回优先关可见面板时，在实际宿主 onBackPressed 关闭并返回 true，面板不可见时走原返回。

## 可选检查

- 本次涉及的浮层自己写脚本批量找 HitTestMode.Block，检查命中的祖先，核面板、遮罩、重叠底页与上下安全区。一次性覆盖在空闲、取消及结束后用 dumpLayout 看不到全屏节点，再在原宿主点按、横滑和折叠。首帧必须可见。遇空命中用 Touch test result is empty 日志定位。
- 地图与 Swiper 分别核要求保留的地图操作、前景控件和滑动禁用，主动确认的引导核确认前持续存在。
- 侧滑行核展开后点操作按钮只跑该动作、在允许的热区反滑收起和点击内容收起，以及闭合时点击进入详情。
- 对本次穿透浮层在相同设备点按条体、按钮、覆盖外空白及工具栏。核拖拽阴影未显示时无窗口残留，撤销前没有触发底层提交。
- 替换共享栏或改 .overlay()/position 后，打开该面板实点一个菜单项、面板内空白、底下的列表行和返回键，核项动作、仅外点关闭且不下传、返回优先关闭可见面板。
- 逐个点本次关闭的抽屉上、渐隐条覆盖处与动效播放时的底层控件，打开抽屉再点内外。不能上机时，列本次重叠区域中包装、实节点及各分支模式。

来源支持：15 张卡 · 已知 8 次迁移（部分未记录） · 已知 8 个应用（部分未记录）

## 来源（按需复核）

- [case-04178e1a3b32bf86bd44](../../../store/cases/case-04178e1a3b32bf86bd44/22f6cd2bfcd24312ac9913041661f6fd3bdef3dfc4234de82e7ebd3e03c283f1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`22f6cd2bfcd24312ac9913041661f6fd3bdef3dfc4234de82e7ebd3e03c283f1`
- [case-17a1b7a8f9035398523a](../../../store/cases/case-17a1b7a8f9035398523a/38ce90e0b87cb087dc752ad6a5c0231c518e191ade8839d2e06e1fe31af45d7f.json) · 结论：diagnosis, recommendation:1
  卡片版本：`38ce90e0b87cb087dc752ad6a5c0231c518e191ade8839d2e06e1fe31af45d7f`
- [case-18113e210e1369d79e1d](../../../store/cases/case-18113e210e1369d79e1d/37c16bc6650280d7876fddb5a21db4abf1271051790070ee84ba091ba04450fb.json) · 结论：diagnosis, recommendation:1
  卡片版本：`37c16bc6650280d7876fddb5a21db4abf1271051790070ee84ba091ba04450fb`
- [case-2f1588d16e333f764904](../../../store/cases/case-2f1588d16e333f764904/41137c9c24a737ad0b84d76a9778aff790e746f40c6871c34300524f64e73aa1.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`41137c9c24a737ad0b84d76a9778aff790e746f40c6871c34300524f64e73aa1`
- [case-30d42aa2ba7c8354db17](../../../store/cases/case-30d42aa2ba7c8354db17/caedcf037b4f51f56e370b09f5e18559d3a5abf76c513a88e701ad9ca342fe0f.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`caedcf037b4f51f56e370b09f5e18559d3a5abf76c513a88e701ad9ca342fe0f`
- [case-31b1116c0e0aec40a307](../../../store/cases/case-31b1116c0e0aec40a307/45f29a424b3a08df11908ce33b195bcdd94d531f1e4b5399880ce50a928efcd3.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`45f29a424b3a08df11908ce33b195bcdd94d531f1e4b5399880ce50a928efcd3`
- [case-37ef7d33ab4655385e6f](../../../store/cases/case-37ef7d33ab4655385e6f/fdcf6c3cd31bc1665c4c5019cb403126011d55c2fef18000c729355e6c5af9ee.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`fdcf6c3cd31bc1665c4c5019cb403126011d55c2fef18000c729355e6c5af9ee`
- [case-51d51ad98738e338df19](../../../store/cases/case-51d51ad98738e338df19/4b4648a54d0b19a84c842088554c0b057c5c8941db9a7d98ae885a39678a9db7.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4b4648a54d0b19a84c842088554c0b057c5c8941db9a7d98ae885a39678a9db7`
- [case-57a208ad2e9541272704](../../../store/cases/case-57a208ad2e9541272704/8d2a2903f578b837bbe4fbae23c3df7cbdd8897003895ed0d906609949fd4c6d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8d2a2903f578b837bbe4fbae23c3df7cbdd8897003895ed0d906609949fd4c6d`
- [case-677059269bdbd772e57e](../../../store/cases/case-677059269bdbd772e57e/290a0eaff1f52607ef8268c36fb9db8f48f22f8b688190eac283059e0200b5d4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`290a0eaff1f52607ef8268c36fb9db8f48f22f8b688190eac283059e0200b5d4`
- [case-6e61753b3963ee35ce9a](../../../store/cases/case-6e61753b3963ee35ce9a/6159e578ac0956e3c7f6d3aa57964cce26fe3867f1b85c958ea021a60e2bdba6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`6159e578ac0956e3c7f6d3aa57964cce26fe3867f1b85c958ea021a60e2bdba6`
- [case-845bfd8c093e7d531cd4](../../../store/cases/case-845bfd8c093e7d531cd4/de7ca71b50e7ddcbe58900c12dc2a828e9fac7d95169a90f773c3a2b7d6b43b6.json) · 结论：diagnosis, recommendation:3
  卡片版本：`de7ca71b50e7ddcbe58900c12dc2a828e9fac7d95169a90f773c3a2b7d6b43b6`
- [case-8809177953953374a01e](../../../store/cases/case-8809177953953374a01e/0f0a55473275f4a825fd345992d4bfd1b18db95262ea8d48b11572f0c0dfc81f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0f0a55473275f4a825fd345992d4bfd1b18db95262ea8d48b11572f0c0dfc81f`
- [case-8c39ab17c6d5d6951b85](../../../store/cases/case-8c39ab17c6d5d6951b85/796574d749b54d8ee6e66c5b5155d52d6bace8c5c9ee6cf077720c9c82fb75ab.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`796574d749b54d8ee6e66c5b5155d52d6bace8c5c9ee6cf077720c9c82fb75ab`
- [case-d38fbc2e9b64b7c3338b](../../../store/cases/case-d38fbc2e9b64b7c3338b/0c81ee0d0f88b740ca143860bd386d61a44268d1703fbe3e4e239c5375013a71.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5
  卡片版本：`0c81ee0d0f88b740ca143860bd386d61a44268d1703fbe3e4e239c5375013a71`
