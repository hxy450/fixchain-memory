# 列表条目以新对象替换或整表重建时，ForEach/Repeat 键要包含会变且需要显示的字段；要稳定键就改为可观察实例原位更新

## 何时使用

功能实现与页面接线阶段，为可编辑或会重新拉取的列表选定条目更新方式与 ForEach 键时；为消除重建抖动而稳定 ForEach/Repeat 的键时

## 适用情境

列表条目编辑（如改名）后以保留 id 的新对象替换，或操作成功后重新请求列表并整表 setList（id 不变、计数等字段变化）；ArkUI 用 ForEach 渲染，并把条目字段作为子组件的 @Param 传入；源端是 Compose 不设 key 的 forEach 加不可变 copy，或 RecyclerView 整表刷新。也包括分页或 Swiper 的页模型是普通 interface，键原先拼入请求状态与数据导致每次加载都销毁重建（抖动），修复者准备把键缩成只含页标识。也包括 RecyclerView 的 remove+add+notifyItemChanged 被迁成 arr[pos] = 新实例、splice 或整表赋值，行内显示取自条目可变字段（下载态、播放态），注释以“@Trace 字段级刷新”代替键检查。也包括源端 removeAllViews 后逐项 inflate 的结果区改成嵌套 ForEach，键只用显示内容拼接（内容可能完全相同，如多个全零数据块），条目是普通 class，每次计算整体重建。也包括源端 DiffUtil 的 areContentsTheSame 或 equals 忽略一部分字段（收藏、备注、下次日期等），点击和长按回调经 getItem(position) 取当前对象，目标用只含 id 的键复用行对象、只在相等判断为假时写入新数据。

## 例外与边界

- 更新方式是对 @ObservedV2 条目的 @Trace 字段原地赋值，子组件绑定的仍是同一对象，此时可保留只含 id 的键；已有代码是这种写法时，不为套用本条把原位写入改成不可变替换，也不删掉原位 @Trace 写法而不在键里补可变字段
- 行组件里有自己的 @Local 状态（展开、输入中的文字、动画进度）或重建会抖动时，不把高频变化的字段并入键：用 ForEach 时，键一变整行按新组件重建，这些行内状态回到初值；用 Repeat 时，全量模式下同一次更新里有被删的键，新键就按先进后出接手被删键的旧节点（不新建，只更新 item 和 index），这些行内状态不重新初始化、留着那个旧节点上的值（可能是别的行留下的），没有可接手的旧节点时才新建、回到初值，懒加载模式默认也从空闲节点缓存池取旧节点复用、同样留着旧值；这类列表改用做法第 4 步的原位更新

## 原因

ForEach 键值不变时复用已有子组件、不再执行条目构建，子组件拿不到替换后的新对象，界面停在旧值；Compose 不设 key 的 forEach 与 RecyclerView 整表刷新每次都拿到新值，所以源端没有这个问题。来源两例：改名后反馈与持久化都已更新，卡片仍显示旧名，只含 id 的键由早期页面写入、重建时被沿用，写码者读到的状态参考只讲“替换实例会触发刷新”；另一应用里弹层列表的键只含下标、id 与类型标志，写者认为“整表重载”即会重渲染，添加成功后计数停在旧值，而它读到的陷阱清单已写明同 id 新值重建时键须含可变字段。另一应用为消除翻页抖动把键缩成只含查询键，页模型仍是普通对象、异步结果以新对象替换，已创建的页节点再也收不到数据，各视图都显示为空；改成 @ObservedV2/@Trace 并原位更新才显示，后来又被改回不可变替换而再次无数据。@Trace 只追踪同一实例上的属性写入，不能代替键变化。只由显示内容拼出的键在内容重复时互相冲突，ForEach 只渲染其中一个；整体重建时内容相同的旧行又会被复用。同键复用时，条目生成函数里的事件闭包（onClick 等）捕获的行对象同样停在旧实例：整表重建为新对象后，闭包里按对象身份 indexOf 当前数组得 -1。键只含下标与分类属性、不含条目身份时，显示子集随宽度或方向变化会复用错位的子节点。 源端相等判断忽略某些字段只表示画面不重绑，getItem 返回的仍是新对象；目标拿它决定要不要换数据，点击与长按就读到旧值，还可能随保存写回。

