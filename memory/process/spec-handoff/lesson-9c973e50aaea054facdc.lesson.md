# 平台差异只收敛确实做不到的那一步：写“无对等”前查证并记录，替代方案只作用于源端同一路径，其余出口、分支与回退照源端保留

ID：`lesson-9c973e50aaea054facdc` · 版本：13

[本主题](index.md)

## 何时使用

规格提取与计划决策阶段，为源端平台专有能力（系统派发入口、商店跳转、系统设置深链、跨应用拉起、设备能力探测、运行时开关、画中画等系统窗口能力、系统取色、后台执行与通知动作），或目标没有现成组件的视觉与交互效果，登记平台差异、skip 或“已批准不可用”时；实现阶段消费这类差异决策时

## 适用情境

源端某条链路里只有个别步骤在目标平台确实做不到（如第三方不能运行时启停 skill、查询任意他包的安装与运行状态），规格或台账却把整条入口判为“无对等”、把按钮出口改成说明文案、把不同探测结果合并成一个分支，或把替代开关接到源开关不影响的路径；计划汇总行把只批给少数能力的降级泛化到其他能力；实现者再把差异决策扩展到决策未列明的行为（如整段富文本链接都不实现）。“已查证”的说法可能没有对应的查询记录，或依据只是本地参考文件检索无命中、凭记忆断言。也包括目标只是没有现成组件或同名 API、可用滚动回调或 Canvas/Path 等通用能力组合实现的效果，被写成“简化为固定形态”；源码自带版本门槛与“不支持时回退”分支的能力被整体删除；源端检测手段在目标没有同名对应，被判定的状态却可以观察；子代理回执标为“存疑”的推断，或上游 skip-list 里的一句“无 API”，被下游升级为定论或改写成“d.ts 无对应条款”的依据。也包括反向情形：SDK 声明里有同名隐式 Want action 常量就写成可映射。

## 例外与边界

- 决策记录明确批准了更大范围的收敛，并写明理由与用户可见影响
- 命中的接口是系统接口（声明标 @systemapi，文档写“此接口为系统接口”）而目标是普通应用（签名配置里应用类型为 hos_normal_app，新建工程默认如此）时，普通应用调用会以 202 失败，DevEco 自带的 public SDK 也不含这些接口：这一步按做不到登记并保留源端的失败回退，不作为“该接口 + 回退”交审批；已弃用或需权限的接口仍按第 2 步交审批

## 原因

“不能动态禁用”推不出“整条入口无对等”，“不能查询他包状态”推不出“不需要商店跳转”，“检测手段没有同名 API”推不出“行为删除”，“没有现成组件或同名 API”也推不出“只能简化”；差异范围一旦写大，下游会照单删掉源端仍可实现的出口、分支和回退，或把开关接到错误路径（关掉开关后前台功能也失效）。未执行的查证、子代理标为存疑的推断和汇总行里的泛化，经过转述都会被后续阶段当作已批准事实。来源中一个应用三处如此：清单声明的贴卡拉起入口被判为无对等、自启动开关改成了前台派发闸门；商店、设置深链与拉起他应用的出口被收敛为说明文本，“有 NFC 无 MFC”与“无 NFC”合并成同一分支；只涉及外跳出口的差异被扩大成正文链接都不实现。另一应用的计划汇总行把仅限认证、广告、微信的降级写成“地图执行已批准不可用”。

## 做法

