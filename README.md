# 多应用迁移经验库

[从 memory/index.md 开始阅读](memory/index.md)

## 这个分支是什么（先读这段）

`memory/rebuild-serial-1208` 是一次**整库重建试验**，不是生产线。生产线仍然是 `main`。

- 库：**524 条经验、20 个主题**，从 940 张卡重建；revision `38ddf884a3ac38309570d90aa722401b9e75eed840688170095d51a2dc1ad08e`。
- 派生自 `main` 的 `8c0c22f1`，但**经验不是从 main 演进来的**，是拿当前的 knowledge skill 把整个库从卡重写了一遍，所以主题划分、经验 id 和正文都与 `main` 不同，两边不能逐条对照。
- 下面 README 其余各节讲的是 `main` 的生产线历史，对本分支的目录结构不完全适用：本分支的 `store/` 把卡放在 `cases/<sha>.json` 一层（`main` 是 `cases/case-<id>/<sha>.json`），`knowledge/` 下是扁平的 `lesson-<id>.json` 和 `rendered/lesson-<id>.md`（`main` 是 `lessons/` 和按主题分目录的 `rendered/`）。
- **影子评测没达到放行线**，照下面「迭代原则」的规定留作记录，不合入 `main`。

怎么建的、评测数、已知问题和未做完的一步，都在 [docs/rebuild-serial-1208.md](docs/rebuild-serial-1208.md)。

## 仓库分工（迁移记忆系统）

a2h 迁移记忆系统由四个仓库组成，三个代码仓在 fuxi-ailabs，经验库在 hxy450：

```
录制  fuxi-ailabs/a2h-migration-recordings
        │ 会话录制包
        ▼
制卡 + 召回  fuxi-ailabs/a2h-memory
  ├─ distill/                     制卡入口 ──卡/经验──▶ 经验库  hxy450/fixchain-memory
  ├─ migloop/                     只放制卡要用的 skills/ 和 inquiry 内核     │ 导出包（memory/ + manifest.json）
  └─ recall/ retrieval/ library/  召回 ◀──────────────────────────────────────┘
        │ 迁移时注入
        ▼
评测与迭代  fuxi-ailabs/a2h-replay-bench
  回放、设备评测、e2e 部署、结果账本、迭代 skill、经验候选清单
        │ 钉版本、晋级 ──▶ 写回 fixchain-memory 的 refs
```

