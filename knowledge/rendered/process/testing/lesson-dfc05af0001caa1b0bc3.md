# 用替身自测依赖目标平台行为的代码时，替身不预设待验证的行为成立；无法真实执行就把依赖项登记为未验证

## 何时使用

生成或验证阶段，为数据库封装、原生 XML 解析等依赖目标平台运行时行为的代码写自测或单测、选择替身与夹具时

## 适用情境

生成环境不能在设备上运行目标 API：自测用 node:sqlite 等单连接库代替 RdbStore（getRdbStore、querySql、createTransaction），或用手写 token 事件代替 XmlPullParser 并让 getNamespace 直接返回期望 URI；回执准备写成 PASS。

## 原因

替身按实现者的假设返回时，测试只证明代码与假设一致：单连接替身让连接级 PRAGMA 看似对全库生效，mock 的 getNamespace 让命名空间判定看似可靠；平台行为不同造成的缺陷要到设备上才暴露。

## 做法

1. 替身按平台已知结构建：RdbStore 的读查询、写执行与事务各用独立连接；解析器自测至少取一份真实输入（如源码订阅地址的原始 feed 字节，根元素并列多个 xmlns）交给目标原生解析器。
2. 做不到真实执行时，把依赖平台行为的字段与路径（如分类、封面 URL、时长、外键级联）逐项写成交给设备验收的待验项，不以“native not executed”一类附注后标 PASS。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 不涉及安卓；SQLite 行为按 sqlite.org 官方文档（2026-11-29 取）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕relationalStore 的关系型数据库常驻 4 个读连接和 1 个写连接：读连接会动态扩充，没有空闲读连接时新建读连接执行读操作；写连接不扩充，没有空闲写连接时等它释放再写；同一时间只支持一个写操作
- 〔原因 / 做法第 1 步〕RdbStore.createTransaction(options?: TransactionOptions): Promise<Transaction>（API 14 起，从 @kit.ArkData 导入 relationalStore）创建一个事务对象并开始事务，声明注释为「create a transaction instance and begin」；不同事务对象之间的操作相互隔离，一个 store 最多同时存在 4 个事务对象，超过返回 14800015；用事务对象做的增删改不会触发 on('dataChange') 通知
- 〔原因 / 做法第 1 步〕relationalStore 同一时刻只支持一个写事务：事务对象以 IMMEDIATE 或 EXCLUSIVE 创建，或 DEFERRED 事务升级成写事务之后，RdbStore 自己的写操作也返回 14800024（SQLite: The database file is locked）；已有写事务未释放时，创建 IMMEDIATE 或 EXCLUSIVE 事务返回 14800024，DEFERRED 事务可能在首次写操作时返回 14800024
- 〔原因〕SQLite 的外键约束在连接上没设 PRAGMA foreign_keys 时默认关闭（这是 SQLite 3.6.19 起的默认；编译时用 SQLITE_DEFAULT_FOREIGN_KEYS 宏可以设为默认打开，文档也说将来的版本可能改默认值），要在每条数据库连接上分别打开；不带值的 PRAGMA foreign_keys 返回执行它的这条连接当前是 0 还是 1（返回空表示这版 SQLite 不支持外键）
- 〔原因〕设备上，RdbStore 打开后用 executeSql 执行 PRAGMA foreign_keys=ON，再用 querySql 读 PRAGMA foreign_keys，读到的不是 1；读回放在执行 PRAGMA 的同一条写连接上时打开库通过，而在 createTransaction 返回、没有执行过 PRAGMA foreign_keys=ON 的事务里读 PRAGMA foreign_keys，读到的也不是 1
- 〔原因 / 做法第 1 步〕文档 getNamespace 示例（ignoreNameSpace 为 false）里，根元素只声明了一个前缀 xmlns:h，带前缀的子元素 h:title 在 START_TAG、END_TAG 上 getNamespace() 返回绑定的 URI，没有命名空间的元素返回空串；示例没有覆盖默认命名空间（xmlns="…"）的元素，也没有覆盖同一元素并列声明多个 xmlns 前缀的情形
- 〔做法第 1 步〕设备上，ignoreNameSpace 为 false、按 getNamespace() 是否等于 iTunes 命名空间 URI 取字段时，根元素并列声明 atom、media、itunes 三个 xmlns 前缀（且含完整 itunes:image）的公开 RSS 里，itunes:image、itunes:duration、itunes:category 都取不到（分类为空、封面 URL和单集时长缺失）；同一批 feed 在 ignoreNameSpace 为 true、按元素名里的前缀查元素及祖先的 xmlns / xmlns:prefix 属性得到 URI 时，三项都取得到。卡里没有直接打印 getNamespace() 的返回值，「相邻的 xmlns 声明被跳过」是据前后对比和原生源码片段推断的
