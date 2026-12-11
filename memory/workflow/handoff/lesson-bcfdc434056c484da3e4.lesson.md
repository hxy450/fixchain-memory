# 目标仍是模板、预览或响应回显时，以实际落盘和源业务分支验收页面

ID：`lesson-bcfdc434056c484da3e4` · 版本：2

[本主题](index.md)

## 何时使用

计划已有源页面、入口和区块，目标写入无回执，或读回仍是默认首屏、重复模板、仅标题和固定样例。增量子页沿用详情预览、整段 JSON 回显、猜测端点或缺少模式行为时也适用。

## 适用情境

用于逐页实施并验收实际启动及路由页，核对页面的数据边界、列表层级、从 ViewModel 或服务取数的条件以及用户操作。

## 例外与边界

- 批准的预览、演示数据或暂缓页面按批准范围留在各自用途，未完成业务继续列出缺口。
- 源确实是静态页时保留实际静态内容。已真正写入且入口、分支和数据与源契约等效的页面沿用。

## 原因

工具调用文本不会落盘。文件数、构建成功和真实请求都无法说明业务分支已接通，用户仍可能看到模板、拿不到完整列表或无法提交。

## 做法

1. 准备覆盖模板或报告页面完成时，从启动配置、EntryAbility.loadContent 或生效的路由追实际目标，记录模板标志和预期根组件。缺文件、读回仍是默认页、只有标题、固定样例、原始报文，或把相邻预览当完整页面时，按下列步骤落实源页面与真实写入。
2. 逐页读实际 Screen、ViewModel、Repository、Service 和委托组件，把目标入口、可见区块、动作和加载、空、失败、有数据分支写到验收。完整子页若有自己接口，按源的路径、方法、参数和字段单独接入并解析成页面模型。源分开的新增、编辑等动作接各自接口，沿用已有等价服务。
3. 从源页面结构和状态分支写可见内容。完整列表按原分页、刷新和续页行为，保留条目内组件、图片数量与列数。有分组和编辑模式的列表保留卡片层级、顶底栏动作、各态的可用条件。表单与带状态选项的页面使用真实模型渲染字段、列表项和操作。
4. 覆盖或创建文件用真实编辑调用。以实际工具退出或写入回执和目标内容读回确认。无实际回执、目标缺失或读回与计划不符时，核对目标路径后用真实调用重做原内容并读回，再续做或报完成。
5. 在实际入口断言模板标志已消失且计划的根结构和首个业务入口生效。批量改写时自己写脚本找开发中标记、仅标题或静态样例、JSON 直出和端点不匹配，只看命中并沿源状态、导航和实际交互重新跑对应验收。
6. 源码比对或验收尚未闭合时，在报告写实际对照过的源锚点、目标路径、每项验证与未完功能。确需暂占位时保留这一记录，并计为未完成。

## 可选检查

- 若转换依赖派发而收到参数类型错误，按工具声明改正后重试。启用流程已有的串行降级时，逐页验收和本来要求的输入仍生效。

来源支持：5 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-38718a95ad1839df7084](../../../store/cases/case-38718a95ad1839df7084/00eab77c139e8c3d0a58417a8df36dbebf5d067235aec37097d8ddd12e5bd8cd.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`00eab77c139e8c3d0a58417a8df36dbebf5d067235aec37097d8ddd12e5bd8cd`
- [case-4e5eef4cc4c845f3daa5](../../../store/cases/case-4e5eef4cc4c845f3daa5/cf11a6171bdb5e9713f27a91a0f966d3c2c6c1422f4dd24810a50dd344eb3724.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`cf11a6171bdb5e9713f27a91a0f966d3c2c6c1422f4dd24810a50dd344eb3724`
- [case-7825d414bc05105dc41b](../../../store/cases/case-7825d414bc05105dc41b/3c1b1d29d57d0b890df4df71974dce93e548d9e54df40104b4a10e10cdaf3e12.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`3c1b1d29d57d0b890df4df71974dce93e548d9e54df40104b4a10e10cdaf3e12`
- [case-c9559ed21540c28d4b53](../../../store/cases/case-c9559ed21540c28d4b53/79b4b26281e8d84401d25d862bdfd3bfea5d707c4a3e7c212b65fae1895abe56.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`79b4b26281e8d84401d25d862bdfd3bfea5d707c4a3e7c212b65fae1895abe56`
- [case-d45f9499eea676782c49](../../../store/cases/case-d45f9499eea676782c49/8a8af69d09c260a2f91b4d42b1e6ef14d414e9e82845abfe7e45b1b7cd48f580.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`8a8af69d09c260a2f91b4d42b1e6ef14d414e9e82845abfe7e45b1b7cd48f580`
