# 多个控件各收 MotionEvent 首下末起时，按接收控件追踪指针并保留 Move 索引

ID：`lesson-7484db2c1175fcc34c3b` · 版本：2

[本主题](index.md)

## 何时使用

源 onTouch 只处理 ACTION_DOWN/UP，可能另用无索引 getX()/getY() 处理 MOVE。源可能有多个兄弟 View 各自监听。目标用全屏 touches.length 判断每个控件起止，或对任何 Down/Up 都提交或用 changedTouches[0] 处理全部 Move。

## 适用情境

用于按住后释放的按钮、同一 View 的拖动及分指父容器下并行手势。将每个源接收者的指针集合和目标逐指事件对应。

## 例外与边界

- 源显式消费 ACTION_POINTER_DOWN/UP、getActionIndex、指针 ID 或多指动作时迁原参与者与重绑定语义。源未启用分指且首命中控件持有整个动作序列时，沿该接收者的全量集合。已等效实现可沿用。

## 原因

Android ACTION_DOWN/UP 的首末相对于接收者的指针流。兄弟控件可同时各自收到首指，而 ArkUI touches 是屏幕集合。拿全屏计数当单个控件计数会漏按和卡住释放。

## 做法

1. 从源 getAction 或 getActionMasked 的分支与父级实际 splitMotionEvents 判定接收范围。兄弟控件分指时各自维护触点集合；源单个接收者独占全部触点时以该接收者的整组指针为范围。
2. Down/Up 先确认 changedTouches 有点，按本控件的 TouchObject.id 更新集合，Down 加入前为空才通知按下，Up 只有删除已跟踪的 id 后集合变空才通知抬起。只有独占且确认 touches 包含离屏点时才可用 Down/Up 的 touches.length > 1 跳过附加指针，Up 已移除离屏点时用剩余其他点是否为零。
3. Move 从 touches 取当前接收者的活动点。在数组和源索引零顺序已一致时直接取索引零，否则在该接收者的 id 集中按源实际接触顺序取当前指。首指离开后选源当前索引零，源跟踪稳定 id 时按同一 id 取点。
4. 各分支先核数组再读坐标。Cancel 清除本控件集合并解除视觉按压；源 Cancel 需要变化点时从 changedTouches 取，本来没有 Cancel 提交的分支只终止桥接跟踪和瞬态按压。

## 可选检查

- 分别按住 A 再点 B、同一控件加第二指、首指和附加指先后抬起、取消和单指四向滑动，核每个控件各一次起止且 Move 不跨指跳变。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-5dd1cce25ce328a9352f](../../../store/cases/case-5dd1cce25ce328a9352f/cd7b72296b4c73a29eba4174adccb9f1eaad3488cd3242a66675dcbc94084d05.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cd7b72296b4c73a29eba4174adccb9f1eaad3488cd3242a66675dcbc94084d05`
- [case-e96028e4cc29cd5bd8eb](../../../store/cases/case-e96028e4cc29cd5bd8eb/a6dfa41af73e17811b8b35c77be42f8c949e7dd3e2e7340219768eba11624ca0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a6dfa41af73e17811b8b35c77be42f8c949e7dd3e2e7340219768eba11624ca0`
