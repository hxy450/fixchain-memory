# intent-filter 逐条映射为 module.json5 skills：有对应 action 的不合并，载荷键不自造，源端没有的不加

ID：`lesson-a23ad0b53c75e49ca117` · 版本：7

[本主题](index.md)

## 何时使用

规格提取阶段把 AndroidManifest 的 intent-filter 与入口 Intent 载荷翻成 module.json5 skills 与 Want 参数契约时；接线阶段按笔记或 skill 参考给出的片段修改 skills 时；集成阶段在入口 Ability 实现外部 Want 的参数解析时

## 适用情境

源 Activity 声明多条 intent-filter（SEARCH、VIEW 自定义 scheme、SEND/SEND_MULTIPLE */*、PROCESS_TEXT 等），入口分发读取 Intent.EXTRA_* 键，并可能在初始化或验密门之后才处理 Intent；目标为 UIAbility 的 module.json5 skills（actions、entities、uris，分享目标需 utd 与 maxFileSupported）与 Want parameters、systemShare 载荷；skill 参考或交接笔记可能给出“调用某系统能力须声明某 skill”的片段。源端 MAIN/LAUNCHER 对应的入口 skill（ohos.want.action.home 加 entity.system.home）留在入口 Ability 上，不在“源端没有的不加”之列。也包括集成者在入口 Ability 解析第三方拉起 Want 的 extras：多个键表达同一选项、源端按固定顺序短路判定，且取值限定在少数几个值。源端某条 intent-filter 的 action 在鸿蒙没有对应值（如 PROCESS_TEXT）时，不自造 ohos.want.action.* 字符串当作已映射（skills 的 actions 收任意字符串，写错也不报错），在规格里写明鸿蒙没有对应入口。 也包括某些 intent-filter 带与应用名不同的 android:label（如接收某类链接的“创建某对象”、接收文件分享的“导入某对象”）。

## 原因

skills 是本应用受理外部 Want 的过滤器：合并或漏登的 intent-filter，其入口不会被系统匹配（分享面板不出现本应用、搜索与多文件分享收不到）；多加的 skill 会让应用成为无关能力（如系统相机）的候选。自造的载荷键与外部调用方实际写入的键对不上，入口能拉起却读不到内容。

## 做法

1. 逐条列出 intent-filter，每条给一项 skill：action 映射到平台对应的 ohos.want.action.*（如 SEARCH → search，SEND → sendData，SEND_MULTIPLE → sendMultipleData，VIEW → viewData），data 映射为 uris（scheme/host/path，分享目标写 utd 与 maxFileSupported）；有对应 action 的不并入他条，也不改由应用内组件承接。过滤器带自己的 android:label 且与应用名不同时，它就是“打开方式”或分享面板里的入口名：module.json5 的 skills 没有 label 字段，列表显示承载它的 UIAbility 的 label，把这些 skill 挂到单独的 exported UIAbility 上（label 指向该字符串资源，removeMissionAfterTerminate 设 true），收到请求后交给入口 Ability 再结束自己；分享请求不原样转发 want（实测转发后分享记录里的 uri 被清空），在先接收的 Ability 里 systemShare.getSharedData 取出、把文件复制进应用缓存后再交接。
2. 载荷契约并列写出两侧：源端读取的 Intent.EXTRA_* 字符串值（如 android.intent.extra.SUBJECT）与目标标准键或接口（wantConstant.Params.CONTENT_TITLE_KEY、SHARE_ABSTRACT_KEY，系统分享用 systemShare.getSharedData）；查不到出处的键写为未知并说明影响，不写成契约。接线实现解析时，按源端读取代码逐键落实键名、值类型、取值域与判定先后（多个键表达同一选项时的短路顺序）；拿不准的键先查源码或规格原文，不凭记忆补键或别名。
3. 只为源 manifest 里有对应 intent-filter 的入口写 skill；参考文档或笔记要求“调用某系统能力须声明某 entity/action”（如拉起系统相机）时，先用 SDK d.ts 或官方文档复核，调用系统能力不需要本应用声明受理同类 Want。
4. 入口分发照抄源端前置条件：源端在初始化或验密门受理之后才处理 Intent 的，目标把落库、分享保存等动作放在同一道门之后，不在 EntryAbility 冷启分发里直接执行。

来源支持：6 张卡 · 已知 4 次迁移（部分未记录） · 已知 4 个应用（部分未记录）

## 来源（按需复核）

- [case-29faf3c928e6f7553081](../../../store/cases/case-29faf3c928e6f7553081/df83d995a5e239379df056910b9bd76f49f47c24bd719c430977aed545bd2b77.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`df83d995a5e239379df056910b9bd76f49f47c24bd719c430977aed545bd2b77`
- [case-7621afac5fee30a13731](../../../store/cases/case-7621afac5fee30a13731/96f894ef21bbbd223ae873aa992881b3f9d73ec6b56a5aaa219c792ff38ee8b5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`96f894ef21bbbd223ae873aa992881b3f9d73ec6b56a5aaa219c792ff38ee8b5`
- [case-7b71b27d8bbbbbd73267](../../../store/cases/case-7b71b27d8bbbbbd73267/b4ae4280e2eff97e0f4b95342e4766b431a4800e3f5e9513bb7af3fe47cc4ff6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4, recommendation:5
  卡片版本：`b4ae4280e2eff97e0f4b95342e4766b431a4800e3f5e9513bb7af3fe47cc4ff6`
- [case-7e6870d0c022ee16d116](../../../store/cases/case-7e6870d0c022ee16d116/26467e46f79d256acea17db0ea72f2e56b144644aba5cefd6eee58598dc42385.json) · 结论：recommendation:2, recommendation:3
  卡片版本：`26467e46f79d256acea17db0ea72f2e56b144644aba5cefd6eee58598dc42385`
- [case-9579a97f1538f37c831a](../../../store/cases/case-9579a97f1538f37c831a/72e3311bf98fc00578540404e4c43168438f5de2f523a79a7d64bf86be54de33.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`72e3311bf98fc00578540404e4c43168438f5de2f523a79a7d64bf86be54de33`
- [case-af6d08a0f7e0e6ea8658](../../../store/cases/case-af6d08a0f7e0e6ea8658/7ed6661913cb864d02f03a40210620d2f2043d7e4c307d06d85bd4d6c47d7f3a.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`7ed6661913cb864d02f03a40210620d2f2043d7e4c307d06d85bd4d6c47d7f3a`
