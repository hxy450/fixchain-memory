# 要靠其他文件或任务补实现的功能，登记成带负责方、验证方式和源端确定值的移交项，不只写在注释或动作摘要里

ID：`lesson-4f81eeea17b94190c2de` · 版本：25

[本主题](index.md)

## 何时使用

页面转换、切片实现、基础设施实现或接线阶段，本文件的功能需要别的文件补调用点、或要由后续步骤补值才完整时（包括留下前向引用、TODO 占位、需要在入口调用的初始化函数），以及读到上游留给本文件的移交说明时；以及修复轮核出、但决定本轮不修的相邻偏差时

## 适用情境

写码者确认某项行为在当前文件里无法闭合（例如非入口组件的平台回调要由入口页转发、宿主回调留给接线切片、脚手架身份值留给后续步骤、新建的 init 要由入口调用、UI 转换阶段先留业务占位），工程提供了移交登记约定（如带 owner/what/verify 的 HANDOFF 标记、前向引用登记表、返回信封中的字段）；或接线者在上游文件头读到要求本文件转发的说明。也包括写者读到源端宿主或子类对共享组件的改写、自己不能改共享文件，只在转换报告里记“保真缺口”；以及 UI 阶段规格写明交互留给后续切片，写者准备照兄弟页写成真实但不符合源端的实现。

## 原因

文件头注释和报告里的开放问题不进入任何检查：编译、结构审计都会放行，后续编排与复核也容易按“已处理”理解；登记只写动作摘要时，写前已读到的源端细节在交接中丢失，接手者只能猜。来源中页面转换者已从 SDK 注释核到平台限制，也起草了指向壳页切片的移交，落盘时删掉，只留文件头说明；资源任务在返回里只写“归属后续步骤”；另一应用里转换者读到了更新卡的确切网址、克隆名的本地化后缀和“以编辑草稿为克隆内容”，登记只写“更新卡外链”“复制并重建列表栈”，接手者没读源码，写了猜测的网址和按持久化数据、原名克隆。第三个应用里，网络层实现者写了必须在入口调用的 init，回报却写“无待接线项”；UI 转换留下的 TODO 只写了调用名，写引导完成标记和失败提示这两项在交接中丢失。另一应用中，UI 转换者读到容器按持久化的选中项恢复当前页、切页时回写选中项，却只留下只含 P-ID 的前向钩子，接线者照钩子名接线，恢复与回写都丢了；另一转换者把选城后回天气 Tab、列表为空进入添加页也只登记为槽名。另一应用的修复轮读到源端省份门控，把无条件调用列为既有偏差，却以“不在本轮范围”保留且未登记；上下文压缩后这条判断丢失，后续诊断把同一问题误判为服务端故障。

## 做法

1. 按工程的移交约定登记：写明负责方（具体切片或阶段）、要补什么、如何验证；验证断言难写时改用切片级断言（如 slice:N），移交本身保留。 负责方必须在计划账本中确有对应 Step、wires 或工件：resolve_by 不沿用派工前缀里的切片编号，也不指向计划中只做 stub、没有 wires 的切片；拿不准就先读目标切片计划。
2. 登记里写入已读到的源端确定值与出处：网址、常量、比较符、参数来源（持久化值还是编辑草稿）、字段变换、完成后的导航（延后的跳转写明规格导航表或源端 Intent 给出的目标页，不只登记触发事件名）；UI 转换阶段先留业务占位时，TODO 里写清源端完整的成功与失败动作（写标记、跳转、关页、失败提示），只写调用名不够。
3. 按分工保留应由别人处理的值时，在返回里逐项列出保留的键或片段，以及应接手的步骤；新建的初始化函数需要在入口调用而本任务不能改入口时，列出文件、生命周期方法和调用语句，不写“无前向引用”。
4. 接线时读到上游文件要求本文件转发或补调用点，就在本文件实现；派工不允许或实现不了时作为阻塞项上报。接手者从登记里取不到确切值时，打开出处源码取值，取不到就登记缺口，不写推测值。
5. 派工只允许写本文件、而源端依赖的共享组件或工具还没有目标文件时，在本文件按源实现等价逻辑并登记待收敛项（指向将来的共享实现与负责切片），或登记前向引用交给后续切片；不要静默省略，也不让未登记的页内实现留到交付。
6. 修复轮核出、但本轮不修的相邻偏差，当轮写入持久的偏差台账（如迁移报告的“已知未修偏差”），写明源端条件与文件位置；不只留在思考或会话上下文里，压缩会丢掉这类判断。
7. 当场做不完的源行为登记为占位，不只写进报告的“保真缺口”；UI 阶段规格写明交互留给后续切片时登记占位，不照兄弟页写成与源端不符的真实实现。

