# 源首屏在构造或 onCreate 同步完成时保持顺序与退出语义，确需 Promise 才接加载分支

ID：`lesson-d64be6c2c8895bee41f4` · 版本：2

[本主题](index.md)

## 何时使用

源页面先同步取设置再生成首屏内容，目标改为异步 initialize 或 load。页面在 aboutToAppear 调用后以已加载标志决定是否显示 LoadingProgress，且只处理成功，或进入时提前设置 initialized 导致失败无法重试。 源在自定义 View 构造器或 onCreate 同步取窗口、建状态、解码，目标 aboutToAppear 发起未等待的 async 并在 catch 只记日志，或用 ready 门控掩盖源没有的空白／输入封锁时也适用。

## 适用情境

用于首次进入的页面和模型。区分源要求同步完成或未捕获退出、目标确有异步依赖并允许等待和重试的两条路径。

## 例外与边界

- 现有加载链已经能在失败时进入可用的降级态或可重试错误态，且可重入的初始化不会重复提交成功结果时，沿用现有状态机。
- 源缺键的默认值继续作为缺键默认值。读取错误只有在业务允许默认设置替代时才走降级。
- 按规格要保留未捕获异常退出的路径使用同步失败传播；允许降级、重试或确有异步依赖时按该入口实际约定处理。已有同等首显顺序和异常终态时沿用。

## 原因

异步初始化可能拒绝，成功回调不会执行。把成功标志兼作进行中守卫且失败不释放它，会让加载指示一直显示，重试也进不去。 同步抛出沿生命周期调用栈传播；未等待的 async 将抛出变成 Promise 拒绝，只记日志的捕获会留下不能操作的首屏。

## 做法

1. 先顺着源 Activity.onCreate 或 View 构造器直到首次可交互点，列实际顺序、源错误的终态及依赖。同步且 SDK 有同语义同步入口时，在 aboutToAppear 按源顺序完成，移除仅为新引入的 Promise 而加的等待或丢输入条件；确有无法避免的异步依赖或可恢复读取时才走第 4–7 步。
2. 源先量几何再初始化并按几何解码时保留该顺序。已有同一窗口的 WindowStage 且要读主窗时用 API 9 起 getMainWindowSync()，已有图片资源需同步解码时用 API 12 起 ImageSource.createPixelMapSync(options?)；其他窗口或最低 API 不同按已持有的等效同步信息组织初始化。
3. 规格明确此初始化失败应使进程退出时，从抛出点一直核到 aboutToAppear，不新增只记日志的 catch、Promise.catch 或未等待的 async 包装。若目标索引语义原样不会抛出，在源等效失败条件同步抛出 Error，并避免全局观测拦截这条系统退出路径。
4. 找到界面加载门、initialize 的异步依赖和成功标志。页面区分 loading、ready、failed，模型区分进行中的初始化和已完成的结果，依赖和首屏初始化都成功后才标记完成。
5. 将打开存储、读配置及首屏初始化放进同一异常处理链。进行中复用同一 Promise 或拦住重复启动，失败时释放进行中守卫并将错误传回页面。若首次操作已部分生效，重试前清理该次未提交状态，或让首屏生成和提交按同一次初始化幂等。
6. 在 aboutToAppear 启动处接住 initialize 的拒绝结果。成功进 ready，失败结束转圈并显示错误与重试入口，重试调用同一加载入口。契约允许退回默认设置时，走带默认值的完整初始化，再进 ready。
7. 源的 SharedPreferences.getString 或 getInt 缺键默认值映射为实际读接口的缺键值。目标异步 Preferences.get(key, defaultValue) 成功返回缺键默认值和打开存储或读取异常走不同路径。

## 可选检查

- 让本次新增的异步依赖拒绝一次，确认加载提示退出，随后允许成功并核重试至可用，首屏初始化只提交一次。
- 设备上各走一次可进入首屏和约定的崩溃输入；退出分支核系统日志栈由初始化到 aboutToAppear 且进程真正退出。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-346f57800b71b616129f](../../../store/cases/case-346f57800b71b616129f/b573612df54be0308a691db3eee399600f935d463a3ef00b60d69b16d443f44c.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`b573612df54be0308a691db3eee399600f935d463a3ef00b60d69b16d443f44c`
- [case-bc452cbde49f74ef19a3](../../../store/cases/case-bc452cbde49f74ef19a3/356f44bb0d18710202e08df16ee23f96071833deedaa6a4599dce9af2f5d2086.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`356f44bb0d18710202e08df16ee23f96071833deedaa6a4599dce9af2f5d2086`
