<!-- lesson-ba953db15ca4137655bb · 由 lesson-6aeb4924b6d6ee3d15f6 那组卡重新归并 · 新建 -->

# 源端叠层按状态和热区分配触摸时，在 ArkUI 实际覆盖节点上设置透传或阻断

## 何时使用

把 Android 的装饰绘制、可开合的遮罩、消费触摸的前景控件或临时拖拽阴影迁成叠在可点内容上的 Stack 或 Stage 的 ComponentContent 时。

## 适用情境

源端通过绘制层、遮罩启停、View 的 clickable 或触摸处理来决定底层能否继续响应。目标侧用常驻容器、定位包装、带通用属性的自定义组件实例或全页浮层重建，实际覆盖节点仍用缺省命中，或者本该消费触摸的上层只挂了空点击回调。

## 例外与边界

- 源端展开时由遮罩接管外部点击的，展开态保留阻断，关闭态按源端放行。
- 源端滑动内容层或唤起区域本身处理手势时，保留原热区的手势，关闭自身或整棵子树命中只用于相应区域确实无需接收输入的分支。

## 原因

ArkUI 在手指按下时按实际节点和热区收集触摸响应链。缺省命中的绘制子节点、调用处产生的包装节点和构建代理节点都可能挡住下层。透传宿主内的空点击回调只登记点击处理，阻断下层仍取决于实际命中模式。

## 做法

1. 从源端的遮罩状态、绘制节点或 clickable／触摸回调确定当前状态和热区究竟应放行还是独占，再对照目标 Stack 的重叠节点或 ComponentContent 的构建根。将放行写到实际覆盖节点，将阻断限定在源端会消费触摸的区域，保留已有的等价设置。
2. 源端关闭时允许下层接收点击、开启时由遮罩接管的，在仍常驻的全屏 Stack 上写 `.hitTestBehavior(isOpen ? HitTestMode.Default : HitTestMode.Transparent)`，保留开启态遮罩及关闭态仍需工作的唤起手势。纯绘制子节点仍为缺省时，在只做定位的 Row／Column 和实际绘制节点上分别设 `None`，整棵重叠装饰子树都无需接收时，Stage API 20 起可在它的根上改用 `BLOCK_DESCENDANTS`。
3. 源端提示条或动效播放时仍允许下层点击，而目标在自定义组件实例上写了 `width`、`height`、`zIndex`、`margin`、`padding` 或 `position` 等通用属性时，在该调用处的实例上设 `Transparent`，只承担定位且自身无需响应的实例包装设 `None` 并保留内部节点该有的命中。播放状态由宿主管理的短时动效可用 `if` 只在播放期间构建，并保留播放期挂载点的命中设置。
4. 源端前景会消费触摸时，给自己持有触摸或点击动作的按钮、展开行及其他独占热区节点设 `Block`，只用于无须让后代响应的位置，纯定位的外包节点设 `None`。若条体位于 `Transparent` 宿主下且需要保留子按钮的命中，或该热区必须跨层挡住低优先级兄弟和父级，Stage API 20 起把 `BLOCK_HIERARCHY` 写在条体的整个源热区上，API 9 至 19 可将消费触摸的区域与底层处理移为同一 Stack 的兄弟，把底层回调挂在底层分支上，保留子按钮的上层容器用 `Default`，独占的上层叶节点用 `Block`。
5. 源端阴影只随一次拖拽出现，而目标在页面初始化时就挂 `ComponentContent` 的，在 Stage API 12 起从页面的 `UIContext.getOverlayManager()` 取管理器，阴影出现时 `addComponentContent`（已有排序调用可保留 `addComponentContentWithOrder`），阴影消失、取消或离页时 `removeComponentContent` 同一实例。
6. 窗口浮层必须常驻时，让 `ComponentContent` 的 builder 直接以 `Stack` 等可设属性的容器作根，把需放行的状态设为 `Transparent`、源端要求此层接管的状态设为 `Default` 并保留接管节点。根的交互态来自 builder 参数时，用同类型参数调用 `content.update(args)`，通过 `BuilderNode` 挂载且以自定义组件或条件语句作根的重叠层也可用这个容器根控制命中。
7. 同一节点已有 `onTouchIntercept` 并按触屏按下的位置或状态分配热区时，从回调的各分支返回相应的 `HitTestMode`。

## 可选检查

- 可上机时，点阻断热区并确认下层 `onTouch`、`onClick` 均未触发，再点空白区、关闭态和纯动效播放中的下层控件，确认下层动作可达，最后复核唤起手势和上层子按钮。
- 无法上机时，按重叠的 Stack 子节点写下覆盖范围、源端触摸归属及设置所在节点，单列自定义组件调用处和实际绘制子节点。