来源支持：60 张卡 · 已知 25 次迁移（部分未记录） · 已知 24 个应用（部分未记录）

## 来源（按需复核）

- [case-036361d8949e7daf5247](../../../store/cases/case-036361d8949e7daf5247/5136d94c355848b625904c0eeca5147e454c4f88f0617d2ee177c69990402460.json) · 结论：recommendation:1
  卡片版本：`5136d94c355848b625904c0eeca5147e454c4f88f0617d2ee177c69990402460`
- [case-07655e78d2a5ab769146](../../../store/cases/case-07655e78d2a5ab769146/79cc86b5277016efef406f55470e19ce8585afaec066e43732a8c9a95f9a2fbb.json) · 结论：recommendation:3
  卡片版本：`79cc86b5277016efef406f55470e19ce8585afaec066e43732a8c9a95f9a2fbb`
- [case-0ac442a09e1e8ee36a8a](../../../store/cases/case-0ac442a09e1e8ee36a8a/3c130ad91883c60c866c4e5446ed550390b3163afa3320430ff3d332ed1230b2.json) · 结论：recommendation:1
  卡片版本：`3c130ad91883c60c866c4e5446ed550390b3163afa3320430ff3d332ed1230b2`
- [case-0e1c89bae03efb526afa](../../../store/cases/case-0e1c89bae03efb526afa/be0073066d18ccd9a8cee60238cd8565614e5b35af89652a78cff7252b2409bd.json) · 结论：diagnosis, recommendation:1
  卡片版本：`be0073066d18ccd9a8cee60238cd8565614e5b35af89652a78cff7252b2409bd`
- [case-11ff372c001b24f1dce2](../../../store/cases/case-11ff372c001b24f1dce2/1c1dc43fc5c53a3e23a19d186b130b5f1f50b3d56461c1b5b2a4995d6efa447a.json) · 结论：recommendation:3
  卡片版本：`1c1dc43fc5c53a3e23a19d186b130b5f1f50b3d56461c1b5b2a4995d6efa447a`
- [case-1446bd8a3fc8a14b0a94](../../../store/cases/case-1446bd8a3fc8a14b0a94/9c4f346ea40e7df09caf7f064fe1c85a0002dedb38148f7a0ef5bcfb8f6f8c0c.json) · 结论：recommendation:4
  卡片版本：`9c4f346ea40e7df09caf7f064fe1c85a0002dedb38148f7a0ef5bcfb8f6f8c0c`
- [case-1cad884865343910ce02](../../../store/cases/case-1cad884865343910ce02/a212cb08c7f72548e4d1483b5d65e9a8b6fc7b561263a9c8620aacd3a4e4cc17.json) · 结论：recommendation:2
  卡片版本：`a212cb08c7f72548e4d1483b5d65e9a8b6fc7b561263a9c8620aacd3a4e4cc17`
- [case-1f17a64b74c60410dad7](../../../store/cases/case-1f17a64b74c60410dad7/7db7eae3c45d8b82eb78ab2baee3175ff6bede03957d1fd00942ca5f0bc3e055.json) · 结论：recommendation:2
  卡片版本：`7db7eae3c45d8b82eb78ab2baee3175ff6bede03957d1fd00942ca5f0bc3e055`
