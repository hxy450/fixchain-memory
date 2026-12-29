# “不确定”“待补资源”“无等价”“延期”“契约未确认”这类占位只登记输入确实缺值的情况：登记前查源码、SDK 与写入时刻的目录，能实现的当场实现

ID：`lesson-a2f6a4ae9a72be740de6` · 版本：14

[本主题](index.md)

## 何时使用

页面转换阶段决定是否登记 forward-ref-uncertain、resource-pending-asset 等占位，以及收口或验收阶段把这些占位改成 deferred 时；接线阶段决定尚未接通的页面动作是实现还是给出不可用提示时；把源端效果登记为“无等价/保留近似”，或派发对已登记近似项的复审时；收尾闭环处理指向本组或“集成期”的占位、准备按降级形态关单时

## 适用情境

工程提供多种占位类型（不确定值、待补资源、延期），页面规格置信度为 medium 或同名资源看似存在；源码和规格其实已给出行为或所需图形。也包括接线者给尚未接通的页面动作统一写 fail-loud 兜底（如“契约未确认，暂不可用”），而源端这些动作已有实现、目标工程也已有承担它们的共享组件。也包括实现者认为目标框架缺少对应能力（混合模式、端点渐变平铺等）而写入“无等价、保留近似”登记，复审派工又预写“保留”；或页面转换与资源迁移并行，转换者在资源复制完成前列目录看到空目录，就登记“资源未就绪”并改用降级。也包括写者只按对称方法名检索就把平台能力判为“无对等 API”，把可在本地实现的变换、自有端点引擎或页内权限链挂成依赖未建工件，以及收尾者为避开债务闸把占位改挂“集成期”“死码域披露”或按降级现状关单。也包括写者以“目标没有对等能力”为由删去源端构建标志条件分支（工程源码内检索不到生成文件引用），或未查 Options 类型字段（如气泡整体底色）就用近似替代且未登记。也包括把源有动画、目标写成静态的已知永久降级登记为 resolve_by 后续切片的前向引用，或编排派工统一要求把动画、视觉保真类占位 retag 为外部视觉核验阶段，而本轮流水线不运行该阶段。

## 例外与边界

- 缺的确实是输入里没有的值，例如合成快照缺少尺寸、资源映射表里没有对应资产
- 依赖确在仓外（三方 SDK 或平台 API 缺失、平台凭据）或确需真机数据才能判定的项，保留 deferred 或写明具体缺口的阻断提示，不为清掉占位而硬写近似实现；已走决策审批、登记了具体差异和对应验收条目的降级，按已批准的决策保留，不当成占位债务推翻

## 原因

占位把能实现的工作挂成债务，后续阶段看到“已登记”就放过，直到验收门把 deferred 判成阻塞。来源两例：顶栏连续折叠在源码里写明，陷阱表也给了做法，转换者因页面置信度 medium 登记“不确定”；动画图标的资产存在，缺的是按状态选帧，转换者挂成“待补资源”。收口阶段两次改 resolve_by、标 deferred，都没有回看源码。另一应用中接线者读到源端把详情动作委托给共享详情弹窗、目标已有同名组件，仍把分享、附件、前序、添加后续、更多菜单统一改成“契约未确认”提示。“目标没有”常是没查 SDK；复审派工预写“保留”时后来者只会背书、不会复核。写入前看到的空目录也可能只是资源还在复制，沿用他人 pending 登记而不核触发条件，降级就一直保留到交付。改挂到不属于任何切片的延迟或“死码披露”后，债务闸放行，代码里的空桩、降级与 TODO 一直保留到交付。

## 做法

