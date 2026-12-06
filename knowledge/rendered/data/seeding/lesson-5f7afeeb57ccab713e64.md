# 源端存储由后端新建并自带默认记录（默认分组、默认配置、内置类型）时，目标自建存储在启动路径幂等补建这些记录；不补建的，读缺记录的回退值取源端默认

## 何时使用

规格提取与数据库打开入口实现阶段，用自建表结构替代源端后端创建的存储、确定新建存储的初始化内容时；为配置读取写“缺少存储记录”的回退分支时；页面消费默认分组、第一个类型或默认配置时

## 适用情境

源码只在调用侧假设默认记录存在（id 为 1 的默认分组、getLegacy(1)/first() 的非空断言、“always available”注释、测试夹具按名称取内置类型），创建它们的代码在后端里；目标用 relationalStore DDL 重建存储，新增、选择、空态判定与配置读取依赖这些记录。

## 例外与边界

- 源端默认数据由应用自己的建库回调或首启标记写入、种子代码在源码树里时，按源端播种时机与内容迁移

## 原因

只抄 DDL 得到的是空库：后端新建时写入的默认记录没人创建，依赖它们的页面在新装上报错或各自合成默认值；配置不预建时读取总走回退分支，回退值另拟一组时，源端默认开启的行为在常规路径上就是关的。

## 做法

1. 规格把后端新建存储时写入的默认记录逐条写成初始化契约（主键、名称、配置与内置类型的完整字段，取自后端上游源码），实现放在数据库打开后的启动路径，按主键或名称是否存在幂等补建，保留已有数据；这段补建只在存储新建、或它从没执行过时运行一次（用库版本或配置标记记住已执行）。用户之后删掉的可删记录（如内置类型）不补回，与源端后端只在新建存储时写入默认记录一致。
2. 配置记录不预建时，读取缺记录的回退分支是常规路径：回退值等同源端默认预设，逐项取源端配置模型声明的缺省（如 jsonBoolean(..., defaultValue = …)），与目标工程已有的配置模型缺省保持一致。
3. 消费方发现所依赖的默认记录不在初始化契约里时，登记规格缺口或补到启动路径，不在消费方抛错或各自合成默认值。

## 可选检查

- 清空数据新装后，不先手动建分组或类型，直接走一次依赖默认记录的主操作（新增并保存、复习一张带音频的卡）