1. 平台差异只收敛做不到的那一步（如他包状态恒为未知；已知应用是否已装仍可用 bundleManager.canOpenLink 探测它注册的专有 scheme（这个 scheme 要列在 entry 模块 module.json5 的 querySchemes 里，否则抛 17700056；返回的是有没有已装应用能打开这个链接），不算做不到），源端按钮出口与回退链原样保留为“尝试 + 失败回退”（如 market:// 失败转 https 网页、设置子页失败退设置首页、拉起失败静默）；源码自带版本门槛或“不支持时回退”分支的能力，映射为“能力探测 + 原回退”，相关设置项的可用状态绑定探测结果。
2. 写“无对等/HARD-DIV/已查证”前，实际查项目 SDK 的 d.ts（ets/api、hms/ets/api 与 kits 导出，按能力关键词检索）、平台 skills 与能力文档，以及工程内现有的 startAbility、viewData 用法；把检索词、命中模块及其 @since、@deprecated、@systemapi、@permission 标注写进映射行。隐式 Want 的 action 常量（wantConstant 里的动作名）在 d.ts 命中只证明名字存在，推不出有应用接收：判“可映射”以接收方 module.json5 的 skills 声明（bm dump -n 包名）或 aa start 实拉为准；拉不起时改用系统应用实际声明的 action 加 uri scheme（例：不带号码打开拨号盘用 ohos.want.action.viewData + uri 'tel:'，ohos.want.action.dial 在模拟器上没有应用接收），不因常量拉不起就写无对等；没有设备时映射行直接写 viewData 加对应 scheme 的写法并列为设备验证项。只检索了本地参考文档、映射表或凭记忆得出的“没有条目”，记为未查证，不升级为裁剪、HARD-DIV 或替代形态（例：固定桌面快捷方式、geo: 隐式拉起、整应用重启，在公开 SDK 中分别有 productViewManager.requestNewPinShortcut（HarmonyOS 专有接口，5.0.2(14) 起）、bundleManager.canOpenLink（API 12 起，链接的 scheme 要列在 querySchemes 里）、ApplicationContext.restartApp（API 12 起））。查不到就登记待定、交决策关口，不引用未执行的查证。只命中已弃用、仅系统可用或需权限的接口时，在决策中写出风险、失败回退与真机验证项，供审批在“降级”与“该接口 + 回退”之间选择，不写成无对等。实现前拿不到审批结论（如无人值守运行）、任务要求完整复刻、且该接口普通应用可调用时，按“该接口 + 源端回退”实现并登记风险待确认，待批期间不默认落成隐藏开关、写死禁用或静态形态。决策关口收口时核对依据真实存在，并与同类裁决保持一致。
3. 目标只是没有现成组件或同名 API 时，先核对能否用通用能力组合实现（滚动回调加高度动画、Canvas/Path 自绘与动画、锚点加纯计算）；能实现就写成实现项并附源端参数，不登记平台差异。源端判定手段没有同名对应时，先写出用户可观察的条件与效果，再找目标上能观察到同一状态的信号。
4. 子代理回执标为“存疑/待定夺”的平台结论，以及上游 skip-list 或台账里的一句“无 API”，在写入台账、升级为 HARD-DIV 或引作本文依据之前自己补查一次；依据只引用本次实际读到的 d.ts 段落、skill 原文或参考条目，不把转述改写成“d.ts 无对应条款”。
5. 为平台差异设计替代开关或替换探测机制时，先列出源开关、源判据实际影响的路径与各返回分支的副作用；替代只作用于同一路径，只换判据、不合并分支，并在差异条目与验收中写明哪些路径不受影响。
6. 计划或台账写“执行已批准不可用 UX”一类汇总前，逐项核对所引决策是否覆盖该能力；不在内的单列为接入任务或待批决策。
7. 实现者只按差异条目列明的出口收敛；条目没覆盖的行为照源端实现，确需降级时登记为显式偏离或占位，不写成已实现。收到与源端基类行为冲突的开关接口位（如源端无条件开启前台派发，接口却要求按开关注册）时，回报规格冲突。差异决策的前提可以就地核对时（手边 SDK 声明里查得到所称不存在的接口，或理由只有成本、复杂度），回报决策冲突，不照写恒定状态、无效设置行或最小降级。

来源支持：41 张卡 · 已知 10 次迁移（部分未记录） · 已知 10 个应用（部分未记录）