| 仓库 | 管什么 |
|---|---|
| [fuxi-ailabs/a2h-memory](https://github.com/fuxi-ailabs/a2h-memory) | 制卡（`distill/`、最小 `migloop/`）和召回（`recall/`、`retrieval/`、`library/`）；两边只靠导出包格式对接 |
| [fuxi-ailabs/migloop](https://github.com/fuxi-ailabs/migloop) | migloop 全量：轨迹查看器、会话适配器、skill 源码、dist；a2h-memory 的 `migloop/` 从这里以 subtree 迁入 |
| [fuxi-ailabs/a2h-replay-bench](https://github.com/fuxi-ailabs/a2h-replay-bench) | 评测与迭代：回放、设备评测、e2e 部署、结果、`skills/a2h-memory-iteration`、`results/lesson-candidates.md` |
| [hxy450/fixchain-memory](https://github.com/hxy450/fixchain-memory) | 经验库本体：卡片、经验、各 revision；main 是生产线 |
| [fuxi-ailabs/a2h-migration-recordings](https://github.com/fuxi-ailabs/a2h-migration-recordings) | 每次迁移和返修的完整录制，只追加 |

整理过程和待办见 fixchain-memory `docs/memory-repos-plan.md`。

## 两层产物

- `memory/`：开发维护用的渐进披露目录，保留每条经验的来源段，可直接点击到 `store/` 中对应版本的卡片。从根索引按任务进入相关主题，不必全量加载。
- `store/`：正式情景卡、经验数据及格式需要的版本快照。经验通过 case、claim、revision 关联具体来源卡。

正式卡使用自包含的 `migloop-case/4`，保存模型总结、建议、归因图及必要身份与环境信息。迁移模型通常只阅读经验，证据卡用于按需复核；图的 UI 结合原始迁移转录重新生成，不把检查回执和展示缓存存成知识。

当前知识版本以 `store/HEAD.json` 为准；`memory/manifest.json` 记录对应 revision、文件校验和与来源绑定。[MEMORY.md](MEMORY.md) 保留为兼容入口。

## 用这个库跑迁移实验

一条命令起一组端到端迁移（无 memory / 有 memory 两种条件，建好目标工程、装好我们的 `.claude`、影子 git 记录和首写召回）在 [a2h-replay-bench](https://github.com/hxy450/a2h-replay-bench) 的 `e2e/`。bench 不保存经验库副本，只在 `memory-refs.json` 里按名字固定本库的 commit 与 revision，用到时取出该 commit 的 `memory/` 并核对 revision；经验库的更新都提交到本仓库。

## 更新与历史

每次迁移的调查任务收尾后统一归并，通过机械检查，再更新根目录的 `store/` 与带来源的 `memory/`，由调度器 commit 并 push 一次。推送失败保留本地提交，续跑只补推送，不重跑分析或强推远端。

只有部署给迁移 agent 时，才从同一 store 另行导出不带完整来源列表的精简阅读包；不拿部署包替换本仓库的 `memory/`。相对卡片链接按最终目录位置生成，仓库移动或克隆后仍可用。

两种阅读版均保留一行“来源支持：N 张卡 · M 次迁移 · K 个应用”。计数从当前绑定卡片自动计算：同卡的多个 claim 只算一张；迁移按记录的 server_session_id（本地记录可用 migration.id）去重；应用按 project 标识去重，不把同应用的多次迁移当成多个应用。缺失项标为未记录，不从子代理、材料池或分析会话推断。计数仅是历史样本覆盖，可辅助理解佐证强度，不是正确概率或成功复用次数；适用条件仍优先。开发版在计数之后继续保留全部来源链接。

旧版阅读包由 Git 历史保留，不按迁移复制多份。此前的 `runs/` 已退出当前 Git 树，本地的材料、稿件、报告与断点仍保留；原有提交没有改写。此次目录调整不改变卡片内容、经验语义或知识 revision。

当前生产线是 `main`（v1 目录结构，知识版本见 `store/HEAD.json`）。留出 app ColorLines 的独立评测库在 `memory/colorlines-holdout`，不并入 main。工作目录、转录、SQLite、模型日志、提案及本机调度信息不进入正式发布树。

### 迭代原则（2026-10-24 定）

- **main 是唯一的经验来源，按 v1 目录结构维护**：`memory/<领域>/<主题>/<id>.lesson.md`、各级 `index.md`、`manifest.json`，加 `store/` 里的卡和快照。
- **新经验在 main 上演进。** 每次迁移归并出的卡和经验直接合进 main 并推送（工作分支 `memory/<app>-<日期>` 只是归并的临时分支，合入后不再单独演进）。
- **评测拉分支。** 要评测某一版库时，从 main 的一个 commit 拉评测分支（`eval/<名字>-<日期>`），评测期间冻结；评测只能在这个分支上做，a2h-memory 的 `library/refs.json` 钉的是分支上的 commit 和 revision。结构变换（structure-v2 这类按检索轴重组的阅读包）也在评测分支上做，只变结构不动经验，注明派生自 main 的哪个 commit。
- **评测通过后用该分支发版，并回归合入 main。** 发版用评测分支上的 commit 打 `release/<名字>` 标签；分支上为评测或发版做的改动（结构、索引、修正）回归合入 main，让 main 始终包含已发版的全部内容。评测不通过的分支留作记录，不合入。
- **两边要比，必须同源。** 比较两种检索或两种结构时，两边必须派生自 main 的同一个 commit。10-24 的 lean-c3 评测用了 10-07 派生的 structure-v2（367 条），比基线用的 e613047f（521 条）少 6 条 gold 经验，结果无法与基线对照，就是这条的由来。
- **留出库单列。** `memory/colorlines-holdout` 等留出 app 的卡和经验不进 main，也不进任何评测或发版分支。

机械检查保证格式、引用及所画历史关系符合契约，不等于归因语义认证或泛化效果证明。评测应冻结一个 Git commit / memory revision，在未入库应用上对照。

## 2026-09-30：阅读减负与制卡模型来源

本次维护后的知识版本为 `01caa432ff663246c58f608b99f0f32bae12111a1f17d324962f708d0a58bd5d`，保留 **276 张卡、256 条经验**。没有重新调查或全库重新归并，也没有改变卡片的正文、归因图、修复判断或迁移环境信息。

### 模型来源

当前 276 张卡的制卡分析模型均有 `claude-opus-5-5` 记录。原先 51 张已有记录；其余 225 张依据分析会话及调查员转录的实际模型记录补齐，而非仅按启动命令推断。

`metadata.analysis` 表示制卡分析的模型、客户端与根会话；`metadata.migration` 及已有环境观察表示被调查迁移的信息。两者不混用，也不把缺失的迁移模型填成 Opus。补录只更新卡片来源元数据和相应版本绑定，不改变经验语义版本或状态。

本地批处理已使用 0.10.1 运行包：宿主从实际运行事件采集分析模型，封装时自动附入卡片，调查员无需填写。直接在其他宿主使用 skill 时需由宿主提供同样的运行上下文；没有观察到的信息不猜测。

[查看带模型来源的完整卡片](store/cases/case-6b781bb8b1a4eb80b808/24d878a8aaa32c3bdfd97e6c38e9535508127e0644d3461891a191099f6f7298.json)

### 阅读上的变化

- 部署阅读包不再显示来源列表；开发仓库的 `memory/` 保留完整来源及卡片链接。完整 case / claim / revision 绑定同时保存在 `store/` 和 `memory/manifest.json`。
- 精简两条长期累加案例的 `why`，保留机制与适用边界；标题、时机、情境、动作、例外和可选检查未改。
- 将 layout、navigation 下的 34 条经验按机制移入子主题，ID 与来源关系保留。索引仍使用原来的标题、时机和情境，不截断内容。
- 维护 skill 增加“同机制仅补来源，不重复追加案例”的正向示例，约束同时适用于 `why`、时机和情境。一个索引的直接入口超过 20 个时，导出给出非阻断提示，由维护者按语义判断如何细分，不按数量机械分桶。

| 示例 | 维护前字符数 | 0.10.1 部署版字符数（不含来源段） |
|---|---:|---:|
| [规格与源码冲突](memory/process/spec-handoff/lesson-7a065e8fe384b8c462cc.lesson.md) | 2,974 | 967 |
| [目标代码先例](memory/process/spec-handoff/lesson-e9c6e8ef1b29a6fe9c26.lesson.md) | 3,247 | 928 |
| [layout 父索引](memory/ui/layout/index.md) | 7,167 | 1,299 |
| [navigation 父索引](memory/ui/navigation/index.md) | 6,963 | 307 |

前两条的缩短包括移除部署包来源段与精简 `why`，不是只改 `why` 的收益，也不是当前带来源的开发版文件长度。父索引变短也不等于整个任务同比例节省：按文件选择模拟，只读 layout 的约束分支时，父子索引合计为 3,855 字符；约束、尺寸、滚动三支都读为 6,604；全部分支都读为 7,611，比原来多约 6%。navigation 只读参数分支为 3,090，全部分支为 7,293，比原来多约 5%。这些是字符测量，不是模型实际召回或质量评测。

### 校验与边界

逐张核对了 276 张卡的正文、图和迁移信息未丢失，所有经验来源仍可解析。仅因目录移动或正文改写而更新的经验按正常提案增加版本；未改写的经验不因来源元数据补录而失效。

本地 skill 回归 274 项通过、1 项跳过；批处理回归 65 项通过、1 项跳过。包来自干净提交 `27ced0f95005063fa9d610a39b7e1e80668c0d94`，归因内核与此前运行包一致。本次未修改 Server，未恢复批量模型分析。

后续展示修正：上一提交把仓库 `memory/` 也误导出成了部署版，现恢复来源段与可点击卡片链接。0.10.2 指令明确区分开发交付和部署导出，调度器每轮重新生成带来源的仓库视图；卡片、经验内容、ID、版本与知识 revision 均不因本次展示修正改变。

0.10.3 增加上述自动来源计数，部署版每条只多这一行，不恢复来源清单；未修改分类、卡片或经验正文，未增加模型必填项及评分机制。

[维护前的阅读入口](https://github.com/hxy450/fixchain-memory/blob/f6c57898066f8abd5c37e6a12d48815ae3509896/memory/index.md)

## 2026-10-01：触发目录小修与完整版本冻结

冻结标签：`memory-full-20261001`。知识 revision：`d7f8451f268e6beb805c73be4ccb6702c9de33203a3e214a37a1777d2a2af934`。完整保留 **276 张卡、256 条 active 经验**，不排除任何项目、不做应用留出；AntennaPod 的来源与相关经验均保留。因此，用这份库在 AntennaPod 上实验应解释为包含同应用历史经验的复用实验，而非严格的跨应用留出验证。本次没有运行迁移或恢复批量分析。

本轮只更新三条经验与五处目录介绍：

- [横向滚动容器交叉轴定高](memory/ui/layout/scrolling/lesson-2d7c6de68f604ae77caf.lesson.md)：由 sizing 移到 scrolling；保留 API 12 模拟器约 597vp 的观察、陷阱表依据和“已有设备测量值时以测量值为准”。how 留直接实现动作，全量 grep／设备必验要求改为有条件的局部可选检查。
- [点击时读取锚点坐标](memory/ui/interaction/lesson-963bf871aa4e910a8fc8.lesson.md)：由 layers 移到 interaction，正文与来源不变。
- [视觉修复依据](memory/ui/layout/lesson-8119d8bf0b58e4daac24.lesson.md)：情境 340 → 116 字符，why 541 → 161 字符；保留跨设备、渠道/运行状态、文档预览和 Canvas 内外尺寸一致的条件，动作、例外和来源未改。
- layers 保留运行时挂载、叠放与几何职责；interaction 介绍聚焦点击命中、手势、事件时坐标，不再把挂载位置作为入口。parameters 介绍以“跳转契约”开头，路径不改。

三条经验沿用 ID、正常版本 +1；其余 253 条经验不变，全部卡片文件及来源绑定未变。skill 0.10.4 增加按事前已知任务归类的原则、LazyRow 与点击锚点的正向示例，以及少量代表任务的选路检查；没有新增必填字段、查询工具或审核步骤。

人工目录走查以来源经验记录的真实任务情境为输入：横向标签行 → ui/layout/scrolling；点击触发动效/气泡 → ui/interaction；点击接页面跳转 → ui/navigation/parameters。检查的是目录介绍与链接是否提供自然入口，并非独立模型召回率评测。278 项 skill 回归通过，1 项跳过。

维护源码已发布到 [migloop 的工作分支](https://github.com/hxy450/migloop/tree/feat/memory-reading-ergonomics)，冻结源码提交为 `97e9c211b8eee754a34cde926901c60ebba94911`；本地包来自干净源码，Server 未改。开发版保留完整来源；从本标签对应 store 用 0.10.4 的默认 export 可重建带计数、不带来源清单的完整部署包。该部署包 `manifest.json` 的 SHA-256 为 `4561e7f307226ce858b1b2265a1e3b8389f229f00a3c8de17c34a86d7b63725c`。冻结后不自动跟随后续批次更新。
