# 核心厂商能力被汇总成已批准不可用时，按能力落实真实 SDK 和部署失败分支

ID：`lesson-d2e65b2a101572ad1dea` · 版本：3

[本主题](index.md)

## 何时使用

源验收要求账号授权、支付、设备标识、地图、定位、搜索或导航，目标计划把多能力共用一条不可用裁决，或实现恒返空、留灰色占位。包待入仓、部署缺配置、只批准 H5 备选，或适配 skill 已指定却无占位裁决时也适用。

## 适用情境

用于决定 Stage 目标能力提供方，并把依赖、授权、运行初始化、真实端口和部署终态写进计划、切片和验收。

## 例外与边界

- 已核定的 Kit 或官方包及接线覆盖验收时沿用。明确批准的替代按获批能力、通道和可见表现执行。
- 确无所需等价能力且替代已获批时登记 thirdparty-sdk 占位、可见表现及闭合条件。

## 原因

某通道能否获取官方包、运行环境能否通过配置与授权、是否批准降级是三个条件。合并处理会使核心交互在配置齐全时也恒返不可用，用户看不到地图或等不到登录、支付结果。

## 做法

1. 发现规格、台账和汇总行冲突时，把每项验收能力、通道分别对到批准条目。只给裁决实际覆盖的能力安排降级。其余按验收安排真实接入，待核的记 `needs_doc_lookup`，门槛到期仍欠结论时记精确缺口并交回裁决，接线回执如实标明未完成项。
2. 先用本地 SDK 的 `ets/api`、`kits`、`hms` 确定系统 Kit。Step 3c 为该通道指定 `hmos-sdk-docs` 或相应厂商 skill 时实际加载，缺映射则据官方文档和包仓确定版本与前置。比较系统 Kit 和厂商原生包后再评估 Web/H5。官方在线取包失败时用核过的同版本官方 HAR，取不到则登记阻塞。
3. 选华为账号系统 `@kit.AccountKit` 并把实际授权产出列为验收。OAID 用 `@kit.AdsKit` 的 `identifier.getOAID`。微信 OpenSDK 选已核版本的 `@tencent/wechat_open_sdk`，分别列登录与支付。与「待入仓」派工或 registry 冲突时交原裁决方修正。
4. OAID 按获批隐私协议门执行，在 `module.json5` 声明 `ohos.permission.APP_TRACKING_CONSENT`，配 `usedScene` 及 `$string: reason` 的 base、英语和其他交付语言值。过门后在源采集点从 `bundleManager.getBundleInfoForSelfSync(GET_BUNDLE_INFO_WITH_APPLICATION).appInfo` 取 `accessTokenId`，先 `checkAccessToken`，必要时用 UIAbility 上下文 `requestPermissionsFromUser`。按授权取 `getOAID`，拒绝或全零走缺失分支，有效值按原策略缓存、上送和发就绪事件，保留触发及超时兜底。
5. 华为账号后端消费授权码时，用 `authentication.HuaweiIDProvider.createAuthorizationWithHuaweiIDRequest()`，保留默认 openid 并给 `permissions` 加 `serviceauthcode`。用实际 UIAbility 上下文构造 `AuthenticationController`，给本次请求设 `state` 后 `executeRequest`，匹配回包 state 再交付 `data.authorizationCode`，取消、失败和无授权码各归其位。渠道可见性按实际 AGC `client_id` 和适用签名条件控制。HarmonyOS 6.0 之前按官方要求登记对应公钥指纹，HarmonyOS 6.0 起按项目签名配置交付，公钥指纹登记项可省略。
6. 微信直连按固定版本写 `oh-package.json5`，entry 的 `module.json5` 由实际查询要求声明 `weixin`、`wxopensdk`，把 `EntryAbility.onCreate/onNewWant` 接到 `handleWant`。用 `createWXAPI`、`sendReq` 发起，`onResp` 按 `Command.kCommandSendAuth` 或 `Command.kCommandPay` 分派，支付终态以服务端为准。
7. 采用高德原生 SDK 时按参考选配套版本和实际产品依赖，在 `oh-package.json5` 落包，按已批准的构建配置注入绑定鸿蒙包名和签名 App ID 的服务标识。按实际产品在实例化前设置各自的隐私展示与同意状态，隐私允许且参数可用时初始化并注册真实端口。按验收让地图就绪后消费标记、轨迹或定位相机，搜索和导航按业务实际使用的产品接入。缺部署参数时走该环境的不可用回退。
8. 把版本、权限、初始化、依赖文件、清单、回调和配置写者落到切片，领域映射放 Step 3c 的 `suggested_skills`。验收区分能构建、部署参数缺失，以及已配置环境真实调用成功或失败。尚缺环境就登记验证缺口，真实消费成功后关闭成功路径。

## 可选检查

- 逐能力对照批准编号、实际依赖、配置写者、真实适配器和可见终态，分别核已配置和缺配置，查恒返不可用或被误报完成的入口。

来源支持：5 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-02861b75cc4ec53a32d9](../../../store/cases/case-02861b75cc4ec53a32d9/5b6eba6c72b515b0df85c5e7abd55954ca13b0cbd0c002a54dc414225ed4ccb8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`5b6eba6c72b515b0df85c5e7abd55954ca13b0cbd0c002a54dc414225ed4ccb8`
- [case-0fef61d9f1aa5cc24534](../../../store/cases/case-0fef61d9f1aa5cc24534/f16a6c7b806ec9d6745719340b36b0aafc5dde68a90c7f7ff46e53ee43c3a2d4.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f16a6c7b806ec9d6745719340b36b0aafc5dde68a90c7f7ff46e53ee43c3a2d4`
- [case-5c6be3ec08184086fd79](../../../store/cases/case-5c6be3ec08184086fd79/c810aaf2a57238a08e8f5f345b00a2df05d06d9887d763dc1d4de5f56ff633f0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c810aaf2a57238a08e8f5f345b00a2df05d06d9887d763dc1d4de5f56ff633f0`
- [case-ac823e7436e1b08612ba](../../../store/cases/case-ac823e7436e1b08612ba/001e12d63eb0e435e0b1844db82cdbae78fc17a4ab6d1e93e6e523d3d5f4f174.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`001e12d63eb0e435e0b1844db82cdbae78fc17a4ab6d1e93e6e523d3d5f4f174`
- [case-febf3c781ebde9778c30](../../../store/cases/case-febf3c781ebde9778c30/a77ceae7a250d2606764cc3ef8c628005f65b6ec57b579957f810fb618d7c194.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`a77ceae7a250d2606764cc3ef8c628005f65b6ec57b579957f810fb618d7c194`