## 做法

1. 先定更新方式：替换对象或整表重建就把会变且显示的字段并入键，如 `${item.id}:${item.name}:${item.count}`；改为给 @Trace 字段原地赋值则可保留 id 键。原位更新无条件把新条目的全部字段写进旧实例，含不显示、只被点击或长按读取的字段；源端的 equals、areContentsTheSame 只用来决定播不播变化动画。用 Repeat 时键变化不一定新建节点：全量模式下同一次更新里有被删的键时，新键按先进后出复用这些被删键的旧节点并换上新 item，没有可复用的才新建；懒加载模式默认从空闲节点缓存池取节点复用（API 18 起可用 VirtualScrollOptions 的 reusable: false 关掉）。不论哪种模式，each 里交给 @Builder 的都要是完整 RepeatItem；按值传 ri.item 时，被复用的节点换了键也不刷新。
2. 写键前列出条目内所有展示字段，并查源端的刷新方式（替换对象、重新请求后 setList），不把“整表重载”当作会重渲染的依据；嵌套 ForEach 时，外层条目的展示字段包括内层子项显示的可变字段（子项名称、图标、计数）：外层项按旧键复用时不再执行该项构建，内层 ForEach 拿不到新数组，内层键含该字段也不起作用。
3. 对每个修改动作核一遍：动作 → 数组元素是否换成新对象 → ForEach 键是否变化 → 子组件 @Param 与条目事件闭包（onClick 等）捕获的是哪个对象，确认新值能到达条目界面；闭包里要定位当前行时，按行内唯一字段在当前数组里 findIndex，不用对象身份 indexOf，也不用生成时的 index；键至少包含条目身份（id、资源 id 或命令标识），不只用下标加分类属性；页面交付自检对每个 ForEach 都做这一核对。
4. 为消除抖动稳定键时，同步把条目或页模型改为 @ObservedV2 类、需要显示的字段标 @Trace 并原位赋值，@Builder 与子组件 @Param 链传可观察实例或完整 RepeatItem；在测试断言或注释中写明该实例禁止整体替换。
5. 键要随新实例变化时也可追加实例分量（如按 WeakMap 记录的实例序号）：新实例得到新键而重建该行，同实例 @Trace 原地变更时键不变；接线时把数组元素替换写成新实例的同时核对该列表的键。
6. 条目内容可能重复时，键包含本次结果中的位置标识（如分组号加序号），再按需加内容字段；结果每次整体重建且条目是普通 class 时，给每次计算分配代次前缀写入键，确保旧行不被复用。

## 可选检查

- 行内状态（如下载完成后的按钮）在设备上不刷新时，检索写入新对象而键不含实例分量的列表

