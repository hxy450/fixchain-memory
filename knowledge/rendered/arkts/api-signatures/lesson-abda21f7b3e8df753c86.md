# bindMenu 等组件属性方法的 CustomBuilder 参数直接传 this.menu()，不包箭头闭包：编译通过但菜单不弹出

## 何时使用

界面实现阶段，为 bindMenu、bindContextMenu、bindSheet 等组件属性方法传入同一 struct 内的 @Builder 菜单或面板内容时

## 适用情境

目标在同一 struct 内声明 @Builder 菜单方法，准备写 .bindMenu(isShow, () => { this.menu() }, options)；写者参照的是 openCustomDialog({ builder: () => {...} }) 这类运行时 API 或 @BuilderParam 槽的箭头闭包写法，只核对过 d.ts 中 CustomBuilder = (() => any) | void 的签名，单元不编译或不上机。

## 例外与边界

- 向自定义组件的 @BuilderParam 槽传内容时，仍按 @BuilderParam 那一条写箭头闭包；openCustomDialog 等运行时 API 的 builder 选项按其文档写法传入

## 原因

在已观察的工具链（API 23 的 ets-loader）中，组件属性方法的 builder 参数只有写成 this.xxx 或 this.xxx() 才在编译期转换为 builder 对象；箭头闭包原样传入，类型检查和编译都通过，运行时菜单不显示、菜单命令无法执行。没有编译或上机步骤时，签名核对发现不了。

## 做法

1. 属性方法的 CustomBuilder 参数直接传成员 builder：.bindMenu(this.menuVisible, this.filterMenu(), {...})、.bindContextMenu(this.menuBuilder, ...)，不写 () => { this.filterMenu() }。
2. 单元不能编译或上机时，在回执中把“菜单弹出与命令响应”列为未验证项；能编译时看一次中间产物里该参数已被转换成带 builder 键的对象（this.xxx 转成 { builder: this.xxx.bind(this) }，this.xxx() 转成 { builder: () => { this.xxx.call(this) } }），而不是原样传入的箭头函数。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 原因〕CustomBuilder（API 8 起）声明为 type CustomBuilder = (() => any) | void：任何无参箭头函数都满足这个类型，类型检查不区分 @Builder 的引用和普通箭头函数；文档写它在使用时结合 @Builder，void 表示不传入 @Builder 函数
- 〔原因〕bindMenu 的 content 传 () => { this.xxx() } 箭头闭包时，API 23 工具链的类型检查和编译都通过，设备上点按钮菜单不弹出、菜单命令无法执行；同一处传 this.xxx() 时菜单能打开、关闭并执行命令
- 〔原因 / 做法第 1、2 步〕API 23 SDK（6.1.0.105）的 ets-loader 对 bindMenu、bindContextMenu、bindSheet、bindContentCover、background、overlay、swipeAction、dragPreview、customKeyboard、bindSelectionMenu 等属性方法（bindPopup、onDragStart 另走专门的处理）的实参逐个看：@Builder 方法的引用 this.xxx 转成 { builder: this.xxx.bind(this) }，@Builder 方法的调用 this.xxx(…) 转成 { builder: () => { this.xxx.call(this, …) } }，全局 @Builder 的 xxx、xxx(…) 也转成带 builder 键的对象，两支是这些写法的条件表达式逐支转换（另认 wrapBuilder、mutableBuilder 的写法）；箭头函数等不属于这些写法的实参原样传出，不包成带 builder 键的对象
- 〔做法第 1 步〕bindMenu 有两个重载，都是 CommonMethod 上的通用属性、不用导入：bindMenu(content: Array<MenuElement> | CustomBuilder, options?: MenuOptions): T（API 7 起，点击组件弹出）；bindMenu(isShow: boolean, content: Array<MenuElement> | CustomBuilder, options?: MenuOptions): T（API 11 起，显隐由 isShow 控制，默认 false；菜单要等页面全部构建完才能显示，构建中设为 true 会导致位置和形状出错；API 18 起 isShow 支持 !! 双向绑定）
- 〔做法第 1 步〕bindContextMenu(content: CustomBuilder, responseType: ResponseType, options?: ContextMenuOptions): T（API 8 起，长按或右键弹出，不支持鼠标长按）；bindContextMenu(isShown: boolean, content: CustomBuilder, options?: ContextMenuOptions): T（API 12 起，显隐由 isShown 控制，默认 false，页面构建完成前设为 true 可能位置形状出错或弹不出，API 18 起支持 !! 双向绑定）；bindSheet(isShow: boolean, builder: CustomBuilder, options?: SheetOptions): T（API 10 起；isShow 自 API 10 起支持 $$、API 18 起支持 !! 双向绑定，不是双向绑定时拖拽关闭半模态不改 isShow 的值）
- 〔例外与边界〕给子组件的 @BuilderParam 传 this.xxx（@Builder 方法的引用）时，@Builder 里的 this 指向子组件；传 (): void => { this.xxx() } 箭头函数时，this 指向传参的父组件
- 〔例外与边界〕UIContext.getPromptAction().openCustomDialog(options) 文档示例的 builder 选项写成 builder: () => { this.xxx() }；文档说明在作为对象属性的 builder 箭头函数里调用局部 @Builder 会自动绑定 this、不用编译工具链处理（swipeAction 的 start、end 的 builder 示例同样写法），全局 @Builder 当 CustomBuilder 传递时由编译工具链生成绑定 this 的代码