1. 登记前判断：缺的是输入里的值，还是实现工作？后者当场实现；确实做不到，在报告里写明缺哪一项（哪一帧、哪个值）。
2. 页面置信度 medium 不要求产出不确定标记；引用陷阱表条目时核对它给的修法与自己的实现一致。
3. 收口或验收阶段处理这类条目时先回看条目指向的源码与代码现状；能实现就实现，只有确需真机数据或依赖确在仓外（三方 SDK 或平台 API 缺失）时才改为 deferred。不把占位改挂到没有切片认领的“集成期”“死码域披露”或外部视觉核验阶段来消除债务闸，也不按降级现状翻为 resolved：源行为明确的视觉保真项交回有写权的实现步骤，只有确需渲染才能判定的项才交验证阶段，该阶段本轮不运行时在交付摘要列为未完成项。已转换并注册路由的死码页，要么撤销转换与注册，要么按源码兑现页内占位。
4. 写 fail-loud 或不可用提示前逐项核对：源端该动作是否已有实现、目标端是否已有等价组件或服务；两者都有就接线复用；只有平台凭据等真实外部缺口才给阻断提示，并在提示和交接中写明具体缺口。
5. 登记“无等价”前在本地 SDK 的 .d.ts（含 hms/ets/kits）按能力语义检索：对应枚举、属性名、属性集合读取（如 getXxxProperties）、设置模块的键与候选模块文件，不只猜对称的 getter 名。“不存在”只能来自按成员名检索为空，或读到声明体闭合处的完整枚举；固定字符窗口、head 或按行数截断的回执只证明看到了哪些成员，工程里找不到 getter 只说明工程未暴露，凭记忆的判断不算查证；检索结果与规格映射要求冲突时先按成员名定向复查。把检索词与结论写进登记；同工程已有可行写法时直接沿用。
6. 写“资源未就绪、暂用降级”或沿用他人 pending 登记前，在写入时刻重新列出目标资源目录，或执行登记里的可机读触发条件，确认确实缺失。列目录时覆盖 base 与各限定目录（如各密度的 media），并按源端调用点（设置图标的方法、布局 XML）核对实际资源名；资源只在限定目录时，按工程资源约定补 base 副本或确认其解析方式，不判为未迁移。
7. 派发复审或切片工单时只给已登记条目与证据，不预写“保留”，要求执行者对照 SDK 与同工程已有实现复核后再裁决。
8. 下结论前同时查对应 Options/Attribute 类型声明和构建生成目录（如 hvigor 生成的 BuildProfile）；规格或已批准决策明确写出的条件，不以“release 语义一致”等理由自行删掉一腿，确认无等价时登记决策缺口交审批。
9. 确实采用近似时，在占位登记或转换报告写明具体差异，供验收逐项核对，不只写在代码注释里。

来源支持：35 张卡 · 已知 11 次迁移（部分未记录） · 已知 10 个应用（部分未记录）

## 来源（按需复核）

