# 隐式外跳用于静默探测或失败回退时，分开输入守卫、系统提示与启动结果

ID：`lesson-5268ac9a1e473dba4f92` · 版本：6

[本主题](index.md)

## 何时使用

源外链 helper 对空白或 # 短路、邮件单列，尝试后还返回布尔并显示无接收者提示，而目标只写 void 与静默 catch，或自定义标签页委托普通打开丢了异常分类时也命中。 源浏览器 helper 用 CustomTabsIntent 和 ACTION_VIEW 双分支，且按私密位添加 extras，目标只发同一个 Want、只留形参或只记失败日志。 源端通过系统设置 Intent 打开应用详情或权限设置，目标在按钮回调中用显式 Want，包名和 Ability 名来自旧参考，或点击无反应且失败只记日志。源还有商店 URI 加网页回退、显式启动其它应用或设置子页，目标因查询不到安装或运行状态删掉按钮、统一改成说明或打开无关页面时，也适用。 源地图 geo: 有网页回退，或标签 mailto: 按 ACTION_SENDTO 先查处理应用，目标删第一条、只用 openLink 或靠异常选择回退时也命中。 源对任意文本尝试外部打开，捕获无接收者后直接到应用内选择，目标隐式 startAbility 只关闭应用 toast，普通文本或无匹配 URI 仍弹系统提示时也适用。

## 适用情境

用于本机 Stage 应用向系统设置交接的入口，涉及系统设置主页、当前应用详情和实际权限页。每个 Intent 单列状态查询、可触发按钮、目标、回退及错误反馈。 包括执行前需要匹配外部应用的隐式 URI、不同动作及无接收者时源提示。 也用于失败后应立即进入应用内选择等静默外跳分支。

## 例外与边界

- 现有公开入口已经到达批准的同一页面并处理失败时沿用。需求只要重新请求已支持的应用权限且允许用权限设置弹窗时，可用 API 12 起的 requestPermissionOnSetting，按返回的每项授权状态更新页面。

## 原因

显式 Want 通过已安装的包和组件名定位，action 与业务参数由目标组件消费。旧名称、不可见组件或错误子页会让用户无法从当前入口继续授权。能否查询目标状态与能否发起启动分别受约束。把一个探测限制扩展到整条操作链会移除用户仍能执行的入口。 未匹配的隐式启动默认可弹系统提示，catch 中关掉应用 toast 仍会留下盖住回退界面的系统弹窗。

## 做法

1. 源尝试打开失败后用户要直接看到应用内回退、而目标只压住应用 toast 时，按第 8 步守卫输入并处理系统提示。 从每个源按钮的 Intent 分离查询、首次尝试、捕获和下一出口。状态查询确不可用时只给该查询保留约定的未知值，保留各按钮的源可达条件及尝试链。规格标能力待定或已核的依据时记录实际查过的声明或目标设备，文档正文链接和其它按钮按各自的 URI 目的及验收规则执行。源 Settings action 指向外部设置而目标准备填固定 bundleName、abilityName 时，有设备时先在目标系统的当前用户用 `hdc shell bm dump -a` 找安装包，再用 `hdc shell bm dump -n <bundle>` 核对注册的 Ability 和所属模块。同包同名 Ability 跨模块时一并填 moduleName。 源预检决定是否发起外跳时，保留预检条件、请求动作、能消费的 URI 和原跳过分支，服务契约直接交付这些结果。 源浏览器 helper 有自定义标签页和系统打开选择位时，逐一写出实际入口、可转发参数和失败反馈，见第 7 步。
2. 从实际按钮调用方用 `UIAbilityContext.startAbility(want)` 发起跳转，按目标系统已验证的 action 和 parameters 传入应用标识及子页参数。若设备查询确认设置注册为 `com.huawei.hmos.settings` 和 `com.huawei.hmos.settings.MainAbility`，便填这对值，其他设备按各自登记的名称填写，取不到设备登记且无该版本验证记录时，把具体入口留作待验证并提供可执行的手动路径。
3. 源商店链接有公开网页回退时，保留协议尝试和失败后的原 HTTPS 地址。网页用隐式 Want 的 uri、ohos.want.action.viewData 和 entity.system.browsable。源显式启动别的应用且失败静默时，保留已确认的目标身份与相同失败结果。
4. 设置子页使用第 2 步的已验证路由。子页失败时走源分支或获准的设置首页回退，启动拒绝且无可用回退时给出可执行的手动路径。去向相同的入口复用同一实现。
5. API 12 起支持 canOpenLink 的设备上，在 entry 的 module.querySchemes 声明要查询的 scheme，接收端仅按 scheme 匹配时用 scheme://，还限定 host 或路径时传能匹配同一过滤的完整查询 URI。geo 类 URI 先探测再拉真实隐式 Want，找不到接收端时走源网页或提示；已探测成功仍保留启动失败出口。设备或 SDK 不可探测时，按原已有的查询能力或批准回退处理。
6. 邮件探测使用已验证的 mailto:// 形式时，在启动中仍把原 mailto:地址和编码后的邮件头交给 startAbility 的 ohos.want.action.sendToData。源拨号或其他动作也要指定该动作的目标接收协议，分类结果不能充当启动或可达性结果。 源把空白或页内锚点排除在系统启动之外时先按原守卫返回 false，mailto 仍依邮件动作处理。
7. 源显式区分自定义标签页与系统链接打开时，各调用接各自获批路径。普通 HTTPS 查看已选用 Stage API 12 起 openLink 作为系统链接分流时，按需要写 appLinkingOnly 与 options.parameters；已验证 BROWSABLE 接收方的定制分支可以用带 entity.system.browsable、URI 及约定 parameters 的 startAbility。仅在接收方有实证支持时透传私密参数，并保持选项可达与源失败提示。没有对应的私密或自定义标签页能力时登记差异并使用批准的分支。 源约定有结果时让实际启动成功返回 true，源认作失败的分支返回 false 并显示原无接收者提示。自定义标签路径区分无匹配接收方与其它启动异常，逐类接原结果。目标使用 startAbility 时隐式匹配的 API 12 起可把 BusinessError 16000019 映射为无匹配，显式目标用 16000001 判断组件不存在，其余按源单独处理。
8. 对任意文本做外部 URI 探测时，源未另行补全地址且无 /^[A-Za-z][A-Za-z0-9+.-]*:/ scheme 前缀的普通文本直接进入原搜索或应用内回退。按协议需发起静默隐式 startAbility 时，API 11 起把 wantConstant.Flags.FLAG_START_WITHOUT_TIPS 按位合并到 Want.flags，保留授权等原 flags，且失败不弹应用提示。API 12 起 16000019 按无匹配进入原回退，其他失败按第 7 步区分；API 11 用该版本可识别的失败结果，更旧版本只有已验证的等效静默通道才发探测。显式要求提示的入口沿用其真实失败反馈。

