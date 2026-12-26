# ui/navigation/parameters

跳转契约：点击接导航、路由名与参数、默认值/有效性、多个来源入口，以及跳转前共享状态的交接。；pushPathByName 参数与目标页 instanceof 判型的名义匹配，子页 pop(result) 与来源页 onPop 的回传配套；本应用 Activity 自己处理的 MIME 在应用内路由；带筛选参数回到栈里已挂载列表页（popToName）时状态的写入

[上一级](../index.md)

## 本级经验

- [Compose 带参路由迁到 NavPathStack 时，目的地名用固定名、参数只走 param，pageMap 按固定名精确匹配](lesson-300200dd52892e9dadd2.lesson.md)
  - 时机：界面转换与导航壳实现阶段，写 pushPathByName 与 navDestination 分发时
  - 情境：源端 Compose Navigation 以带占位符的路由模式（如 detail/{id}）注册目的地，并用拼串函数生成实际路由；目标用 Navigation + NavPathStack，由 pageMap 按目的地名分发。已有的前缀分发不能先删：先把所有入栈调用点（列表、详情里的二次跳转、深链等外部入口）改成固定名加 param，参数照旧传到目标页，再把 pageMap 收成精确匹配，否则漏改的入口打不开页面。
- [pushPathByName 传参用目标页 instanceof 的类：ArkTS 名义匹配，同形局部类与 JSON 对象不命中](lesson-b714378f18d168bce81c.lesson.md)
  - 时机：页面转换与功能切片接线阶段，为 pushPathByName 选择参数类型、在 NavDestination onReady 解析路由参数时；计划阶段为分批或并行生成的页面确定路由参数契约时；壳或深链分发器统一为多条路由选择 pushPathByName 参数时；接线收口阶段解除跳转类前向占位（FWD-REF）时
  - 情境：目标页在 onReady 用 instanceof 收窄 pathInfo.param；源端路由是 profile/{id} 一类字符串模板；多个页面由不同写者分批或并行生成，canonical 参数类可能在路由宿主或独立路由模块里，也可能尚未建立；部分参数来自 API 响应 DTO（JSON.parse 得到的普通对象）。前提是目标页用 instanceof 判定；目标页 onReady 本来就只按字段读取、或直接收基元值（如单个 id）时，名义匹配不起作用，发送方照它读取的形状传即可，不为套用这条新建参数类或改动目标页的解析。 也包括壳或深链分发器统一解析 URI 后为多条路由 pushPathByName：源端监听器把 pathname+search 整体交给路由、多个目标页各自从 query 取参，目标页由其他切片实现并各自导出参数类。 也包括发送方写跳转时目标页尚未生成或其参数类未导出，写者先建同形本地类并登记前向占位，由后续切片或收口者解除。
- [同一目标页有多个启动入口时，按全部源端入口的 Intent extras 定义一个共享路由载荷，并实现每个来源分支](lesson-953309e05bc1cd36c0d1.lesson.md)
  - 时机：功能切片、页面转换与编译修复阶段，为有多个入口的目标页（如搜索页）定义路由参数、编写各入口的 push 与接收端解析、实现选中结果的去向时
  - 情境：Android 目标 Activity 被多个入口以不同 Intent extras 启动（如 searchText、locationType、searchFromMap），并按这些 extra 决定结果去向（setResult 回传或跳转下一页）；目标用 NavPathStack 传单一 param，各入口由不同切片、编译修复或巡检修复分别写入。也包括结果页一类接收页按启动方传入的来源类型（fromType）只对特定来源显示“下一步”等跨功能动作，目标契约却规定路由参数只传稳定的媒体或实体 ID、对象留在共享 Store。