来源支持：19 张卡 · 16 次迁移 · 16 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 androidx.recyclerview:recyclerview 1.0.0、1.4.0（源码包）及官方参考文档；框架源码出处的旧条目沿用此前按 android-36.1 源码的核实、本次未重核。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕ForEach 非首次渲染时检查新生成的键值在上次渲染中是否存在：不存在就创建新组件，存在就不创建新组件、直接渲染该键值对应的已有组件（不重新执行条目生成函数）；键值变化时框架视为该数组元素已被替换，按新键值新建组件
- 〔原因 / 做法第 1、3 步〕替换数组项后新项生成的键值没变时，ForEach 不把数据更新同步给子组件，子组件仍绑定旧数组项，之后对新数组项的修改也不刷新这个子组件；文档因此不建议对象数组用内容相同的新项替换旧项
- 〔做法第 1、3 步〕条目生成函数 itemGenerator 声明了 index 参数而 keyGenerator 没有声明 index 时，框架在 keyGenerator 的返回值后拼接 index 作为最终键值
- 〔做法第 3、6 步〕ForEach 不传 keyGenerator 时默认键值为 index + '__' + JSON.stringify(item)；JSON.stringify 序列化失败的数据（如含 bigint）会让应用 jscrash 退出
- 〔做法第 3 步〕ForEach 键值含 index 时，向数组中间插入一项会让该项及其后所有项重新创建组件；键值只用 index 时插入后旧键都还在，组件被按位置复用，界面显示错位（渲染结果非预期）
- 〔做法第 6 步〕ForEach 出现重复键值时框架发出运行时警告，UI 更新时框架可能无法正常工作；基本类型数组用数据项本身作键值时必须保证数据项不重复
- 〔例外与边界 / 做法第 4 步〕Repeat 根据键值是否变化判断数据项是否更新：.key() 缺省时生成新的随机键值，遇到重复键会在已有键值基础上递归生成新键；全量加载模式下更新前后键值相同时，即使数据改变页面也不刷新，新数组里找到相同键值的直接沿用对应子组件节点、只更新 index
- 〔做法第 1 步〕Repeat 全量加载模式（不调 .virtualScroll()）下数组变化时：先把新数组里没有的旧键记入 deletedKeys；再按新数组的键逐个处理——旧数组里有相同键的，直接用对应的子组件节点、只更新 index；没有相同键而 deletedKeys 非空时，按先进后出取一个被删键的节点，更新它的 item 和 index（复用旧节点，不新建）；deletedKeys 为空才新建节点；遍历完仍留在 deletedKeys 里的节点销毁
- 〔做法第 1 步〕Repeat 懒加载模式（调了 .virtualScroll()）下，滑动或数组变化时离开显示区和预加载区的子组件节点进入空闲节点缓存池，要生成新组件时先从池里取节点复用并更新 item 和 index（API 18 起可用 VirtualScrollOptions 的 reusable 关掉复用）；节点更新一节写明数据更新时按当前索引处节点的 item 是否变化判断要不要刷新，只改键值、不改 item 不触发刷新（同一文档懒加载模式的说明里另写「键值变化或数据变化均会触发页面刷新」）；Repeat 节点复用时不触发 aboutToRecycle、aboutToReuse
- 〔做法第 1 步〕Repeat 与 @Builder 混用时，只传 RepeatItem.item 或 RepeatItem.index，参数值改变不会引起 @Builder 内 UI 刷新；要把 RepeatItem 整体传参，或（API 20 起）用 UIUtils.makeBinding(() => ri.item) 包成 Binding<T> 传入、在 @Builder 内读 .value；文档的使用限制对 Repeat 与自定义组件混用同样要求整体传 RepeatItem，组件才能监听到数据变化
- 〔做法第 1 步〕Repeat 的声明（组件声明文件里的全局类型，不用 import，均 API 12 起）：interface RepeatItem<T> { item: T; index: number }；each(itemGenerator: (repeatItem: RepeatItem<T>) => void)；key(keyGenerator: (item: T, index: number) => string)；virtualScroll(virtualScrollOptions?: VirtualScrollOptions)；文档示例里接收整个 RepeatItem 的 @Builder 参数类型写 RepeatItem<number>
- 〔做法第 1 步〕Repeat 全量加载模式下 each 把 ri.item 与 ri.index 按值传给 @Builder、数组整体换成另一组键（进入另一个目录）时，设备上列表行数与新数组一致，但各行显示的是被复用节点上的旧条目；某项键不变而数据变化（覆盖同名文件、大小变了）时，该行显示的仍是旧值
- 〔例外与边界 / 做法第 1、4 步〕@ObservedV2 类中被 @Trace 装饰的属性值变化时，触发绑定该属性的 UI 组件刷新；未被 @Trace 装饰的属性用在 UI 中无法感知变化，也无法触发刷新
- 〔做法第 4 步〕@Param 由父到子单向同步，不允许在组件内部直接修改；类对象等复杂类型的 @Param 接受数据源的引用，组件内改对象属性会同步到数据源
- 〔原因 / 做法第 1 步〕ForEach 键只含 id、改名后以保留 id 的新对象替换数组项时，设备上反馈已显示新名，卡片仍显示旧名
- 〔原因 / 做法第 4 步〕Swiper 的页模型是普通对象（不是 @ObservedV2 类）、ForEach 键只含页标识、异步结果以新的页对象替换数组项时，真机上各页都显示为空；同样条件下用 Repeat、把 RepeatItem.item 解包后按值传给子组件时，真机上同样为空；页模型是 @ObservedV2 类、显示的字段 @Trace、异步结果在同一页对象上原位赋值时，真机上数据正常显示；键只含页标识时，即使页模型是 @ObservedV2 类，页对象以新对象整体替换时真机上也没有数据
- 〔原因 / 做法第 3 步〕整表重建为新对象后，同键复用的行里 onClick 闭包捕获的仍是旧行对象，按对象身份 indexOf 当前数组得 -1，再取该下标元素的字段时设备上 TypeError 闪退
- 〔适用情境 / 做法第 5 步〕行键只含 id 和选中位、下载完成时整体换入同 id 新实例时，设备复查中行按钮仍停在下载前的状态
- 〔原因 / 做法第 2 步〕嵌套 ForEach 的外层键只含分组 id、展开态和条数，改名后整表换成新对象时，设备上改名成功提示已出现、首页分组卡片里仍显示旧名（内层子项行的键含名称也一样），切换筛选让列表重建后才显示新名；外层键含分组名和各子项的名称、图标时，不切换筛选就显示新名
- 〔适用情境 / 原因〕RecyclerView 的 ListAdapter.submitList 传入与当前不同的 List 实例时，差分算完后当前列表整体换成新列表，getItem(position) 取到的是新列表里的对象；areContentsTheSame 返回 true 只是这次差分不为这一行发内容变更通知，在它因别的原因重新绑定之前，绑定时由闭包捕获的仍是旧对象；传入的就是当前这个 List 实例时直接忽略（recyclerview 1.0.0 与 1.4.0 相同）。官方文档把 areContentsTheSame 定义为判断两项数据是否相同、口径可随界面需要调整，配 RecyclerView.Adapter 时应返回两项的视觉呈现是否相同
- 〔原因 / 做法第 3、6 步〕常驻子组件里用 ForEach 渲染内容块、键只返回 index，父组件把整段内容换成另一份（摘要换成全文或错误信息）传给它时，设备上相同位置仍显示旧块，只有超出旧块数的新块被追加：新块多于旧块时新旧内容拼在一起，新块数不多于旧块数时界面仍只有旧内容
- 〔例外与边界 / 做法第 4 步〕条目类为 @ObservedV2、数量字段 @Trace 并在同一实例上原位写入时，设备上行内数量随增减变化
- 〔做法第 3 步〕安卓 ListActivity 的 onListItemClick(l, v, position, id) 由 ListView 的条目点击回调转来：position 是被点视图在列表里的位置（ListView 加了 header 时 header 也计入位置），id 是适配器给这一项的行 id（加了 header、footer 时经 HeaderViewListAdapter 包装，数据行取原适配器的 getItemId，header、footer 行为 -1）；子类要取被点行的数据时，文档给的写法是 getListView().getItemAtPosition(position)，它按位置向适配器取当前数据里的那一项（有 header 时经 HeaderViewListAdapter 扣掉 header 数；位置落在 header、footer 上时返回 addHeaderView、addFooterView 时给的 data），不依赖对象身份；触摸点击执行时数据集已变而列表还没重新布局、该位置的适配器 isEnabled 为 false、点击排队之后列表所在窗口重新附着过，或这一行的视图已不在屏上时，这次点击被丢弃、不回调；列表设成 CHOICE_MODE_MULTIPLE_MODAL 且多选 ActionMode 进行中时，点击只切换这一行的勾选并回调 MultiChoiceModeListener.onItemCheckedStateChanged，不回调 onListItemClick（CHOICE_MODE_SINGLE、CHOICE_MODE_MULTIPLE 下点击先切换勾选，照样回调 onListItemClick）
