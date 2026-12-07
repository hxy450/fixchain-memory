# 源端跳转前写入的共享状态（如播放队列）是跳转契约的一部分，按原顺序迁移

## 何时使用

功能接线阶段，把列表项点击 → 启动目标页的链路迁成目标导航调用时；路由核验阶段比对跳转一致性时

## 适用情境

源端点击处理在 startActivity 之前先把当前列表（过滤后）交给共享播放器或仓库（如 setPlaylist(list, position, true)），目标页只显示共享状态；目标跳转参数只带 id 一类字段。

## 原因

跳转参数不是完整契约：目标页若从共享引擎读取当前项和队列，调用方漏掉交接时，目标页显示的是上一次残留的状态（错曲、错列表）。把这一步归给“别的功能域”或假定目标页会按参数自行加载时最容易漏。

## 做法

1. 把源端 startActivity 之前的每个副作用逐条列出，在目标端 push 之前按同一顺序落地；某步写入在目标变成异步（如先按 id 异步查询实体再写入共享状态）时，await 写入完成后再 push，等待期间防重复点击，不发起写入后立即跳转。
2. 想把某一步归给其他模块、或假定目标页按参数自行加载时，先打开目标页与共享引擎确认数据来源。
3. 路由核验比对一致性时，除目标页与参数外，还要比对跳转前的状态写入。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 1 步〕ArkTS 的 async 函数返回 Promise；函数里的 await 会暂停这个函数，直到所等的 Promise 变为 fulfilled 或 rejected 才往下执行；Promise 状态改变后，then、catch、finally 注册的回调进入微任务队列，等当前这段同步代码（宏任务）执行完才运行；所以调用方不 await 而直接执行下一句时，下一句先于这个 async 函数里 await 之后的语句执行。await 只能写在 async 函数里；async 函数执行中抛出的异常使返回的 Promise 变为 rejected
- 〔做法第 1 步〕NavPathStack.pushPathByName(name: string, param: unknown, animated?: boolean): void（API 10 起）与 pushPathByName(name: string, param: Object, onPop: Callback<PopInfo>, animated?: boolean): void（API 11 起）返回 void、不返回 Promise，animated 默认 true；pushPath(info: NavPathInfo, options?: NavigationOptions): void（API 12 起）可用 options.launchMode 选 LaunchMode：STANDARD（默认）每次 push 都把指定页入栈，MOVE_TO_TOP_SINGLETON 栈里已有同名页时把它移到栈顶，POP_TO_SINGLETON 栈里已有同名页时移除它上方的页，NEW_INSTANCE 不复用栈中同名实例；连续调用多个栈操作方法时中间过程被忽略，只显示最终的栈操作结果；应用在后台时调用栈操作，回到前台时才刷新
- 〔做法第 1 步〕通用属性 enabled(value: boolean)（API 7 起）为 false 时组件不可交互、不响应点击等交互操作，不设时可交互；禁用控制只在按下时生效，按下之后的交互过程中再改 enabled 不起作用