来源支持：3 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（android.database.sqlite.SQLiteOpenHelper）；依赖库 io.github.david-allison:anki-android-backend 0.1.68-anki26.05（源码包 BuildConfig 记上游 Anki 26.05，提交 e64c6b1a），上游 ankitects/anki 标签 26.05 的 rslib、proto、ftl。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔例外与边界〕安卓 SQLiteOpenHelper 构造时不建库也不打开库；第一次调 getWritableDatabase 或 getReadableDatabase 时才打开（总带 CREATE_IF_NECESSARY，文件不存在就新建；name 为 null 时建内存库，内存库每次打开都是空库），先调 onConfigure，库的 user_version 和构造时给的版本不同时在一个事务里处理：user_version 为 0 调 onCreate，比目标版本低调 onUpgrade、比它高调 onDowngrade，随后把 user_version 设成目标版本并提交；最后调 onOpen。打开成功的库对象被缓存，再调这两个方法直接返回它、不走这些回调；调过 close 或库对象已被关闭时，下一次取才重新打开，并重新走 onConfigure、版本检查和 onOpen。user_version 已等于目标版本的库再打开时不调 onCreate；用带 minimumSupportedVersion 的构造函数、库版本大于 0 且小于它时，先删库再按新库走 onCreate。
- 〔原因 / 做法第 1 步〕源端依赖 anki-android-backend 0.1.68-anki26.05（上游 Anki 26.05）时，后端打开集合文件发现库里没有 col 表就按新集合处理：在同一个排他事务里建表，写入一组初始配置（activeDecks 为 [1]、curDeck 为 1、collapseTime 为 1200、nextPos 为 1、schedVer 为 2、sched2021 为 true 等），写入 id 为 1 的默认牌组预设、id 为 1 的默认牌组（普通牌组，用预设 1，mtime 为 0）和 6 个内置笔记类型（依次为 Basic、Basic (and reversed card)、Basic (optional reversed card)、Basic (type in the answer)、Cloze、Image Occlusion），并把第一个（Basic）设为当前笔记类型（配置项 curModel）；已有 col 表的集合打开时不会补建这些记录（只有检查数据库时一个笔记类型都没有才补一个 Basic）。默认牌组、默认预设和内置笔记类型的名称按建库时后端的界面语言本地化，上面是英文界面下的名称（默认牌组和默认预设都叫 Default）。
- 〔做法第 1 步〕源端依赖 anki-android-backend 0.1.68-anki26.05（上游 Anki 26.05）时，内置笔记类型没有固定 id：加入时按当前毫秒时间戳分配（和已有 id 相同时取最大 id + 1），笔记类型配置里的 original_stock_kind 记着它是哪一种内置类型，名称随建库语言本地化；默认牌组固定是 id 1，删除它时后端删掉其中的卡片（连同因此没有卡片的笔记）并把名称恢复成当前界面语言的默认名，这条记录不删（它的子牌组照常删除）；用户删掉的内置笔记类型后端不会补回，只有检查数据库时一个笔记类型都没有才补一个 Basic。
- 〔做法第 1 步〕relationalStore 的插入可带冲突处理：RdbStore.insert(table: string, values: ValuesBucket, conflict: ConflictResolution): Promise<number>（API 10 起），事务对象的 Transaction.insert(table, values, conflict?)（API 14 起，不传为 ON_CONFLICT_NONE）；relationalStore.ConflictResolution.ON_CONFLICT_IGNORE 在违反约束时跳过这一行、库里已有的那行保持不变；ON_CONFLICT_REPLACE 先删掉造成约束冲突的已有行再插入，已有行的数据被新值整体替换；其余取值为 ON_CONFLICT_NONE、ON_CONFLICT_ROLLBACK、ON_CONFLICT_ABORT、ON_CONFLICT_FAIL。
- 〔做法第 1 步〕relationalStore 新建的数据库版本为 0（PRAGMA user_version 读到 0）；RdbStore.version（API 10 起，可读写的 number）设置和读取数据库版本，写入值为正整数，读写它都会占用数据库连接；开发指南的做法是在 createTransaction 得到的事务里用 execute('PRAGMA user_version') 读版本，按版本执行建表或升级 SQL，同一事务提交。
- 〔做法第 2 步〕源端依赖 anki-android-backend 0.1.68-anki26.05（上游 Anki 26.05）时，牌组预设缺记录时各处回退不同：后端的 GetDeckConfig、GetDeckConfigLegacy 服务取不到这个 id 时先回退到预设 1，预设 1 也没有才用内置缺省；计算各按钮的下一状态（GetSchedulingStates）和评分（answerCard）时取牌组预设缺记录，则直接用内置缺省、不经预设 1；建出卡队列和算牌组列表的待学数时取不到这个牌组的预设，则它不设每日上限（新卡、复习都按 9999）、不埋藏兄弟卡，也不经预设 1。内置缺省（也是新集合预设 1 的初值）为：学习步 1、10 分钟，重学步 10 分钟，每日新卡 20、复习 200，自动播放开（disable_autoplay 为 false，旧 JSON 形式 autoplay 为 true），重播答案面音频时连同问题面音频一起播（skip_question_when_replaying_answer 为 false，旧 JSON 的 replayq 为 true），不显示计时器（timer 为 0），作答用时上限 60 秒（maxTaken 为 60），等待音频播完（wait_for_audio 为 true）；用户改过预设 1 时，走预设 1 那条路径取到的是改过的值。