- [case-0ac442a09e1e8ee36a8a](../../../store/cases/case-0ac442a09e1e8ee36a8a/3c130ad91883c60c866c4e5446ed550390b3163afa3320430ff3d332ed1230b2.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3c130ad91883c60c866c4e5446ed550390b3163afa3320430ff3d332ed1230b2`
- [case-1907ba587e6b1439f17d](../../../store/cases/case-1907ba587e6b1439f17d/0539ea108b78f2103609244ab9e4eda96629a3afaecef1f2533758cb9a32a06b.json) · 结论：recommendation:3
  卡片版本：`0539ea108b78f2103609244ab9e4eda96629a3afaecef1f2533758cb9a32a06b`
- [case-1cad884865343910ce02](../../../store/cases/case-1cad884865343910ce02/a212cb08c7f72548e4d1483b5d65e9a8b6fc7b561263a9c8620aacd3a4e4cc17.json) · 结论：recommendation:3
  卡片版本：`a212cb08c7f72548e4d1483b5d65e9a8b6fc7b561263a9c8620aacd3a4e4cc17`
- [case-1e34d773c2861e17c5aa](../../../store/cases/case-1e34d773c2861e17c5aa/258f3f03e3bbeca94b51cd1f015908e27d0b84bbb38686491b0fa2390b289519.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`258f3f03e3bbeca94b51cd1f015908e27d0b84bbb38686491b0fa2390b289519`
- [case-216dc90ba8d32d6dee6a](../../../store/cases/case-216dc90ba8d32d6dee6a/9595fbe0837a8f07fdb7e8a0b85311c053e3bc7ab1ab2916a628ad2981cb5166.json) · 结论：diagnosis, recommendation:3
  卡片版本：`9595fbe0837a8f07fdb7e8a0b85311c053e3bc7ab1ab2916a628ad2981cb5166`
- [case-22af2599f65912001efb](../../../store/cases/case-22af2599f65912001efb/0fe4a1bd08964d5b27ef7c9cdb4f52e54add01d22c5ed954ff1d2cec97571865.json) · 结论：recommendation:2
  卡片版本：`0fe4a1bd08964d5b27ef7c9cdb4f52e54add01d22c5ed954ff1d2cec97571865`
- [case-265e1cc8347c261db79d](../../../store/cases/case-265e1cc8347c261db79d/b64b73fe5fe9986da51607c16ed9f82174ad5e0c51fbaeb5655f7bae9edd777e.json) · 结论：diagnosis, recommendation:2
  卡片版本：`b64b73fe5fe9986da51607c16ed9f82174ad5e0c51fbaeb5655f7bae9edd777e`
- [case-29faf3c928e6f7553081](../../../store/cases/case-29faf3c928e6f7553081/df83d995a5e239379df056910b9bd76f49f47c24bd719c430977aed545bd2b77.json) · 结论：diagnosis
  卡片版本：`df83d995a5e239379df056910b9bd76f49f47c24bd719c430977aed545bd2b77`
- [case-4171cd43bbb420b4ee40](../../../store/cases/case-4171cd43bbb420b4ee40/574fc811778e6ff106cfb6fe8b0e8f8736dad7a59807d83befdf66f19d8a5cf3.json) · 结论：recommendation:4
  卡片版本：`574fc811778e6ff106cfb6fe8b0e8f8736dad7a59807d83befdf66f19d8a5cf3`
- [case-4a3784fb5b509485e8c7](../../../store/cases/case-4a3784fb5b509485e8c7/3518e354d9b2d976f4786ee061e0f6fa9ebe8e5b89a84fc82e5e7ef73941425b.json) · 结论：recommendation:2
  卡片版本：`3518e354d9b2d976f4786ee061e0f6fa9ebe8e5b89a84fc82e5e7ef73941425b`
- [case-4f627840679361f165a3](../../../store/cases/case-4f627840679361f165a3/6c8926e5a5739b69cdb1effacb862e15d8a0389ff418cc23782db7fa1e62bea2.json) · 结论：recommendation:4
  卡片版本：`6c8926e5a5739b69cdb1effacb862e15d8a0389ff418cc23782db7fa1e62bea2`
- [case-5235937ddd5c78dbe0ed](../../../store/cases/case-5235937ddd5c78dbe0ed/7b84a06d596d9480ba249acd10aad2a3858f0e55f10f8cdf22090a7c4e4c3585.json) · 结论：recommendation:3, recommendation:5
  卡片版本：`7b84a06d596d9480ba249acd10aad2a3858f0e55f10f8cdf22090a7c4e4c3585`
- [case-55c399941834500546bc](../../../store/cases/case-55c399941834500546bc/817ec4ca01904e62a466a42765714834a69db89ed8f92345f5f251b4b0921e95.json) · 结论：recommendation:3
  卡片版本：`817ec4ca01904e62a466a42765714834a69db89ed8f92345f5f251b4b0921e95`
- [case-583c797930b89c0d4e63](../../../store/cases/case-583c797930b89c0d4e63/89abe915db46f4c7cd42a4d4f7923a8c51b11dc9e84b93fc437adba8fc59d497.json) · 结论：recommendation:4
  卡片版本：`89abe915db46f4c7cd42a4d4f7923a8c51b11dc9e84b93fc437adba8fc59d497`
- [case-5a84af0e2f5c593b9f0c](../../../store/cases/case-5a84af0e2f5c593b9f0c/241e1070ab6f176ddba07b471d853674dfaf2f0954e143bd7ff3f8087d4c9edf.json) · 结论：recommendation:6
  卡片版本：`241e1070ab6f176ddba07b471d853674dfaf2f0954e143bd7ff3f8087d4c9edf`
- [case-5b56aef2fe62a91aea62](../../../store/cases/case-5b56aef2fe62a91aea62/712793325bec50de8244704ba76c9ca5831d42c5e639dde6ee5d3eebe21850b6.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`712793325bec50de8244704ba76c9ca5831d42c5e639dde6ee5d3eebe21850b6`
- [case-5c6be3ec08184086fd79](../../../store/cases/case-5c6be3ec08184086fd79/d911f503957b0ffd2245890298375393eacc89fb844f9cf06d2cab913fbeb95d.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`d911f503957b0ffd2245890298375393eacc89fb844f9cf06d2cab913fbeb95d`
- [case-66f3c1649b7b5c4f38b5](../../../store/cases/case-66f3c1649b7b5c4f38b5/7f7ed4e0236f9127dde1023e702b9d4e0c2342c4e687a8f76b7607353dc06101.json) · 结论：recommendation:3, recommendation:4
  卡片版本：`7f7ed4e0236f9127dde1023e702b9d4e0c2342c4e687a8f76b7607353dc06101`
- [case-6d4a9f4b0f33344255c3](../../../store/cases/case-6d4a9f4b0f33344255c3/d8d6fbf3c835d6513e9a06b97913bce715b317c79c5d5fcc06ee018925aa1256.json) · 结论：recommendation:4
  卡片版本：`d8d6fbf3c835d6513e9a06b97913bce715b317c79c5d5fcc06ee018925aa1256`
- [case-730269321014e7e1d765](../../../store/cases/case-730269321014e7e1d765/f2182175508ab3b6202fd241541f04e06ce3c88cbc2b172db564f7d39223f256.json) · 结论：recommendation:3, recommendation:4
  卡片版本：`f2182175508ab3b6202fd241541f04e06ce3c88cbc2b172db564f7d39223f256`
- [case-74b07cb94daa311f36b1](../../../store/cases/case-74b07cb94daa311f36b1/5bb959feaa1abd6769e8731f07bef31e6a5398e3ac5e90355eb3dc87716acc03.json) · 结论：recommendation:3
  卡片版本：`5bb959feaa1abd6769e8731f07bef31e6a5398e3ac5e90355eb3dc87716acc03`
- [case-753b41488ff67ec1d068](../../../store/cases/case-753b41488ff67ec1d068/7b7f8965b66bd55f83d5570948b2f319af42dae8b2a7d9b2b67972932d9f7290.json) · 结论：diagnosis, recommendation:3
  卡片版本：`7b7f8965b66bd55f83d5570948b2f319af42dae8b2a7d9b2b67972932d9f7290`
- [case-75784c189c0578d026a6](../../../store/cases/case-75784c189c0578d026a6/18c853894ba255d809590b6977816a87a6ae24a3135025b6bae36c89431db8b1.json) · 结论：recommendation:4
  卡片版本：`18c853894ba255d809590b6977816a87a6ae24a3135025b6bae36c89431db8b1`
- [case-775c2298a494ebceb71c](../../../store/cases/case-775c2298a494ebceb71c/49adcc7a62f3d80bab3759707152d30e8ed03e4868704b24130aad87890ed460.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`49adcc7a62f3d80bab3759707152d30e8ed03e4868704b24130aad87890ed460`
- [case-77e4e8b4e16c3fc8e030](../../../store/cases/case-77e4e8b4e16c3fc8e030/cd53a480c5b1545fd1cd4b722c14670aab97ea9770f0c44c9aafa099ceb0e48f.json) · 结论：recommendation:3
  卡片版本：`cd53a480c5b1545fd1cd4b722c14670aab97ea9770f0c44c9aafa099ceb0e48f`
- [case-7bf95a873445dec38673](../../../store/cases/case-7bf95a873445dec38673/156a4063dcd88cfdd1abc9f4d95bcbc2ff3ee7f2299341ce9a2f768d2e3386b6.json) · 结论：recommendation:3
  卡片版本：`156a4063dcd88cfdd1abc9f4d95bcbc2ff3ee7f2299341ce9a2f768d2e3386b6`
- [case-7d5b3583abd06943248f](../../../store/cases/case-7d5b3583abd06943248f/4940420ef1ea1a18270a221351d6dc3e539bd573cb4b440c535c6c5a84b5461d.json) · 结论：recommendation:5
  卡片版本：`4940420ef1ea1a18270a221351d6dc3e539bd573cb4b440c535c6c5a84b5461d`
- [case-9d3828c851006d29fc06](../../../store/cases/case-9d3828c851006d29fc06/ef2f88e59fd486fdfe039cd6792b58fcb02bfdc1beab427aa1d913b329f18012.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`ef2f88e59fd486fdfe039cd6792b58fcb02bfdc1beab427aa1d913b329f18012`
- [case-cfcb1be64b70e328ad81](../../../store/cases/case-cfcb1be64b70e328ad81/838e9cf00f17a37613f126fd5d0e1cc5b4b2304f6a59b94b6fbf62026f087561.json) · 结论：recommendation:3
  卡片版本：`838e9cf00f17a37613f126fd5d0e1cc5b4b2304f6a59b94b6fbf62026f087561`
- [case-d23537ecc4c87801075a](../../../store/cases/case-d23537ecc4c87801075a/106a520d41fe5ade5716a95762d14efe9408afe630ca45b179912ecb9f57a01e.json) · 结论：recommendation:3
  卡片版本：`106a520d41fe5ade5716a95762d14efe9408afe630ca45b179912ecb9f57a01e`
- [case-d23ab5b7cc8345337d0f](../../../store/cases/case-d23ab5b7cc8345337d0f/acc9be607cf020893d489319d77fef56db0c130f3da31712a5b6294d718f9bba.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`acc9be607cf020893d489319d77fef56db0c130f3da31712a5b6294d718f9bba`
- [case-d5698429a34c85664785](../../../store/cases/case-d5698429a34c85664785/cdfeb294c14a280254fea37778a563799183fd19aadffd6c3e10775ea00878c2.json) · 结论：recommendation:1, recommendation:2
  卡片版本：`cdfeb294c14a280254fea37778a563799183fd19aadffd6c3e10775ea00878c2`
- [case-ddbf301e2e83a466c644](../../../store/cases/case-ddbf301e2e83a466c644/d3779553ba6afcee2548d30c016b933f3f80fdead3f034a8ee6ac36aeaa2eda6.json) · 结论：recommendation:1, recommendation:3
  卡片版本：`d3779553ba6afcee2548d30c016b933f3f80fdead3f034a8ee6ac36aeaa2eda6`
- [case-e5cf1757af22b70346c4](../../../store/cases/case-e5cf1757af22b70346c4/d3e51cafd6846349833f77c0fb4c1123a7f998dc50399ba4725d2a69b59b4eee.json) · 结论：diagnosis, recommendation:2
  卡片版本：`d3e51cafd6846349833f77c0fb4c1123a7f998dc50399ba4725d2a69b59b4eee`
- [case-f4f67940ef03672d639c](../../../store/cases/case-f4f67940ef03672d639c/8b0f8cd0885859dace173e4df8a466bed5c355c4b465ccff0a51bc37428ccbc5.json) · 结论：recommendation:4
  卡片版本：`8b0f8cd0885859dace173e4df8a466bed5c355c4b465ccff0a51bc37428ccbc5`