- [同一路由参数被调用方与接收页当作不同语义（完整 JSON、实体 ID、预览地址）时，按源端契约拆成字段或在入口解析，不用格式判断把冲突屏蔽成占位](lesson-e202ff0d01ace7dee225.lesson.md)
  - 时机：组件详情、编辑页等页面的实现或按截图补齐阶段，确定页面启动参数与编辑会话模型的契约时；构建修复为悬空引用补建该页依赖的模型与 ViewModel 时
  - 情境：目标页只有一个字符串入参（如 resource），各调用方实际写入完整业务 JSON，页面内部却把它当实体 ID 请求详情、又当图片地址显示；源端页面按已安装实例、用户数据、缓存的完整 JSON 等顺序恢复会话。
  - 例外：拆成独立字段后仍保留源端的会话恢复顺序（已安装实例、用户数据、缓存的完整 JSON 依次回退）：有了实体 id 字段也不能只按 id 请求详情，缓存 JSON 这条恢复来源要留着。；源端接收页本来就按参数格式分支解析（同一参数在源端就有几种合法写法）时，目标照源端的分支逐一实现，每个分支都要走通各自的用法，不算本条要去掉的格式判断。
- [子页回传结果：来源页用 pushPathByName 的 onPop 接收时，子页成功出栈必须 pop(result)，裸 pop() 不触发 onPop](lesson-bd019a59d3ac23b2594e.lesson.md)
  - 时机：跨页回传接线阶段，确定子页成功出栈的调用与来源页读取回传结果的触发点时；规格或基础设施阶段定义回传通道时
  - 情境：源端用 savedStateHandle 的 addReturn/ConsumeReturn 在子页返回后把结果交给来源页；目标来源页用 NavPathStack.pushPathByName(name, param, onPop) 或共享返回值通道接收，生产页与消费页由不同任务分别实现。
  - 例外：只给源端会写回传结果的出栈点补 result：源端取消、系统返回等路径不调用 addReturn 时，目标保持不带 result 的出栈，来源页 onPop 不触发正对应源端没有回传；系统返回、侧滑返回本身不带 result，不触发 onPop，需要在取消时也收到通知的，要单独写取消分支，不靠给所有出栈点硬塞 result。
