# 连续拖拽向 ViewModel 转发移动命令时传行的稳定 ID，由模型按当前列表重新定位，不传页面快照下标

## 何时使用

列表编辑实现阶段，设计拖拽排序等连续手势从页面向 ViewModel 转发移动命令的协议时

## 适用情境

源端 ItemTouchHelper.onMove 每次从被拖行与目标行的当前 adapter 位置取 from/to，ListManager.move 同步替换列表并返回新位置；目标页面持有 ViewModel 异步发布的列表快照，拖动中每个触摸移动都发一条命令，模型收到即改动实时列表；列表含父子分组等会随移动连带变位的结构。

## 例外与边界

- 页面与模型共用同一份同步更新的列表、上一条命令处理完才进入下一次触摸移动时，下标仍对应当前状态

## 原因

第一条命令已让模型移动后，页面快照尚未刷新，下一条命令仍按旧快照下标指向另一行，于是移走了不该动的行（如另一个子项），错误顺序在重开后保留；保留 move(from, to) 签名并不能保住源端“每次取实时位置”的语义。

## 做法

1. 命令携带被拖行与目标行的稳定 ID，模型处理时在当前列表里 findIndex 求出两端，任一端找不到或两端相同就忽略。
2. 移植 onMove 时先确认源端 from/to 来自哪份实时状态（absoluteAdapterPosition 加同步提交），目标协议保持同一语义。

## 可选检查

- 以父项、两子项、末行为初始数据，不等发布完成连续发两条拖拽命令（末行先后越过两个子项），确认两个子项仍在原父项下、重开后顺序一致

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 androidx.recyclerview:recyclerview 1.0.0、1.2.0、1.4.0（源码包，Google Maven；1.4.0 为最新正式版），另看本机缓存 1.1.0、1.2.1 的字节码；复核另看 1.1.0、1.2.1、1.3.0、1.3.1、1.3.2 源码包；平台资源、源码不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 2 步〕androidx.recyclerview 的 ItemTouchHelper 拖动时，每个 ACTION_MOVE 触摸事件、以及拖到边缘自动滚动时每滚动一帧，都会调 moveIfNecessary：RecyclerView 还有未完成的布局请求（isLayoutRequested() 为 true）时直接返回、不调 onMove；越过移动阈值并选出目标后，先取目标与被拖 ViewHolder 的位置（1.2.0 起用 getAbsoluteAdapterPosition()，1.1.0 及以前用 getAdapterPosition()），再调 Callback.onMove(recyclerView, viewHolder, target)，返回 true 时接着调 onMoved(recyclerView, viewHolder, fromPos, target, toPos, x, y)
- 〔适用情境 / 做法第 2 步〕ViewHolder.getAbsoluteAdapterPosition()（recyclerview 1.2.0 起；之前对应 getAdapterPosition()）返回的 adapter 位置把已经通知给 adapter、还没布局的更新也算进去，可能和 getLayoutPosition() 不同；项已被移除、ViewHolder 已回收，或调用 notifyDataSetChanged() 后到下次布局前，返回 NO_POSITION（-1）；adapter 是 ConcatAdapter 拼成的时，它返回的是在整个 RecyclerView adapter 里的位置（含排在前面的子 adapter 的项数），相对绑定这一项的子 adapter 的位置用 getBindingAdapterPosition()（也是 1.2.0 起）
- 〔例外与边界 / 做法第 2 步〕RecyclerView 收到 notifyItemMoved 等 adapter 更新时：应用没有另设 setHasFixedSize(true)（默认 false）时立刻 requestLayout，到下一次布局前 isLayoutRequested() 为 true；设了 hasFixedSize 且已 attach 时把更新投递到下一动画帧处理（1.0.0 到 1.3.2 的各正式版另要求系统 API 16 及以上，即 POST_UPDATES_ON_ANIMATION 为真；1.4.0 去掉了这个条件）
- 〔做法第 2 步〕ListAdapter / AsyncListDiffer.submitList：新列表与当前列表是同一个对象时不替换列表、不通知 adapter，但仍让还在后台计算、尚未提交的前一次差异作废（1.1.0 起另有 submitList(list, commitCallback) 重载，这种情况下当场执行 commitCallback）；当前列表为 null（首次提交）或新列表为 null 时当场替换并通知 adapter；其余情况在后台线程算 DiffUtil 差异，回到主线程后才替换 getCurrentList() 并派发更新，期间再次 submitList 会丢弃前一次还没完成的结果（除 commitCallback 重载外 1.0.0 与 1.4.0 相同）
- 〔适用情境 / 做法第 1 步〕ArkUI 拖拽排序 onMove(handler: Optional<OnMoveHandler>)（DynamicNode，API 12 起；OnMoveHandler = (from: number, to: number) => void）只在 ForEach、LazyForEach、Repeat 每次迭代都生成一个 ListItem 的 List 里生效（文档写 Grid 的 GridItem 自 API 26 起也支持，超出本机 SDK 的 API 23）；设了它就开启长按拖拽排序，拖拽离手后数据位置有变化才回调一次，上报数据源的起始和目标索引，要在回调里按这两个索引改数据源、且只改顺序，落位动画才正常；API 20 起的 onMove(handler, eventHandler: ItemDragEventHandler) 另可监听 onLongPress、onDragStart、onMoveThrough（跟手经过其他项时回调 from 和当前经过的 to）、onDrop
