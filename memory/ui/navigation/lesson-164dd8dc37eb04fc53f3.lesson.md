# 源清单的 VIEW 链接由外部打开时，为接收 UIAbility 单列 URI skill，并按 HTTPS 分支保留域名校验

ID：`lesson-164dd8dc37eb04fc53f3` · 版本：2

[本主题](index.md)

## 何时使用

源 AndroidManifest 有外部 VIEW URI 过滤，目标 onCreate 或 onNewWant 已处理 want.uri，但 module.json5 只有桌面入口 skill。源 VIEW/BROWSABLE 带 autoVerify=true 或明确选择 HTTPS App Linking，而目标只填 uris 时也适用。

## 适用情境

用于 Stage 的外部自定义 scheme、普通网页深链及已验证的 HTTPS App Linking。按实际接收 UIAbility 落实系统投递、域名关联和收到 Want 后的业务路由。

## 例外与边界

- 仅应用内部跳转且源未对外开放该 URI 时，沿用应用内路由。已有等效外部过滤和收发路径时沿用。
- 普通 URI 与专用 scheme 用普通匹配。需兼容 HTTP 的入口按批准范围保留，域名校验走 HTTPS。

## 原因

隐式链接由系统先按 Ability 的声明匹配。缺 URI skill 时，页面处理器收不到外部链接。HTTPS 域名关联依赖 domainVerify 与网站关联文件，缺项可能落到浏览器或选择器。

## 做法

1. 源清单有外部 URI 过滤时，将 scheme、host 和有效路径范围写到实际接收 UIAbility 的 module.json5 abilities[].skills。在已有 home skill 之外按跳转场景建独立对象，填 actions: ['ohos.want.action.viewData'] 和 uris，对源确需外部拉起的 Ability 保留 exported: true。
2. 普通深链填实际 scheme。有 host、端口或路径过滤才加对应条件，路径按全段、前缀或模式分别写 path、pathStartWith、pathRegex，Android pathPattern 与目标正则按实际匹配集合转换。路径有限制时用原带 query 和不带 query 的 URI 核该系统匹配范围。来源走浏览器类隐式调用时，匹配该调用携带的 entity.system.browsable。
3. 源 VIEW/BROWSABLE 的 HTTP(S) 过滤带 autoVerify=true，或选定 HTTPS App Linking 时，同一条 HTTPS skill 写 actions、entities: ['entity.system.browsable']、uris 的 https 与真实域名和范围、domainVerify: true。网站端提交应用关联文件，并把安装包声明、网站关联与上线校验分别验收。
4. 实际接收 UIAbility 用 onCreate 和适用的 onNewWant 读取 want.uri，两条进入同一个 URI 解析及路由分发。singleton 已运行时从 onNewWant 接收，冷启将链接留给路由就绪后消费。只有清单可验证时只验收清单。

## 可选检查

- 按源过滤核安装包的 actions、entities、uris 及 HTTPS 的 domainVerify，再用 aa start -U '<有效 URI>' 隐式打开，核冷启、已运行和不匹配路径的去向。网站关联具备条件后另核真实网页入口。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-45402f380d6acbb30aa7](../../../store/cases/case-45402f380d6acbb30aa7/a31d15f6f777d7338f7dd506953272e822569667b4fcccd6e55b961872ec0e1d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`a31d15f6f777d7338f7dd506953272e822569667b4fcccd6e55b961872ec0e1d`
- [case-6b58da0df30e3479800e](../../../store/cases/case-6b58da0df30e3479800e/4be5cba7b0830f788efdbf32d4a84da82c76665ab01e216fc9aa1b1b40785fde.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4be5cba7b0830f788efdbf32d4a84da82c76665ab01e216fc9aa1b1b40785fde`
