# 源端用 KeyChain 别名提供客户端证书时，目标把证书文件复制进沙箱并存口令，每个远程客户端的请求都设 clientCert

## 何时使用

功能实现阶段，迁移远程协议客户端的双向 TLS（客户端证书）支持，决定证书的选择结果怎样存储并进入 HTTP 请求时

## 适用情境

源端用 KeyChain.choosePrivateKeyAlias 让用户选证书、只保存别名，HTTP 客户端在别名非空时经 X509KeyManager 用 KeyChain.getCertificateChain、getPrivateKey 提供证书；目标用 @ohos.net.http 的 HttpRequestOptions.clientCert（API 11 起）或 rcp 的客户端证书配置发请求，规格把“证书交给 HTTP 栈”列为验收项。

## 例外与边界

- 规格或已批准的决策明确不支持客户端证书认证，并登记了这项差异时

## 原因

目标请求接口收的是证书与私钥的文件路径（或证书内容）加口令：@ohos.net.http 的 ClientCert 要 certPath、keyPath，可选 certType（PEM、DER、P12）与 keyPassword，不收系统证书别名。只存别名或让用户手输别名、远程客户端仍用不带证书的共享 HTTP 实例时，请求不带证书，要求客户端证书的服务器在 TLS 握手就拒绝，账户加不上也同步不了。

## 做法

1. 改造选择与存储：用文件选择器选 .p12、.pfx 或 .pem，复制进应用沙箱目录，把路径、类型和口令随账户凭据保存；新增账户和账户详情两处入口用同一套选择与存储，不以手输别名代替。
2. 构造远程协议客户端时按账户保存的证书组 ClientCert（certType 按文件格式设 P12、PEM 或 DER，不设时按 PEM；.p12、.pfx 或已含私钥的证书文件，keyPath 传空字符串；keyPassword 填保存的口令），在 https 请求的 requestOptions.clientCert 上设置；每个远程客户端都经这条构造路径，不留不带证书的共享单例。
3. 删除账户时一并删除复制进沙箱的证书文件。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 框架源码 android-36.1（android.security.KeyChain）；平台资源和依赖库不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕android.security.KeyChain：choosePrivateKeyAlias(activity, response, keyTypes, issuers, host, port, alias) 拉起系统界面让用户从已安装的私钥和证书链里选一个（keyTypes 或 issuers 给了非空值而 KeyChain 里没有匹配的证书时，选择界面整个不出现；作为设备所有者或资料所有者的设备策略控制器可以在界面出现前拦截、直接选定别名），结果只经 KeyChainAliasCallback.alias(String) 回调给出别名（没有可用私钥或用户取消时为 null），应用可以记住这个别名；用时再以 getPrivateKey(context, alias)、getCertificateChain(context, alias) 按别名取出，这两个方法可能阻塞、不能在主线程调用（主线程调用抛 IllegalStateException），别名不存在或应用没有授权时返回 null（Android 10 之前抛 KeyChainException）。
- 〔适用情境 / 原因〕@ohos.net.http（import { http } from '@kit.NetworkKit'）：HttpRequestOptions.clientCert?: ClientCert（API 11 起）让请求向服务端出示客户端证书，不设时不使用客户端证书；ClientCert 的字段为 certPath: string（证书文件路径，必填）、certType?: http.CertType（字符串枚举 PEM = 'PEM'、DER = 'DER'、P12 = 'P12'，不设时按 PEM）、keyPath: string（私钥文件路径，必填；文档示例注释写证书已含私钥时传空字符串）、keyPassword?: string（私钥口令，默认空字符串）；没有接收系统凭据别名或凭据 URI 的字段。
- 〔适用情境 / 原因〕Remote Communication Kit（import { rcp } from '@kit.RemoteCommunicationKit'，HarmonyOS 专有，OpenHarmony 文档没有）：SecurityConfiguration.certificate?: ClientCertificate（4.1.0(11) 起）是发给服务端的客户端证书，默认 undefined 表示不出示；ClientCertificate 的字段为 content?: string | ArrayBuffer（证书内容）、filePath?: string（证书文件路径）、type?: 'PEM' | 'DER' | 'P12'、key?: string（私钥文件名）、keyPassword?: string；SecurityConfiguration 放在 Configuration.security 上，经 rcp.createSession({ requestConfiguration }) 作用于整个会话，或经 Request 的 configuration 覆盖单个请求。
- 〔原因 / 做法第 1 步〕Device Certificate Kit 的证书凭据：应用证书凭据（开发指导要求 API 11 及以上 SDK）和用户证书凭据（开发指导要求 API 23 及以上 SDK，certificateManagerDialog.openAuthorizeDialog 让用户选择并授权后返回凭据的 keyUri）都只允许应用读取证书链、用私钥签名，不能读取私钥数据；HarmonyOS 6.1.0（API 23）SDK 的 http.ClientCert 和 rcp.ClientCertificate 只收文件路径或证书内容，没有接收 keyUri 的字段，这类凭据不能直接作为 http、rcp 请求的客户端证书。
- 〔做法第 1 步〕文件选择器 picker.DocumentViewPicker 的 select(options) 返回的 URI 只有临时读写权限，退出应用后台后失效，要长期访问须另走 FilePicker 授权持久化；DocumentSelectOptions.fileSuffixFilters 按 '描述|.p12,.pfx' 的格式过滤后缀（一项里多个后缀用英文逗号分隔），不传时不过滤（import { picker } from '@kit.CoreFileKit'）。
- 〔做法第 1、3 步〕@ohos.file.fs（import { fileIo } from '@kit.CoreFileKit'）：fileIo.openSync(path: string, mode?: number): File 可以用应用沙箱路径或 URI 打开文件（选择器返回的 URI 以 fileIo.OpenMode.READ_ONLY 打开）；fileIo.copyFileSync(src: string | number, dest: string | number, mode?: number): void 的 src、dest 可以是路径或文件描述符，mode 只支持 0（完全覆盖目标文件）；fileIo.unlink(path: string): Promise<void> 与 fileIo.unlinkSync(path: string): void 删除文件；这几个接口都是 API 9 起。
- 〔原因〕https 请求不带客户端证书时，要求客户端证书的双向 TLS 服务端在握手阶段就拒绝连接（服务端记录 PEER_DID_NOT_RETURN_A_CERTIFICATE）；请求方另行信任了服务端 CA 也一样，信任服务端证书与出示客户端证书互不替代。
- 〔做法第 2 步〕证书文件放在应用 filesDir 下、以其路径组成 http.ClientCert 设到 https 请求的 requestOptions.clientCert 时，设备上的请求在 TLS 握手中向服务端出示该客户端证书：要求客户端证书的服务端识别出客户端证书 CN，认证与后续请求返回 200，应用冷启动后重新认证同样成功。