## 来源（按需复核）

- [case-01833db0536ba02ed2ce](../../../store/cases/case-01833db0536ba02ed2ce/7a02c8c38c786a5601212c700b15bb79db1060330d07c98f3d67d56334306827.json) · 结论：recommendation:1
  卡片版本：`7a02c8c38c786a5601212c700b15bb79db1060330d07c98f3d67d56334306827`
- [case-13a3a4af9e2a9ec10691](../../../store/cases/case-13a3a4af9e2a9ec10691/8ae0e940feac56ae6b9abb93342406c1bbcd0f6eb9f716d6da4ab85e756d9a7f.json) · 结论：diagnosis, recommendation:2
  卡片版本：`8ae0e940feac56ae6b9abb93342406c1bbcd0f6eb9f716d6da4ab85e756d9a7f`
- [case-23fef28cc3019157e2a3](../../../store/cases/case-23fef28cc3019157e2a3/58512f57ca4eabd94fb0f089e03143648278846290ca31182aface8be04c2cd8.json) · 结论：diagnosis, recommendation:3
  卡片版本：`58512f57ca4eabd94fb0f089e03143648278846290ca31182aface8be04c2cd8`
- [case-29db923e9cadbe8ce53c](../../../store/cases/case-29db923e9cadbe8ce53c/46f6f489418ce4c8d160b55976edf54296dd1fbea0fa7650534a02b5bc0036c9.json) · 结论：recommendation:3
  卡片版本：`46f6f489418ce4c8d160b55976edf54296dd1fbea0fa7650534a02b5bc0036c9`