## 可选检查

- 从实际应用逐个点击入口并核对前台设置及具体应用、子页，能运行 `aa dump -l` 的设备可用任务链辅助定位。`hdc shell aa start -b <bundle> -a <ability>` 可单独核对显式目标。
- 用两种打开选择和私密位分别核实际接收端、失败时可见文案。
- 覆盖空白、锚点、邮件、已匹配的普通地址，以及自定义标签缺接收方和别的启动失败。
- 用无 scheme 普通文本、有效 URI 无匹配和已匹配 URI 覆盖本次静默入口，核搜索或回退只在应出现时出现，且无匹配系统提示不会盖住它。

来源支持：7 张卡 · 已知 5 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

## 来源（按需复核）

- [case-29db923e9cadbe8ce53c](../../../store/cases/case-29db923e9cadbe8ce53c/aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761.json) · 结论：diagnosis, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`aa92466b00c3c3bc5eadb4e83e006fcff79e7f08502b0bb49fa74f7777666761`
- [case-4b8ebe5007982e666e18](../../../store/cases/case-4b8ebe5007982e666e18/9ca849e7c68b415daca25b92377056b59b5595d109d328fcac0fac38ad921b92.json) · 结论：diagnosis, recommendation:3
  卡片版本：`9ca849e7c68b415daca25b92377056b59b5595d109d328fcac0fac38ad921b92`
- [case-5aa1e2ae875c4bef3df1](../../../store/cases/case-5aa1e2ae875c4bef3df1/ece8862e74d11991d01fdbabcacee7c4f379d8621ca5dc60d8591aef86394219.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`ece8862e74d11991d01fdbabcacee7c4f379d8621ca5dc60d8591aef86394219`
- [case-7456fcf259be55a8834b](../../../store/cases/case-7456fcf259be55a8834b/0fcbb858330dc0692a5ef76947e2ee1aae9990c5195f78148938c87b3ce94fe8.json) · 结论：diagnosis, recommendation:3
  卡片版本：`0fcbb858330dc0692a5ef76947e2ee1aae9990c5195f78148938c87b3ce94fe8`
- [case-85c033903030498c795d](../../../store/cases/case-85c033903030498c795d/3639e381a53828ff395ed5070209b8b5beae8924f45b73ecc23e30b9d155366c.json) · 结论：diagnosis, recommendation:4
  卡片版本：`3639e381a53828ff395ed5070209b8b5beae8924f45b73ecc23e30b9d155366c`
- [case-a88efe4c6d31297d3e02](../../../store/cases/case-a88efe4c6d31297d3e02/3eb8d2eb5151062563a7fefea1502c3c0a7f5e7c9f84a7c7b7d9052f56e62a44.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`3eb8d2eb5151062563a7fefea1502c3c0a7f5e7c9f84a7c7b7d9052f56e62a44`
- [case-e5655934c3f8870c44d9](../../../store/cases/case-e5655934c3f8870c44d9/a4237b5912157b58b0850e3ddd1757e5ca48ae3bbbf0bd425ee7c766aee19544.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`a4237b5912157b58b0850e3ddd1757e5ca48ae3bbbf0bd425ee7c766aee19544`