来源支持：2 张卡 · 已知 1 次迁移（部分未记录） · 已知 1 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1，Google Maven 源码包 androidx.compose.material3:material3 1.0.0、androidx.compose.material3:material3-android 1.5.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 何时使用 / 做法第 1、4 步〕在 Android ViewGroup 未截获且命中上层 View 的普通按下分发中，View 未覆写 `onTouchEvent` 时，`android:clickable="true"` 或 `setOnClickListener` 置为可点的 View 即使没有有效的点击动作也会消费输入，父容器在首个返回已处理的上层子节点停止向更下方兄弟派发。
- 〔适用情境 / 例外与边界 / 做法第 2 步〕Compose Material3 的 `ModalNavigationDrawer` 在已核的 `material3` 1.0.0 和 `material3-android` 1.5.0（遮罩色有效）都让关闭态遮罩无点按回调、开启态遮罩接收点按，宿主仍按 `gesturesEnabled` 启用抽屉水平拖动。
- 〔标题 / 原因 / 做法第 1、2、6 步〕ArkUI 声明式通用属性 `hitTestBehavior(value: HitTestMode): T` 和 `HitTestMode` 为全局声明，自 API 9 起支持，普通页面节点未另设模式时为 `Default`，自身与子节点参与命中且命中可挡住下层兄弟，祖先仍可参与。
- 〔原因 / 例外与边界 / 做法第 1、2、3 步〕`Transparent` 为当前节点、子节点和被它盖住的兄弟保留命中机会，子节点仍按各自模式测试，`None` 仅跳过自身并保留子节点的命中。在文档的重叠 Stack 中，上层容器为 `None` 时缺省按钮仍可挡住下层，绑定在该容器自身的触屏事件和手势也因自身未命中而收不到。
- 〔例外与边界 / 做法第 2 步〕Stage API 20 起，`HitTestMode.BLOCK_DESCENDANTS` 让当前节点及全部后代都退出触摸测试，祖先仍可参与。
- 〔原因 / 做法第 2 步〕抽屉关闭态的面板移出屏幕、边缘唤起条已设 `Transparent` 时，覆盖整个页面的上层 Stack 若仍用 `Default`，下层页面控件无法点按。
- 〔原因 / 做法第 3 步〕给自定义组件调用处的实例设置通用属性时，ArkUI 把属性挂在额外生成的 `__Common__` 节点上，组件 `build` 内的根节点拥有自己的属性和命中模式。
- 〔原因 / 做法第 3 步〕全尺寸动效实例的调用处设置宽高及层级且外包节点保留缺省命中时，即使内部 Canvas 为 `Transparent`，播放期间被盖住的网格仍收不到点击。
- 〔原因 / 做法第 3 步〕无触摸职责的提示条实例直接加顶边距且外包节点保留缺省命中时，提示条显示期间被覆盖的工具栏收不到触摸。
- 〔做法第 3 步〕由宿主状态控制的 ArkUI `if` 从真转假且无 `else` 时，框架移除原分支构建的组件并且不创建替代内容，条件为真期间该分支节点仍按自己的模式参加命中。
- 〔例外与边界 / 做法第 4 步〕`HitTestMode.Block` 让自身命中、屏蔽子节点，命中时挡住兄弟和祖先，Stage API 20 起的 `HitTestMode.BLOCK_HIERARCHY` 则允许自身和子节点响应，并阻止低优先级的兄弟和父节点参与。
- 〔原因 / 做法第 4 步〕前景条体位于 `Transparent` 宿主下且只加空 `onClick` 时，点条内操作仍可先触发下层的列表 `onTouch`，使本次前景动作失效。
- 〔适用情境 / 做法第 5 步〕已附着的 Android View 发起普通指针拖拽时，`startDrag` 委托给 `startDragAndDrop`，后者用 `DragShadowBuilder` 构建本次拖拽的阴影，`ViewRootImpl` 收到 `ACTION_DRAG_ENDED` 时释放本次拖拽表面的引用。
- 〔做法第 5 步〕Stage API 12 起，从 `@kit.ArkUI` 可导入 `UIContext`、`OverlayManager` 和 `ComponentContent`，`UIContext.getOverlayManager(): OverlayManager` 返回管理器，`addComponentContent(content: ComponentContent, index?: number): void` 将节点默认居中叠到页面上（省略 index 时加入普通浮层的最高层），`removeComponentContent(content: ComponentContent): void` 摘除指定节点。
- 〔做法第 5 步〕Stage API 18 起，`@kit.ArkUI` 的 `OverlayManager.addComponentContentWithOrder(content: ComponentContent, levelOrder?: LevelOrder): void` 添加节点时指定浮层显示顺序，省略 `levelOrder` 时用 `LevelOrder.clamp(0)`。
- 〔原因 / 做法第 5、6 步〕窗口浮层的 `ComponentContent` 用自定义组件作构建根并一直挂载时，内层 Stack 为 `None` 仍可被外侧 `BuilderProxyNode` 截住命中测试，使覆盖的页面区域收不到点击。
- 〔原因 / 做法第 6 步〕`BuilderNode` 的 builder 直接返回自定义组件或以 `if`／`ForEach` 等语法节点为根时会生成无法直接设置属性的 `BuilderProxyNode`，以可设属性的容器作根时该容器直接承担外层命中，设 `Transparent` 可让重叠兄弟参与测试。
- 〔做法第 6 步〕Stage API 12 起，`@kit.ArkUI` 的 `ComponentContent<T extends Object>` 可用 `constructor(uiContext: UIContext, builder: WrappedBuilder<[T]>, args: T)` 传入构建参数，`update(args: T): void` 更新同类型参数及所构建的内容，全局 `wrapBuilder<Args extends Object[]>(builder: (...args: Args) => void): WrappedBuilder<Args>` 自 API 11 起可封装全局 `@Builder`。
- 〔原因 / 做法第 7 步〕Stage API 12 起，全局通用方法 `onTouchIntercept(callback: Callback<TouchEvent, HitTestMode>): T` 在按下的触摸测试中调用并以返回模式控制当前节点的命中，`attributeModifier` 内调用从 API 20 起受支持。