- [case-2880da61086b19aff2a4](../../../store/cases/case-2880da61086b19aff2a4/56dfc636e5441b049f277a0ae11bd212b75fe1cba9c51c4a79e52b2e86c172cf.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`56dfc636e5441b049f277a0ae11bd212b75fe1cba9c51c4a79e52b2e86c172cf`
- [case-2906493a39c662495a11](../../../store/cases/case-2906493a39c662495a11/74edaa1f7f5898d33c41ffa2fa9cdd27961fe25009bdbfdfb5ddcec07c2fce5b.json) · 结论：recommendation:5
  卡片版本：`74edaa1f7f5898d33c41ffa2fa9cdd27961fe25009bdbfdfb5ddcec07c2fce5b`
- [case-2b9869554cf9027174a0](../../../store/cases/case-2b9869554cf9027174a0/4388742f8dcbec477f7498254f2bb634ebc0aa7b3b8d2a7372534bd0afc4fae1.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`4388742f8dcbec477f7498254f2bb634ebc0aa7b3b8d2a7372534bd0afc4fae1`
- [case-3094b57f19bdd601c03e](../../../store/cases/case-3094b57f19bdd601c03e/80916cf4d6a529c432844f744680880a5f8f130eac2271998878fdc2a434cae9.json) · 结论：recommendation:3
  卡片版本：`80916cf4d6a529c432844f744680880a5f8f130eac2271998878fdc2a434cae9`
- [case-324372adb5097a6c88b3](../../../store/cases/case-324372adb5097a6c88b3/cbbcf0d65953076e1db45b4bcbabcfa787daf56aa3eb37da54b065b6aea1c7c6.json) · 结论：diagnosis, recommendation:3
  卡片版本：`cbbcf0d65953076e1db45b4bcbabcfa787daf56aa3eb37da54b065b6aea1c7c6`
- [case-32570cff5b745932af47](../../../store/cases/case-32570cff5b745932af47/7e9be4581b3c7159372a290635dc3cbfed18d80c8db849c35efeb54ab8590097.json) · 结论：diagnosis, recommendation:2
  卡片版本：`7e9be4581b3c7159372a290635dc3cbfed18d80c8db849c35efeb54ab8590097`
- [case-37a2c6aacb67d1fc0aee](../../../store/cases/case-37a2c6aacb67d1fc0aee/d12e713e01494c19ba614a71b88df9c46faa755923ff0c12e8cc2a462fb3b813.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`d12e713e01494c19ba614a71b88df9c46faa755923ff0c12e8cc2a462fb3b813`
- [case-3ac97ead1c295078ea71](../../../store/cases/case-3ac97ead1c295078ea71/a38638fb508c4c21fef385ceb00a737d3c0f1e7cda211fe2d562f7b8377e3b35.json) · 结论：recommendation:3
  卡片版本：`a38638fb508c4c21fef385ceb00a737d3c0f1e7cda211fe2d562f7b8377e3b35`
- [case-3ca3658855acd903c4ca](../../../store/cases/case-3ca3658855acd903c4ca/b8e36b76fd007279b1af9e21164d6aa27f19394378a3a9d9044547b86377e992.json) · 结论：recommendation:5
  卡片版本：`b8e36b76fd007279b1af9e21164d6aa27f19394378a3a9d9044547b86377e992`
- [case-3d7b09d9d829b0743a85](../../../store/cases/case-3d7b09d9d829b0743a85/d373e0f9c880b6dc84231e187f99ffe01e89e2a2ee6cfe3e923e439ffed3be98.json) · 结论：recommendation:2
  卡片版本：`d373e0f9c880b6dc84231e187f99ffe01e89e2a2ee6cfe3e923e439ffed3be98`
- [case-4171cd43bbb420b4ee40](../../../store/cases/case-4171cd43bbb420b4ee40/574fc811778e6ff106cfb6fe8b0e8f8736dad7a59807d83befdf66f19d8a5cf3.json) · 结论：recommendation:3, recommendation:4
  卡片版本：`574fc811778e6ff106cfb6fe8b0e8f8736dad7a59807d83befdf66f19d8a5cf3`
- [case-427ddd9d39a7b60578e1](../../../store/cases/case-427ddd9d39a7b60578e1/00335f2187e19515eabce137bbb0799d0491cacd12953493cda1fb72be247fc2.json) · 结论：recommendation:2
  卡片版本：`00335f2187e19515eabce137bbb0799d0491cacd12953493cda1fb72be247fc2`
- [case-47b9e1107e4e4ecd40bd](../../../store/cases/case-47b9e1107e4e4ecd40bd/8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b.json) · 结论：recommendation:6
  卡片版本：`8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b`
- [case-4ecfc0b10264caacad49](../../../store/cases/case-4ecfc0b10264caacad49/b109c4490cee5f25a0a91cc282208d7104b806fc9da6a4f1ce4890feba1e42f6.json) · 结论：diagnosis, recommendation:1
  卡片版本：`b109c4490cee5f25a0a91cc282208d7104b806fc9da6a4f1ce4890feba1e42f6`
- [case-56249562721f5dc59148](../../../store/cases/case-56249562721f5dc59148/884cfa7f8db97cbff91358de1e746c45b35bccb1aca2d79d9364be3a08901ca6.json) · 结论：recommendation:2
  卡片版本：`884cfa7f8db97cbff91358de1e746c45b35bccb1aca2d79d9364be3a08901ca6`
- [case-563e07794de1cbabd8ca](../../../store/cases/case-563e07794de1cbabd8ca/d02a26472e0da8a5084ed8f01fb6d342815d7e67b6df19cfcbe86a094e8a532f.json) · 结论：recommendation:2
  卡片版本：`d02a26472e0da8a5084ed8f01fb6d342815d7e67b6df19cfcbe86a094e8a532f`
- [case-5955d25895cbd250bbde](../../../store/cases/case-5955d25895cbd250bbde/802ed9d4043dd2f717da95b320d8efffaeba8e04771ef26d29ac7feb9e66a42e.json) · 结论：recommendation:1
  卡片版本：`802ed9d4043dd2f717da95b320d8efffaeba8e04771ef26d29ac7feb9e66a42e`
- [case-5adb6490bc5235457b83](../../../store/cases/case-5adb6490bc5235457b83/becb3ccd155516241121b5392c6057f3d8d7198342c337e5f7281837fbf68e71.json) · 结论：diagnosis, recommendation:1
  卡片版本：`becb3ccd155516241121b5392c6057f3d8d7198342c337e5f7281837fbf68e71`
- [case-5dc757ad90507a893798](../../../store/cases/case-5dc757ad90507a893798/a08fd67b83c0db6f60d5f916d7840680569309ad986fedf521222f4d718d0ae3.json) · 结论：recommendation:3
  卡片版本：`a08fd67b83c0db6f60d5f916d7840680569309ad986fedf521222f4d718d0ae3`
- [case-5e250111257a35bc9558](../../../store/cases/case-5e250111257a35bc9558/169d4323b9ab4c1fd75f4a8ac8ac27a278814e8b043e90c7be96df05c1481628.json) · 结论：recommendation:1
  卡片版本：`169d4323b9ab4c1fd75f4a8ac8ac27a278814e8b043e90c7be96df05c1481628`
- [case-626f513f0b530d04e7e1](../../../store/cases/case-626f513f0b530d04e7e1/1b3032f7a77f1f1fd2182d636f9157835e73939cab02d66ceb9e50c18bdea727.json) · 结论：recommendation:2
  卡片版本：`1b3032f7a77f1f1fd2182d636f9157835e73939cab02d66ceb9e50c18bdea727`
- [case-64c8bd68e3bebd236c4d](../../../store/cases/case-64c8bd68e3bebd236c4d/1f7c43ca4540e2e6bcb06efa7a95660aa150e547c563040522b473018ed44a9c.json) · 结论：recommendation:3
  卡片版本：`1f7c43ca4540e2e6bcb06efa7a95660aa150e547c563040522b473018ed44a9c`
- [case-6a151adf8c9ef6edec07](../../../store/cases/case-6a151adf8c9ef6edec07/47d584075b206f2a7a3af47cf4d4c45aa08f8dc39e94f3d5423130918d9d3732.json) · 结论：diagnosis, recommendation:3
  卡片版本：`47d584075b206f2a7a3af47cf4d4c45aa08f8dc39e94f3d5423130918d9d3732`
- [case-74192ad19ea88a31750b](../../../store/cases/case-74192ad19ea88a31750b/5bcb97e88bc3ceb91e13241e5fa63db5605752d15c92ffa4b4da687179d324a1.json) · 结论：recommendation:1
  卡片版本：`5bcb97e88bc3ceb91e13241e5fa63db5605752d15c92ffa4b4da687179d324a1`
- [case-76fcde297f6a5406e58f](../../../store/cases/case-76fcde297f6a5406e58f/86f52463cb7b583f8cba5bbf5e69fad564f88ac66b7ba9c1d7620f91d2649034.json) · 结论：recommendation:4
  卡片版本：`86f52463cb7b583f8cba5bbf5e69fad564f88ac66b7ba9c1d7620f91d2649034`
- [case-7aad6dd3649e8ed51a17](../../../store/cases/case-7aad6dd3649e8ed51a17/b3f1ed89764154660bb5db3d8838be612c90467d2391ed25afcfcf39469ca448.json) · 结论：recommendation:1
  卡片版本：`b3f1ed89764154660bb5db3d8838be612c90467d2391ed25afcfcf39469ca448`
- [case-7b64dd743c1260eb910f](../../../store/cases/case-7b64dd743c1260eb910f/7f0190cc5271245273bc98c6b6bd0ab4dba9fdb5a16bb4a39da58362fa6d6a58.json) · 结论：recommendation:3
  卡片版本：`7f0190cc5271245273bc98c6b6bd0ab4dba9fdb5a16bb4a39da58362fa6d6a58`
- [case-8128c57ee5fb2e4f49d1](../../../store/cases/case-8128c57ee5fb2e4f49d1/2d311b6ded4f7bab98eb58a772af3332ed111ab1f877fdd07ad07dd44da92bc4.json) · 结论：recommendation:3
  卡片版本：`2d311b6ded4f7bab98eb58a772af3332ed111ab1f877fdd07ad07dd44da92bc4`
- [case-84c377da0f0a88ea9762](../../../store/cases/case-84c377da0f0a88ea9762/9ba5ef9e82b8ebf7e5562da68d8cf5be60ad128c076bce0ba975a34bbd9a348e.json) · 结论：recommendation:3, recommendation:4
  卡片版本：`9ba5ef9e82b8ebf7e5562da68d8cf5be60ad128c076bce0ba975a34bbd9a348e`
- [case-8555b02fdd531952938b](../../../store/cases/case-8555b02fdd531952938b/544a2e7d4cee5012d3e5b352be5868f55e5a9ac940a7cd5248b4f3e6893bb8a1.json) · 结论：recommendation:1
  卡片版本：`544a2e7d4cee5012d3e5b352be5868f55e5a9ac940a7cd5248b4f3e6893bb8a1`
- [case-85c033903030498c795d](../../../store/cases/case-85c033903030498c795d/0e756fa53c463beeedb1a8d1e5b86982f9df2b698c3d31d761f93770c8abfcee.json) · 结论：recommendation:1
  卡片版本：`0e756fa53c463beeedb1a8d1e5b86982f9df2b698c3d31d761f93770c8abfcee`
- [case-8ba2ef4968af6a0f23e5](../../../store/cases/case-8ba2ef4968af6a0f23e5/ce9d0b3cda544b96c84845a1c31b1ec8e66074220946f2711dd58a21ccc3690d.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ce9d0b3cda544b96c84845a1c31b1ec8e66074220946f2711dd58a21ccc3690d`
- [case-8ffd5b5f684871fbeb3a](../../../store/cases/case-8ffd5b5f684871fbeb3a/d3414f972ce812d635af879a5eac926152b161ee86161a11027cb8b1234982f6.json) · 结论：recommendation:2
  卡片版本：`d3414f972ce812d635af879a5eac926152b161ee86161a11027cb8b1234982f6`
- [case-90117ca805576dda1534](../../../store/cases/case-90117ca805576dda1534/cceaa6d8c5ed7b3674e017af1b44cd8c1478d221694e234785b3554e9181af5d.json) · 结论：recommendation:4
  卡片版本：`cceaa6d8c5ed7b3674e017af1b44cd8c1478d221694e234785b3554e9181af5d`
- [case-944700c076cd7d788e29](../../../store/cases/case-944700c076cd7d788e29/ffc4b361d9736b039918193671aa51ecd41b0d5cd383a35472f7a187832001d8.json) · 结论：diagnosis, recommendation:2
  卡片版本：`ffc4b361d9736b039918193671aa51ecd41b0d5cd383a35472f7a187832001d8`
- [case-9618601c4a21f2f18560](../../../store/cases/case-9618601c4a21f2f18560/bfd44e289b1f5b8a3d2fea2174744f654bd975029efa95869d094ba72c1bfebc.json) · 结论：recommendation:4
  卡片版本：`bfd44e289b1f5b8a3d2fea2174744f654bd975029efa95869d094ba72c1bfebc`
- [case-961a7095529d50ac9478](../../../store/cases/case-961a7095529d50ac9478/5bded6f6022b354f513666b09627cbdc6617b1a7c53e305c65af4c319842de80.json) · 结论：recommendation:3
  卡片版本：`5bded6f6022b354f513666b09627cbdc6617b1a7c53e305c65af4c319842de80`
- [case-9720ed67e580c21dbd65](../../../store/cases/case-9720ed67e580c21dbd65/50d11f011163afd94ae7289293377f75c64cca3f34eaa139f7965c293cf4d4c1.json) · 结论：recommendation:2
  卡片版本：`50d11f011163afd94ae7289293377f75c64cca3f34eaa139f7965c293cf4d4c1`
- [case-97e280ce0a8ddc7a54a1](../../../store/cases/case-97e280ce0a8ddc7a54a1/1be56a56a659c58f1b4fff29a53d15b17915fc599a6e719ba3fcf3694ff39bc9.json) · 结论：recommendation:2
  卡片版本：`1be56a56a659c58f1b4fff29a53d15b17915fc599a6e719ba3fcf3694ff39bc9`
- [case-9d195db79dc4cccc7d1a](../../../store/cases/case-9d195db79dc4cccc7d1a/4714c95ddd1a788b4b0e6ab4c1ca5f75f0b417c831f4339dcc00481e1373e197.json) · 结论：recommendation:6
  卡片版本：`4714c95ddd1a788b4b0e6ab4c1ca5f75f0b417c831f4339dcc00481e1373e197`
- [case-9d3828c851006d29fc06](../../../store/cases/case-9d3828c851006d29fc06/ef2f88e59fd486fdfe039cd6792b58fcb02bfdc1beab427aa1d913b329f18012.json) · 结论：recommendation:4
  卡片版本：`ef2f88e59fd486fdfe039cd6792b58fcb02bfdc1beab427aa1d913b329f18012`
- [case-9f9881c4a9db00d14d07](../../../store/cases/case-9f9881c4a9db00d14d07/c1068c4c6060f86953b2d095a58bf35f6f96746ff27993d89da5182e2a333ffa.json) · 结论：recommendation:3
  卡片版本：`c1068c4c6060f86953b2d095a58bf35f6f96746ff27993d89da5182e2a333ffa`
- [case-a06a11412ee1f9360680](../../../store/cases/case-a06a11412ee1f9360680/253412a3a6439dd14931b1e345297ea9eb984a070eb925279ccade70e8e1dc7a.json) · 结论：recommendation:3
  卡片版本：`253412a3a6439dd14931b1e345297ea9eb984a070eb925279ccade70e8e1dc7a`
- [case-a573d79fa982022ece17](../../../store/cases/case-a573d79fa982022ece17/0881f75dd76df61d5af6888d4d009e390118332f1bef15fc42335fdc48818844.json) · 结论：recommendation:5
  卡片版本：`0881f75dd76df61d5af6888d4d009e390118332f1bef15fc42335fdc48818844`
- [case-b4b0c3bef2449c6ea824](../../../store/cases/case-b4b0c3bef2449c6ea824/ece6f2ddaa4e63f48f1ad81b3a9c2532d024dd81afe02ee5c4a752db53516d11.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ece6f2ddaa4e63f48f1ad81b3a9c2532d024dd81afe02ee5c4a752db53516d11`
- [case-be2a579e8fcdcb8b0a16](../../../store/cases/case-be2a579e8fcdcb8b0a16/bb8a9dceef60b3258e0bf76c2e277744f46cdeee07cb5ea710f7ad39c230eb06.json) · 结论：recommendation:5
  卡片版本：`bb8a9dceef60b3258e0bf76c2e277744f46cdeee07cb5ea710f7ad39c230eb06`
- [case-cbf23fa7a4ed42d37671](../../../store/cases/case-cbf23fa7a4ed42d37671/013cd380d9b960960e0324ba47c3ded29ff1c38c07462148d2f5ea8287de1e6c.json) · 结论：recommendation:3
  卡片版本：`013cd380d9b960960e0324ba47c3ded29ff1c38c07462148d2f5ea8287de1e6c`
- [case-d9c2b75062eb57796ca2](../../../store/cases/case-d9c2b75062eb57796ca2/96d5358a83bb1a75c97ab269ab0b79768a1689f9c3887d6765e3e913c3ad55b7.json) · 结论：recommendation:3
  卡片版本：`96d5358a83bb1a75c97ab269ab0b79768a1689f9c3887d6765e3e913c3ad55b7`
- [case-e5321215ced6b03f4210](../../../store/cases/case-e5321215ced6b03f4210/2e75b8c94bfc77b35016c53187780516826d2c8cb003f2cff5d3009f2b91b7ae.json) · 结论：diagnosis, recommendation:3
  卡片版本：`2e75b8c94bfc77b35016c53187780516826d2c8cb003f2cff5d3009f2b91b7ae`
- [case-ef4b9ae3acaea9323135](../../../store/cases/case-ef4b9ae3acaea9323135/06c92fb69e02209502a88ec3180dcb031cc646cfcaa29bae7eac618d7fd06ba6.json) · 结论：diagnosis, recommendation:1
  卡片版本：`06c92fb69e02209502a88ec3180dcb031cc646cfcaa29bae7eac618d7fd06ba6`
- [case-f3d590ba381f544833aa](../../../store/cases/case-f3d590ba381f544833aa/19f3afb0e8534f315d81484a3eb873f70c84ce7750599293ed21b31c96e22eae.json) · 结论：recommendation:3
  卡片版本：`19f3afb0e8534f315d81484a3eb873f70c84ce7750599293ed21b31c96e22eae`
- [case-fc321fcee197b47d1335](../../../store/cases/case-fc321fcee197b47d1335/1ad4418bb7a753f9249b814749f5da29df9bb6bee674331b148a925b87269f4e.json) · 结论：diagnosis, recommendation:1
  卡片版本：`1ad4418bb7a753f9249b814749f5da29df9bb6bee674331b148a925b87269f4e`