- [本应用 Activity 声明了某 MIME 的 VIEW intent-filter 时，点该类型文件先路由到应用内页面，其余再交系统打开](lesson-19fcea3969a580d2a3ca.lesson.md)
  - 时机：功能实现阶段，实现文件列表条目点击和“打开方式/按类型打开”的分类型路由时；规格提取阶段写文件打开映射时
  - 情境：安卓文件管理器点击文件或在打开方式里选类型时发 ACTION_VIEW（或经选择器），本应用自己的 Activity（如文本编辑器）在 AndroidManifest 声明了 text/* 等 MIME 的 VIEW intent-filter，所以这些类型在安卓上回到应用内页面；目标里对应的页面是 Navigation 下的 NavDestination。
- [源端带结果回调的选择器（show(..., 当前值) { result -&gt; 写回 }）改为路由页或弹窗打开时，同一改动接通结果回传并写回当前编辑状态](lesson-14509c64bd43100ce443.lesson.md)
  - 时机：界面实现阶段，把源端带回调的选择弹层（文案库、素材库等）改成 ArkUI Navigation 跳转或弹窗，并接到编辑项时
  - 情境：Android 以 DialogFragment.show(..., 当前值) { result -&gt; 写回控件 } 打开选择器；迁移后调用页 pushPathByName 打开同名目的地，目标页参数类只带初始值，或其加载、选中仍是前向引用。
- [源端由宿主 Activity 承接子页或弹层的动作（onAttach 强转 Listener 的导航、结果提示）时，目标注入的回调不给空实现缺省](lesson-c45dcbba307e9998b13f.lesson.md)
  - 时机：页面转换与功能切片实现阶段，把源端由宿主统一接收的导航回调（Listener 接口）落到目标页面组件、而宿主接线可能交给其他任务时；定义弹层、对话框共用的宿主参数对象，以及集成阶段给页面补写它的构造调用时
  - 情境：源 Fragment 在 onAttach 中把宿主 Activity 强转为自定义 Listener，结果、建议、历史等点击都经 listener 打开详情；目标页面被多个宿主挂载（主框架浮层、其他页的浮层、Navigation 路由），写页面的任务只有页面文件写权，宿主接线按流程交给后续任务。也包括源端对话框确认后直接调 Activity 级提示方法（如 showSnackbar），目标把提示出口做成宿主参数对象的注入回调、由各页面构造时传入。
  - 例外：源端用安全转换（as? Listener）或空检查调用、宿主可以不实现且未实现时点击本就无响应的，照源端保留可选回调。
- [源端经深链或带参导航回到列表并指定筛选、目标改为 popToName 回到已挂载的该页时，回退前经它读取的状态入口写入筛选](lesson-402ff95708649629d722.lesson.md)
  - 时机：页面实现与接线阶段，把源端带筛选参数（ID、标签）回到列表的深链或 navigate，迁成 NavPathStack 回退到栈里已有页面时
  - 情境：源端操作完成后（如导入确认）用带参数的深链或 navigate 回到列表目的地，接收端按参数调用状态 setter（如设当前筛选 ID 与标签）；目标列表页已作为 NavDestination 留在栈里，准备用 popToName、popToIndex 回退过去，并把参数对象作为它们的第二个参数传入；列表页的路由参数只在 onReady 里读。
  - 例外：目标不回退到已有实例，而是压入新的页面实例（直接 push 栈里没有的页，或 clear 后用 pushPath(new NavPathInfo(同名, 参数), { launchMode: LaunchMode.NEW_INSTANCE })）时，新页照常在 onReady 从 param 读参数，不适用本条；同一次操作里先 pop、再用默认模式 push 同名页时，系统忽略中间过程、优先复用被弹出的那页而不新建，onReady 不再触发，仍按本条处理；clear 后用默认模式 push 同名页不保证新建（文档只对先 pop 再 push 写了复用），要新建就用 LaunchMode.NEW_INSTANCE
- [源端跳转前写入的共享状态（如播放队列）是跳转契约的一部分，按原顺序迁移](lesson-dfcdbb19cd93d29159b2.lesson.md)
  - 时机：功能接线阶段，把列表项点击 → 启动目标页的链路迁成目标导航调用时；路由核验阶段比对跳转一致性时
  - 情境：源端点击处理在 startActivity 之前先把当前列表（过滤后）交给共享播放器或仓库（如 setPlaylist(list, position, true)），目标页只显示共享状态；目标跳转参数只带 id 一类字段。
- [源页面从 arguments、Intent extras 或缓存接收的实体键与数据，在目标以显式入参承接并由宿主真实传入](lesson-289cab2abd4268b26ce0.lesson.md)
  - 时机：界面转换与接线阶段，为 Tab 子组件、多实例子页或详情页定义入参，并在宿主或调用方挂载、跳转时；生成按名字构造目的地的 Navigation 路由表（pageMap、navDestination 分发函数）时；撤回或调整宿主传给子页面的参数时
  - 情境：源 Fragment 经 newInstance/arguments 或宿主 setCurrentCity 获得城市、ID 等实体键，详情 Activity 经 Intent Serializable 或首页缓存拿到首页数据；目标子组件以 @Param 或路由参数接收，宿主可能新增无参 Builder 挂载，或子组件改读全局选中状态。也包括子页面声明带默认值的状态参数（如当前分组类型），源端据此切换新增按钮与条目元信息，宿主在接线中写了该参数又删掉。
  - 例外：「不让子组件改读全局选中状态」针对源端由宿主或启动方逐个传入实体键的子页；源端子页本来就从与宿主共享的状态读取（同一 Activity 级的共享 ViewModel、全局单例），且同一时刻只有一个实例时，目标照源端读共享状态，不强行改成入参。多实例子页仍按各自的入参承接。
- [源页面由点击回调经 ViewModel 副作用导航时，逐个导航出口在目标 onClick 落实际跳转与参数，不留只含注释的回调](lesson-32af50a1dfb0c1c254af.lesson.md)
  - 时机：界面实现与返修阶段，为页面中的卡片、列表项、空状态按钮编写点击处理与跨页跳转时
  - 情境：源 Fragment 的点击回调触发 ViewModel 副作用（如 OpenTripDetail(id)、OpenCreateTrip），再由副作用处理函数调 findNavController().navigate 并带 bundleOf 参数；目标页面自行用 router 或 NavPathStack 跳转。
- [经 router.pushUrl 进入的 @Entry 页在 aboutToAppear 用 router.getParams() 读取必填入参，不声明等待外部赋值的普通字段](lesson-0d7d6e7302f8c8c77c66.lesson.md)
  - 时机：页面实现阶段，编写由 router.pushUrl 打开、需要入参（如详情 id）的 @Entry 页面时；给页面补 @Entry 或登记路由时
  - 情境：源端 Fragment 经 Navigation Component 进入，nav_graph 声明必填 &lt;argument&gt;，Fragment 用 requireArguments()/navArgs 读取；目标页登记在 main_pages.json、以 @Entry 页面经 router.pushUrl({ url, params }) 打开。
  - 例外：目标页作为 NavDestination 经 NavPathStack 进入：从 NavPathStack 的参数取值；该 struct 是被父组件实例化的子组件：入参由父组件构造时传入；页面已用 UIContext 的 Router（this.getUIContext().getRouter().getParams()）在 aboutToAppear 取参：与 router.getParams() 等价，保留原写法，不改回全局 router 接口
- [路由参数以接收端契约为准：接收方不读取或写死的 extra 不透传，也不在目标页新增对它的消费](lesson-4a7c04b864ef635c87b6.lesson.md)
  - 时机：功能接线阶段，为跨页跳转构造目标页参数、决定哪些发起页状态要带过去时；为目标页新增入参消费或入页自动动作时
  - 情境：源发起页用 putExtra 传一个开关（如显隐标签），但接收 Activity 不读取该 extra，或创建 Fragment 时写死该参数；目标页参数类已用默认值与注释标明该字段由接收端固定。也包括多个调用方 putExtra 一个看似有含义的开关（如“显示一键登录弹窗”），接收 Activity 从不读取；目标页准备在 onReady 读取该参数并触发自动动作。
- [页面与路由分派表由不同任务生成时，推入名只取源端导航键或入口路由契约，装配后把全部推入名与分派表逐个对账](lesson-2f580f2503177e31ab22.lesson.md)
  - 时机：规格提取阶段写页面对接点的跳转目标时；页面转换阶段写 pushPathByName、replacePathByName 的目的地名时；壳页面装配路由分派表（pageMap、navDestination）以及并行页面晚到后的收口时
  - 情境：源端 Compose Navigation 以导航键（Route.Xxx、NavKey 子类一类）登记目的地，页面只暴露 navigateToXxx 回调，由入口文件（NavHost 或 Navigation3 的 entryProvider 一类）把回调接到具体导航键；目标中规格作者、页面转换者与壳页面写者分属不同任务，各自决定路由字符串，手头可能同时有导航键名、页面组件名（XxxPage）和先例页推入名几种说法。
- [页面路由参数的缺失哨兵值与有效性判定保持一致，错误态下隐藏依赖该参数的操作入口](lesson-c433adebb9d20f273b22.lesson.md)
  - 时机：页面转换阶段为目的地参数写默认值、有效性判定和无效路由错误态时
  - 情境：目标页从路由参数取 id，参数类有默认值；规格要求缺失 id 进入无效路由错误态、不渲染假数据；页面上有开始、编辑等依赖该 id 的按钮。
  - 例外：哨兵要取源端实体键永远取不到的值：「≤ 0 视为无效」只在源端的 id 恒为正整数时可用；源端 id 可能为 0（如列表下标）或负数、或本身是字符串时，改用参数缺省（undefined）或源端原有的缺失约定作哨兵，不把有效的 0 判成错误态。