- [case-3179b80acdad77d3b039](../../../store/cases/case-3179b80acdad77d3b039/9094b1bd0a95ffcede65a52cee03a7077db32bae0f8a4e3d961412822a7b5a70.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`9094b1bd0a95ffcede65a52cee03a7077db32bae0f8a4e3d961412822a7b5a70`
- [case-33b4b9ce51ba471ee770](../../../store/cases/case-33b4b9ce51ba471ee770/3e5fb49cf828386fb666c83a819e5efcf272bb5b8e27be6c2dd1514a4e8b2a6b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`3e5fb49cf828386fb666c83a819e5efcf272bb5b8e27be6c2dd1514a4e8b2a6b`
- [case-3b8b620c1c7fa2848a34](../../../store/cases/case-3b8b620c1c7fa2848a34/8f4ccc89c925d1946e75c49339a8eebe2ec2feed5ce4cdd4cdc5a3d0ee059eee.json) · 结论：recommendation:5
  卡片版本：`8f4ccc89c925d1946e75c49339a8eebe2ec2feed5ce4cdd4cdc5a3d0ee059eee`
- [case-435c6a7ea6814b1173c2](../../../store/cases/case-435c6a7ea6814b1173c2/b3a911bdba5c9e23b3458b69edc2836566c37e59a73ce247ba8605ff74ae5dde.json) · 结论：diagnosis, recommendation:4
  卡片版本：`b3a911bdba5c9e23b3458b69edc2836566c37e59a73ce247ba8605ff74ae5dde`
- [case-45230e39613edd881823](../../../store/cases/case-45230e39613edd881823/e2b43bb1161ddb4e4cc752c5c779c5b029c5900b74ab4df46608ed55fbfd390a.json) · 结论：recommendation:2
  卡片版本：`e2b43bb1161ddb4e4cc752c5c779c5b029c5900b74ab4df46608ed55fbfd390a`
- [case-62496cc8ec78e4dd1f7c](../../../store/cases/case-62496cc8ec78e4dd1f7c/eaaeefec5aa41217e9e4fc3b5b858f3fed2d49aecbb632a42b519495ce5714e6.json) · 结论：diagnosis, recommendation:3
  卡片版本：`eaaeefec5aa41217e9e4fc3b5b858f3fed2d49aecbb632a42b519495ce5714e6`
- [case-6582e6c5e66cee6e4cc9](../../../store/cases/case-6582e6c5e66cee6e4cc9/58aa2f227edfa23651e1677d54c1068bc016e750ea4a6b8c51b9c21ca802e795.json) · 结论：recommendation:1
  卡片版本：`58aa2f227edfa23651e1677d54c1068bc016e750ea4a6b8c51b9c21ca802e795`
- [case-6984b2614fabe391f2e7](../../../store/cases/case-6984b2614fabe391f2e7/d1aabfa58b30a3c18124294a2ad58b47e99f3827c9eeea3226eebfadb32ff9c1.json) · 结论：recommendation:1
  卡片版本：`d1aabfa58b30a3c18124294a2ad58b47e99f3827c9eeea3226eebfadb32ff9c1`
- [case-6d4a9f4b0f33344255c3](../../../store/cases/case-6d4a9f4b0f33344255c3/d8d6fbf3c835d6513e9a06b97913bce715b317c79c5d5fcc06ee018925aa1256.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d8d6fbf3c835d6513e9a06b97913bce715b317c79c5d5fcc06ee018925aa1256`
- [case-6de477169043045cf65f](../../../store/cases/case-6de477169043045cf65f/79bee1a310b756febbf8f313de783766245e1ad7ec30c8c1c7a891fdd047a351.json) · 结论：diagnosis
  卡片版本：`79bee1a310b756febbf8f313de783766245e1ad7ec30c8c1c7a891fdd047a351`
- [case-730269321014e7e1d765](../../../store/cases/case-730269321014e7e1d765/f2182175508ab3b6202fd241541f04e06ce3c88cbc2b172db564f7d39223f256.json) · 结论：recommendation:1
  卡片版本：`f2182175508ab3b6202fd241541f04e06ce3c88cbc2b172db564f7d39223f256`
- [case-7456fcf259be55a8834b](../../../store/cases/case-7456fcf259be55a8834b/4d1a1bdcbcb7fbbca98a61ccf3bad8d09b1804a55b4fa8320a81aeee01952a4c.json) · 结论：recommendation:3
  卡片版本：`4d1a1bdcbcb7fbbca98a61ccf3bad8d09b1804a55b4fa8320a81aeee01952a4c`
- [case-76fcde297f6a5406e58f](../../../store/cases/case-76fcde297f6a5406e58f/86f52463cb7b583f8cba5bbf5e69fad564f88ac66b7ba9c1d7620f91d2649034.json) · 结论：recommendation:4, recommendation:5
  卡片版本：`86f52463cb7b583f8cba5bbf5e69fad564f88ac66b7ba9c1d7620f91d2649034`
- [case-7d2130916d6ea67581fc](../../../store/cases/case-7d2130916d6ea67581fc/ce8b0f781197c61dabd1ecd00536e29c8de100fcc513b51ab15cd6e860d635cd.json) · 结论：recommendation:2
  卡片版本：`ce8b0f781197c61dabd1ecd00536e29c8de100fcc513b51ab15cd6e860d635cd`
- [case-7e6984a7fa6d5845737b](../../../store/cases/case-7e6984a7fa6d5845737b/98a26ca547fd9a5989af55e5c2126a2731c09a03735b909f76185cb5ea098af1.json) · 结论：diagnosis, recommendation:3
  卡片版本：`98a26ca547fd9a5989af55e5c2126a2731c09a03735b909f76185cb5ea098af1`
- [case-7f8dcb2d9341693d1225](../../../store/cases/case-7f8dcb2d9341693d1225/1662384d82611055ab59ca99bd3cfeb376a25f2adde9b71ee552f5c40c0b9479.json) · 结论：diagnosis, recommendation:1
  卡片版本：`1662384d82611055ab59ca99bd3cfeb376a25f2adde9b71ee552f5c40c0b9479`
- [case-8b307e33adf3d2817a04](../../../store/cases/case-8b307e33adf3d2817a04/1c10bf51ba7fd3df718b25b0dff68cef3c25c4298a3f469cdb39b1f2f4a69342.json) · 结论：recommendation:2, recommendation:5
  卡片版本：`1c10bf51ba7fd3df718b25b0dff68cef3c25c4298a3f469cdb39b1f2f4a69342`
- [case-8e426a5be8a17ead231c](../../../store/cases/case-8e426a5be8a17ead231c/19f5d40e6d081bd98f8e15fa38d652eb32f87e87380a5d48b7d4c7974e0d9507.json) · 结论：recommendation:1, recommendation:4
  卡片版本：`19f5d40e6d081bd98f8e15fa38d652eb32f87e87380a5d48b7d4c7974e0d9507`
- [case-a78ca40d4f9b42be76bb](../../../store/cases/case-a78ca40d4f9b42be76bb/eefe330ca72a68beb61c7340e7f2b84c016db99205173dc5897649ba494350b8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`eefe330ca72a68beb61c7340e7f2b84c016db99205173dc5897649ba494350b8`
- [case-ac823e7436e1b08612ba](../../../store/cases/case-ac823e7436e1b08612ba/74b99eccad0128fe68e01d0a8e7f20747fc7e5150a71c3c3d6d8529e643ae608.json) · 结论：recommendation:1
  卡片版本：`74b99eccad0128fe68e01d0a8e7f20747fc7e5150a71c3c3d6d8529e643ae608`
- [case-ae27bd276de9d0848231](../../../store/cases/case-ae27bd276de9d0848231/8bc188d743e73e1ad13e88ab82aaffd14c700005185a0e1d1a46ce302bf714f9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`8bc188d743e73e1ad13e88ab82aaffd14c700005185a0e1d1a46ce302bf714f9`
- [case-afdbd167c4e9e6a4d615](../../../store/cases/case-afdbd167c4e9e6a4d615/d1d86c90f8d619d6e834c572cf464106d9afb833133678fdefd671ce1e4dc25b.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d1d86c90f8d619d6e834c572cf464106d9afb833133678fdefd671ce1e4dc25b`
- [case-ba512c7463e6266fcd53](../../../store/cases/case-ba512c7463e6266fcd53/0eec90c264a9ee47f55f99ceb23bd9cc161ed95a4df7ad3bc947a9f2458f3c94.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0eec90c264a9ee47f55f99ceb23bd9cc161ed95a4df7ad3bc947a9f2458f3c94`
- [case-be7b7d8c0f800cf4758f](../../../store/cases/case-be7b7d8c0f800cf4758f/446d5d0fdac36ac581aa52a71ac43429b51730c4bbf32bc14b7893d9728e1910.json) · 结论：diagnosis, recommendation:2
  卡片版本：`446d5d0fdac36ac581aa52a71ac43429b51730c4bbf32bc14b7893d9728e1910`
- [case-be892688a05d8782271e](../../../store/cases/case-be892688a05d8782271e/e50ba587fde096e49ca213ce9fdc80fcef4e8b56e9c963142fe0b91cba498590.json) · 结论：recommendation:3
  卡片版本：`e50ba587fde096e49ca213ce9fdc80fcef4e8b56e9c963142fe0b91cba498590`
- [case-cbf23fa7a4ed42d37671](../../../store/cases/case-cbf23fa7a4ed42d37671/013cd380d9b960960e0324ba47c3ded29ff1c38c07462148d2f5ea8287de1e6c.json) · 结论：diagnosis, recommendation:1
  卡片版本：`013cd380d9b960960e0324ba47c3ded29ff1c38c07462148d2f5ea8287de1e6c`
- [case-d2af95bbdf5a9de4175f](../../../store/cases/case-d2af95bbdf5a9de4175f/5dfc2f09abdf556310f62eea6dbfdcb106136c00d251ed5452da623f27393f7c.json) · 结论：diagnosis, recommendation:2
  卡片版本：`5dfc2f09abdf556310f62eea6dbfdcb106136c00d251ed5452da623f27393f7c`
- [case-d923c5dbfc1e66ce5f8b](../../../store/cases/case-d923c5dbfc1e66ce5f8b/8069653ed825d1b2ca6c23c7e969de6a54e40c58212b61d486391bac8a50f27c.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`8069653ed825d1b2ca6c23c7e969de6a54e40c58212b61d486391bac8a50f27c`
- [case-d9c2b75062eb57796ca2](../../../store/cases/case-d9c2b75062eb57796ca2/96d5358a83bb1a75c97ab269ab0b79768a1689f9c3887d6765e3e913c3ad55b7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`96d5358a83bb1a75c97ab269ab0b79768a1689f9c3887d6765e3e913c3ad55b7`
- [case-e3890fc127178f7ced38](../../../store/cases/case-e3890fc127178f7ced38/425fde5e1cc68c72efe8d362cddcfe26f28056c61deeed70a132dbb1cd4a399b.json) · 结论：diagnosis, recommendation:2
  卡片版本：`425fde5e1cc68c72efe8d362cddcfe26f28056c61deeed70a132dbb1cd4a399b`
- [case-e3b46429c412648bcb61](../../../store/cases/case-e3b46429c412648bcb61/07589820cfb607e704fe6bd4fd80fc59b05729575c38e1aecae968224162470a.json) · 结论：diagnosis, recommendation:2
  卡片版本：`07589820cfb607e704fe6bd4fd80fc59b05729575c38e1aecae968224162470a`
- [case-e5655934c3f8870c44d9](../../../store/cases/case-e5655934c3f8870c44d9/9aa7e5dd8e6bffb1b4352f368414250a8adbd5ca2144582e5d2701a2d2331386.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`9aa7e5dd8e6bffb1b4352f368414250a8adbd5ca2144582e5d2701a2d2331386`
- [case-ea77ad96a8fa0f09fbc8](../../../store/cases/case-ea77ad96a8fa0f09fbc8/843a831af763bca2ee05c95571c62e1e8d1e8e86674d0c54821f9fc25d99f77f.json) · 结论：recommendation:2, recommendation:5
  卡片版本：`843a831af763bca2ee05c95571c62e1e8d1e8e86674d0c54821f9fc25d99f77f`
- [case-ef167da8e80990c31714](../../../store/cases/case-ef167da8e80990c31714/600acaa8b7cdf0d7866cac29e97848b4ca9e24b769a5062e2122c83140d2af3f.json) · 结论：recommendation:2
  卡片版本：`600acaa8b7cdf0d7866cac29e97848b4ca9e24b769a5062e2122c83140d2af3f`
- [case-f3d590ba381f544833aa](../../../store/cases/case-f3d590ba381f544833aa/19f3afb0e8534f315d81484a3eb873f70c84ce7750599293ed21b31c96e22eae.json) · 结论：recommendation:1
  卡片版本：`19f3afb0e8534f315d81484a3eb873f70c84ce7750599293ed21b31c96e22eae`
- [case-f4fef12b5d994df457b2](../../../store/cases/case-f4fef12b5d994df457b2/c566a646dcef7a8830e33499033638c0bcbd8f91937b72bf0816c5f88896b587.json) · 结论：diagnosis, recommendation:1
  卡片版本：`c566a646dcef7a8830e33499033638c0bcbd8f91937b72bf0816c5f88896b587`
- [case-fce6d843082e38a26802](../../../store/cases/case-fce6d843082e38a26802/4660d5e6e284d42da3d4405cd3c3bb56edc98450408f8bc4d68b433b70de9a99.json) · 结论：diagnosis, recommendation:2
  卡片版本：`4660d5e6e284d42da3d4405cd3c3bb56edc98450408f8bc4d68b433b70de9a99`
