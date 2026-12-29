# 页面、控件、算法、工具类或实体基类由二进制三方库承载时，派工前就按依赖坐标取库制品核对真值并列为子代理可读，不按调用面推断或以原生组件近似

ID：`lesson-033b8254b5b6de0bd9e1` · 版本：10

[本主题](index.md)

## 何时使用

编排者写派工须知、划定子代理可读范围时，以及规格提取与实现阶段，为 build.gradle 二进制依赖（AAR/jar）承载的界面、提示条与对话框、手势、算法输出、工具函数、数据读写格式或实体基类写映射决策、行为契约或自研等价实现、登记占位时（目标端没有该库的同名移植或等价库时）

## 适用情境

仓库内只有调用面：Activity extends 库类，布局根节点或 UI 快照只剩库的自定义 View 类名，应用侧只留 Style/Configuration 常量或 Builder 调用，实体 extends 库基类，常量或正则来自库类；行为、几何、动画、队列、手势阈值、字段集或输出字符串都在库内。规格或映射参考写成「Toast / 原生组件 / 自研 / 系统 intl 替代」并标 Auto，或写「库源不可见→默认样式即可对齐」；本机 Gradle 缓存可能还没有该制品。前提是目标端没有该库的同名移植或等价库，库的行为要靠自研、原生组件或系统接口承接。 也包括编排者写派工须知、划定子代理可读范围时：用户只限定应用源码来源、离线开发或不上机，没有点名依赖库，编排者却准备连 .gradle 依赖缓存一起禁读，或写“库源码不在工程内，按应用内用法和测试推断实现”。

## 例外与边界

- 决策台账里有带编号、经用户批准的范围裁剪或降级，明确该库功能不复刻
- 按库真值改写近似实现时，应用侧调用显式给出的参数、按钮与文案、回调照应用侧保留，库缺省值只补应用没有显式给出的项；不因库的默认形态增减应用侧给出的入口

## 原因

目标端没有同名库时，写者只看得到应用侧的调用、常量与类名，便按名字、属性或常量反推：库内的队列与出队时机、动画时长与插值、dimens 与布局、截断与行距、手势阈值与惯性、字段集与 equals、序列化字面形态和文案阈值都会丢失。登记成“近似”“待视觉对齐”的占位没有真值可对齐，到交付也兑现不了。坐标与版本就写在构建脚本里，“仓库内无源码”是可补的材料缺口，不等于行为不可知。

## 做法

1. 编排者写派工须知、划定子代理可读范围时就做这一步（中途收紧范围时也一样）：把所依赖版本的库制品（sources jar、AAR、jar，AAR 里还有 res 资源）取下来或给出缓存路径，列为子代理可读的只读源端材料，在须知里写明路径与可解包提示；子代理读不到缓存目录时，把同版本制品解到工作区内的只读参考目录。它们是原版行为的一部分，不是旧实现或评测答案：用户只限定应用源码来源、要求离线开发或不上机而没有点名依赖库时，自拟的可读清单、禁读清单和离线约束不把它们排除在外，须知里不写“三方库行为按应用内用法和测试推断实现”，也不替库指定公式或模型。缓存里没有又不能下载，或用户限定的范围不许读时，开工就向用户列出库坐标和受影响的行为、请其提供或放行，并要求实现者把按推断写的行为分支逐项列入未验证。 从 build.gradle（含 gradle.properties、版本目录）读出库坐标与版本，按序取制品：本机 ~/.gradle/caches/modules-2/files-2.1；没有就用 Gradle 解析下载该依赖，或按坐标从 Maven 仓库、JitPack（https://jitpack.io/com/github/<owner>/<repo>/<version>/）、上游仓库对应版本 tag 获取，有 sources jar 时优先。
2. 解包后按库的职责取真值：UI 库读 res 的 layout、values（aar 里每个 values 限定目录只有一份合并后的文件，如 res/values/values.xml、res/values-large-v4/values-large-v4.xml，dimens、styles、strings、integers 都在里面）、anim/animator、drawable 及其限定目录（layout-land、values-sw600dp 等），并用 javap -p -c 或反编译读控件、管理器与 Builder 的测量、缺省参数、动画、队列与触摸分支；先列出库内全部视图类，再判断目标组件是否足够（图片查看器的缩放、平移、双击、惯性属于库行为，不是可省略的增强）。实体基类读字段集、类型、缺省值、equals/toString 与序列化规则；库里的常量与正则按库值迁移。 只有编译 jar、没有 sources jar 不等于不可核：用 javap -p -c -constants 读构造器缺省分支（Kotlin 缺省参数在参数表末尾带 DefaultConstructorMarker 的合成构造器里）与 companion 常量（const val 落在外层类上；非 const 的值只在 static {} 的字节码里，-constants 不印），本机未装 JDK 时用 Android Studio 自带的 jbr/bin/javap（DevEco Studio 自带的 jbr 没有 javap）；动效与物理类库读更新与发射方法，确认参数的时间域（每帧还是每秒）、帧率归一化、重力与质量、阻尼、寿命与淡出，再写常量与步进。上游提醒或注释写“库源不可核”时先自己核一次。
3. 算法库（重复规则、相对时间、日期格式、文本拆分与序列化）用 JDK 小程序加载同版本 jar 跑代表输入，把输出的字面形态（时区形态、行尾、文案模板、单位阈值与取整）写成契约；登记常量时同时登记它经库序列化后的字符串。系统 i18n/intl 只在与库输出对代表输入逐字一致时替代；库有自有阈值、模板或资源表时移植算法与资源。
4. 把真值写进规格映射行或组件头注释，注明库内文件、资源名或类方法与版本；映射行的依据只是仓库内调用行、README、单元测试或分析产物里的“建议”时，不标 Auto、不进跨栈硬映射基线，实现也不凭样式常量类自定时长、角度或间距。
5. 确实取不到时，在规格逐项列出缺失的库真值（队列时序、几何、手势、序列化格式、文案）及其影响，登记为阻塞或交用户改判；不写「默认样式即可对齐」，也不把这类占位的兑现交给视觉对齐步骤。实现阶段仍须占位时，在交回的未核项逐函数写出自定的常量、缺省值或分支及受影响页面，代码注释不把自拟规则写成库的行为，不拿自己实现算出的值当库行为的期望值。

来源支持：97 张卡 · 已知 6 次迁移（部分未记录） · 已知 6 个应用（部分未记录）

## 来源（按需复核）

- [case-01c702f70a8b2bde89ba](../../../store/cases/case-01c702f70a8b2bde89ba/e2fe8a929cf03aa6a3f2d5906befafe23181049fd25debecf384531d1fe9b196.json) · 结论：diagnosis, recommendation:1
  卡片版本：`e2fe8a929cf03aa6a3f2d5906befafe23181049fd25debecf384531d1fe9b196`
- [case-070dbe8f85cd20b445de](../../../store/cases/case-070dbe8f85cd20b445de/fba34d1e12d9d4949666dc364982284498979914ab45bdb25050484f8634c551.json) · 结论：diagnosis, recommendation:1
  卡片版本：`fba34d1e12d9d4949666dc364982284498979914ab45bdb25050484f8634c551`
- [case-087050b57a3e1a6ac4ce](../../../store/cases/case-087050b57a3e1a6ac4ce/4ac2ddec103412bcd7eba907b420574b8e3dd6ef99076e670dcc7ba31042dcfd.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4ac2ddec103412bcd7eba907b420574b8e3dd6ef99076e670dcc7ba31042dcfd`
- [case-0c9cf126f3d19f0fcacf](../../../store/cases/case-0c9cf126f3d19f0fcacf/542ee4164784c6cdae2d6712c27667517e6f1bec83e42a1d43e7172b2af4db28.json) · 结论：diagnosis, recommendation:1
  卡片版本：`542ee4164784c6cdae2d6712c27667517e6f1bec83e42a1d43e7172b2af4db28`
- [case-0dcebb077220a5459959](../../../store/cases/case-0dcebb077220a5459959/e14d3bb871e30b1a5fd4650535c21b6a796dc3df315aea6d2fd82d11560f8a70.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`e14d3bb871e30b1a5fd4650535c21b6a796dc3df315aea6d2fd82d11560f8a70`
- [case-163c479066a3c92738ef](../../../store/cases/case-163c479066a3c92738ef/131d1f5c2d03e8fd2db7ecf07d05d2d0f1d6c3d26ee6615a308dd0c760635f35.json) · 结论：diagnosis, recommendation:1
  卡片版本：`131d1f5c2d03e8fd2db7ecf07d05d2d0f1d6c3d26ee6615a308dd0c760635f35`
- [case-1722a70e3aec3aab3ad2](../../../store/cases/case-1722a70e3aec3aab3ad2/983b915335115b3564a2f0bf2c7321a617c3dee3376e23c923d7a74f0cde2ce6.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`983b915335115b3564a2f0bf2c7321a617c3dee3376e23c923d7a74f0cde2ce6`
- [case-1913d1b4f7c48504ffb5](../../../store/cases/case-1913d1b4f7c48504ffb5/dc4a49eda8ae7076c860771f55d6398cc13da347306d23aafde58cf5927598a1.json) · 结论：diagnosis, recommendation:1, recommendation:4, recommendation:2
  卡片版本：`dc4a49eda8ae7076c860771f55d6398cc13da347306d23aafde58cf5927598a1`
- [case-1a09dd649093f650a6fc](../../../store/cases/case-1a09dd649093f650a6fc/ddd5705bc220e5672cdc7f02892e70e49262f1b04f81185fa8c10ba5d5a86569.json) · 结论：recommendation:4
  卡片版本：`ddd5705bc220e5672cdc7f02892e70e49262f1b04f81185fa8c10ba5d5a86569`
- [case-1bee3e42eae9e1092ceb](../../../store/cases/case-1bee3e42eae9e1092ceb/6e3eb273c798a7740d4b3b92e2116dc697ce3551c3d0c1ee9b975b9e1c2246f0.json) · 结论：recommendation:2
  卡片版本：`6e3eb273c798a7740d4b3b92e2116dc697ce3551c3d0c1ee9b975b9e1c2246f0`
- [case-1da60ae6f044958f89bb](../../../store/cases/case-1da60ae6f044958f89bb/d1c5cbe032524c8d3454a4b54774d484df01fe30d1157e538c4afec3ee866663.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d1c5cbe032524c8d3454a4b54774d484df01fe30d1157e538c4afec3ee866663`
- [case-218dd7505cfedf9dcfa2](../../../store/cases/case-218dd7505cfedf9dcfa2/d04b2b9f7b60b164cdaecea2ab9dab668619bf1cb2e2c7b61b46f3059f2902b7.json) · 结论：diagnosis, recommendation:3
  卡片版本：`d04b2b9f7b60b164cdaecea2ab9dab668619bf1cb2e2c7b61b46f3059f2902b7`
- [case-25eda5cb37177902877b](../../../store/cases/case-25eda5cb37177902877b/9710bf1e58a428e53cb16411843c300d498300abc09359d15676509951bf994c.json) · 结论：recommendation:2
  卡片版本：`9710bf1e58a428e53cb16411843c300d498300abc09359d15676509951bf994c`
- [case-26a33a2e7aaca5d2cbd6](../../../store/cases/case-26a33a2e7aaca5d2cbd6/9a31d6e67f201c79d2c1a79ad92b915acf3a89cad5ca0a6a2a92d5e52e9f80f0.json) · 结论：diagnosis, recommendation:3
  卡片版本：`9a31d6e67f201c79d2c1a79ad92b915acf3a89cad5ca0a6a2a92d5e52e9f80f0`
- [case-2d97e6b74a82fb02db7b](../../../store/cases/case-2d97e6b74a82fb02db7b/a8f785b9027895a9fdb006ef4b7ca83d2a57f39ac525113edf2875785e90948b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`a8f785b9027895a9fdb006ef4b7ca83d2a57f39ac525113edf2875785e90948b`
- [case-30fe2801c2798613939e](../../../store/cases/case-30fe2801c2798613939e/491c3bdc59c9c5eb52564d2d97f508317d0600dc11682db68add91fa239432f9.json) · 结论：diagnosis, recommendation:1
  卡片版本：`491c3bdc59c9c5eb52564d2d97f508317d0600dc11682db68add91fa239432f9`
- [case-32f62b60055537511928](../../../store/cases/case-32f62b60055537511928/e6f6bf4d84b1525a0ecb3a5ba42e435ef7108b7a8f2de54977f8bfaabea17cb0.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`e6f6bf4d84b1525a0ecb3a5ba42e435ef7108b7a8f2de54977f8bfaabea17cb0`
- [case-35a110d37d8282621b7a](../../../store/cases/case-35a110d37d8282621b7a/c2221a6309189b064d4b34b8b7ac6f0d014875b3cf3c3f288ee7b86ad878e732.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c2221a6309189b064d4b34b8b7ac6f0d014875b3cf3c3f288ee7b86ad878e732`
- [case-3650ab3c10b5600e2be0](../../../store/cases/case-3650ab3c10b5600e2be0/2fff7f6fb8e2948bbbdfa491ad0e0ab97d42663156f9eb2d708541435b1a9bbd.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2fff7f6fb8e2948bbbdfa491ad0e0ab97d42663156f9eb2d708541435b1a9bbd`
- [case-410fd53d88060a4fee59](../../../store/cases/case-410fd53d88060a4fee59/5170cc0a1690c2bda2ac430a598b3e89f08db409e65aacabfdd8e1208d18aeb1.json) · 结论：diagnosis, recommendation:1
  卡片版本：`5170cc0a1690c2bda2ac430a598b3e89f08db409e65aacabfdd8e1208d18aeb1`
- [case-417c8d31a63e9dfc2e4f](../../../store/cases/case-417c8d31a63e9dfc2e4f/00e7de9a44105e38031ddf7e7bccc40f38b7f1191ac91d9bf1234967b8082f50.json) · 结论：diagnosis, recommendation:2, recommendation:1
  卡片版本：`00e7de9a44105e38031ddf7e7bccc40f38b7f1191ac91d9bf1234967b8082f50`
- [case-44a53125e4f44a862c80](../../../store/cases/case-44a53125e4f44a862c80/1af9468687a65999386cf522d5de90bc6abf37b501c5513d8476d6c38fa3dd81.json) · 结论：recommendation:1
  卡片版本：`1af9468687a65999386cf522d5de90bc6abf37b501c5513d8476d6c38fa3dd81`
- [case-481d7daa95b09a61f0e2](../../../store/cases/case-481d7daa95b09a61f0e2/c76324169894de3585a4cdf54658628c1634a4ad4827a056f082e4eaadb288ba.json) · 结论：recommendation:3, diagnosis, recommendation:1
  卡片版本：`c76324169894de3585a4cdf54658628c1634a4ad4827a056f082e4eaadb288ba`
- [case-49a2270970314f62c95f](../../../store/cases/case-49a2270970314f62c95f/ee55dabf73ac6b1cdf1932d32187b9ebff5331910d036bd42217ce206cd32f4a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`ee55dabf73ac6b1cdf1932d32187b9ebff5331910d036bd42217ce206cd32f4a`
- [case-49d240a6e8d8a91589e1](../../../store/cases/case-49d240a6e8d8a91589e1/3d20760de7806dfda58b16472ff8d33d5b1733d22a372078618eade9bc44ec0c.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3d20760de7806dfda58b16472ff8d33d5b1733d22a372078618eade9bc44ec0c`
- [case-4b0cec904bedc8f27f35](../../../store/cases/case-4b0cec904bedc8f27f35/aec563197ec7fd6dcb2584f6998cb547c8fbc96cdd0245329b3574d4ac35fe58.json) · 结论：diagnosis
  卡片版本：`aec563197ec7fd6dcb2584f6998cb547c8fbc96cdd0245329b3574d4ac35fe58`
- [case-4c0f5e0550d73cd70102](../../../store/cases/case-4c0f5e0550d73cd70102/6e1379c10f3a8983acdff274bbe472d7b8be17263ba51986d9e2d6a63f5d8833.json) · 结论：recommendation:3, diagnosis, recommendation:1
  卡片版本：`6e1379c10f3a8983acdff274bbe472d7b8be17263ba51986d9e2d6a63f5d8833`
- [case-502c0562b9a5e54046aa](../../../store/cases/case-502c0562b9a5e54046aa/0e21aa9fc06b52496192cba1f9702acd72c908fbce7966c5d4c0179ea1b3ea5d.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0e21aa9fc06b52496192cba1f9702acd72c908fbce7966c5d4c0179ea1b3ea5d`
- [case-5778e841c2d1613d70c6](../../../store/cases/case-5778e841c2d1613d70c6/61b585c7a548602dfcfd1709e3a27bcbe11aa1ee7a3c3dc38658e30188039d71.json) · 结论：diagnosis, recommendation:1
  卡片版本：`61b585c7a548602dfcfd1709e3a27bcbe11aa1ee7a3c3dc38658e30188039d71`
- [case-5a8e7a2ce7115d524ac5](../../../store/cases/case-5a8e7a2ce7115d524ac5/a6e4822e607ed837530f1bb4d99f2f271a10037cd6e5ff3b3bbb6427f710bbd5.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`a6e4822e607ed837530f1bb4d99f2f271a10037cd6e5ff3b3bbb6427f710bbd5`
- [case-5bfbf62538f349fcb8f9](../../../store/cases/case-5bfbf62538f349fcb8f9/4a57a2152185b9d903d9923b24e66361b71839576a4f6f581c05d9320d0437e0.json) · 结论：diagnosis, recommendation:2
  卡片版本：`4a57a2152185b9d903d9923b24e66361b71839576a4f6f581c05d9320d0437e0`
- [case-5e7f81b1b1ef0753d249](../../../store/cases/case-5e7f81b1b1ef0753d249/e66347b842b7612229f8b8562c18e2eef93f6f906afe8be0acdad409bb94e726.json) · 结论：recommendation:1
  卡片版本：`e66347b842b7612229f8b8562c18e2eef93f6f906afe8be0acdad409bb94e726`
- [case-5eb58005bee2838591c5](../../../store/cases/case-5eb58005bee2838591c5/30d371fcea82e667311362a72b982762b2230f21b560c247f5a50526023b9992.json) · 结论：diagnosis, recommendation:3
  卡片版本：`30d371fcea82e667311362a72b982762b2230f21b560c247f5a50526023b9992`
- [case-5ef50ad4cf05be258233](../../../store/cases/case-5ef50ad4cf05be258233/0324712176fcd9de85e7bd422b5a6a7f81717a9ff47757b482193e411ee23475.json) · 结论：diagnosis, recommendation:2
  卡片版本：`0324712176fcd9de85e7bd422b5a6a7f81717a9ff47757b482193e411ee23475`
- [case-6099c1ac273fb639462a](../../../store/cases/case-6099c1ac273fb639462a/8eb0de57112110ccf16675a0f5af09128c96e612b74ea6c8f07b7e1f73df7272.json) · 结论：diagnosis
  卡片版本：`8eb0de57112110ccf16675a0f5af09128c96e612b74ea6c8f07b7e1f73df7272`
- [case-6117701c9ecfe615c5a7](../../../store/cases/case-6117701c9ecfe615c5a7/c939b292bc3f3abf071719412355de15b233e13e61ff8a92ec0e156464520292.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`c939b292bc3f3abf071719412355de15b233e13e61ff8a92ec0e156464520292`
- [case-6270fb313639827de439](../../../store/cases/case-6270fb313639827de439/b5c76cf9942909ec98af1a52c0c7dd5cee3ec13b13a384039d212e29b842e27a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`b5c76cf9942909ec98af1a52c0c7dd5cee3ec13b13a384039d212e29b842e27a`
- [case-657863004453c2aeb842](../../../store/cases/case-657863004453c2aeb842/812d442e355fb77ec4651a1d53060e9e4bed72c4095ae06893fda96c58ab684b.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`812d442e355fb77ec4651a1d53060e9e4bed72c4095ae06893fda96c58ab684b`
- [case-65c12f9eb82c18972234](../../../store/cases/case-65c12f9eb82c18972234/09be9f310638d471924cb7f45824681001de22e002e9c53a9bcc6984416743ba.json) · 结论：diagnosis, recommendation:1
  卡片版本：`09be9f310638d471924cb7f45824681001de22e002e9c53a9bcc6984416743ba`
- [case-65e0c79d46f36cb5abe7](../../../store/cases/case-65e0c79d46f36cb5abe7/aa16be441eebf9f3dc4c049f2d75e5a4626eb21109d338227e0b064c06e1acea.json) · 结论：diagnosis, recommendation:2
  卡片版本：`aa16be441eebf9f3dc4c049f2d75e5a4626eb21109d338227e0b064c06e1acea`
- [case-67ee41a265150362c3e5](../../../store/cases/case-67ee41a265150362c3e5/66818d4d5fb6732738ac5223fa75ddf6f1cc0c9652486f28f92a511cfa4582da.json) · 结论：recommendation:2, recommendation:6
  卡片版本：`66818d4d5fb6732738ac5223fa75ddf6f1cc0c9652486f28f92a511cfa4582da`
- [case-680eca43247384f8bd29](../../../store/cases/case-680eca43247384f8bd29/09674d383d2e832b7069fea68e13b7b97f0cbcb81b2c044df649ffc64d972c63.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`09674d383d2e832b7069fea68e13b7b97f0cbcb81b2c044df649ffc64d972c63`
- [case-6984b2614fabe391f2e7](../../../store/cases/case-6984b2614fabe391f2e7/d1aabfa58b30a3c18124294a2ad58b47e99f3827c9eeea3226eebfadb32ff9c1.json) · 结论：diagnosis, recommendation:2
  卡片版本：`d1aabfa58b30a3c18124294a2ad58b47e99f3827c9eeea3226eebfadb32ff9c1`
- [case-69a2766b2050118ebd5a](../../../store/cases/case-69a2766b2050118ebd5a/d4924148d4bb974c319ec036d3b0feb12e74ce0807e14eb3366144dcfb5dca1b.json) · 结论：recommendation:4
  卡片版本：`d4924148d4bb974c319ec036d3b0feb12e74ce0807e14eb3366144dcfb5dca1b`
- [case-6a5bdd31f13ff0b47271](../../../store/cases/case-6a5bdd31f13ff0b47271/ec45387746c529b57894cf9f1fb28b7e02d845d640d62a32a51997ac8952a069.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`ec45387746c529b57894cf9f1fb28b7e02d845d640d62a32a51997ac8952a069`
- [case-71f3b4ce3f31eb25e2fa](../../../store/cases/case-71f3b4ce3f31eb25e2fa/0154ffd8cc524312deb6a1b16ad1ec23f47804b25886a15b6343edc69a5d5152.json) · 结论：recommendation:3, diagnosis, recommendation:1, recommendation:2
  卡片版本：`0154ffd8cc524312deb6a1b16ad1ec23f47804b25886a15b6343edc69a5d5152`
- [case-74b07cb94daa311f36b1](../../../store/cases/case-74b07cb94daa311f36b1/5bb959feaa1abd6769e8731f07bef31e6a5398e3ac5e90355eb3dc87716acc03.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5bb959feaa1abd6769e8731f07bef31e6a5398e3ac5e90355eb3dc87716acc03`
- [case-753523ba318f48827d93](../../../store/cases/case-753523ba318f48827d93/ca826cf933f854afc1725c237905c3497d7caca79a065c352a5b64b415694834.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ca826cf933f854afc1725c237905c3497d7caca79a065c352a5b64b415694834`
- [case-7639c98a6a7f8eaaa79f](../../../store/cases/case-7639c98a6a7f8eaaa79f/d483712f34037ccf27ee9bc316e18937e8b250521b46b056ff57e4db88f87034.json) · 结论：diagnosis, recommendation:3
  卡片版本：`d483712f34037ccf27ee9bc316e18937e8b250521b46b056ff57e4db88f87034`
- [case-781274adcf7241f48598](../../../store/cases/case-781274adcf7241f48598/d87e6bb8b0e6e3f1b1f4da83a22ebf79f134fae0d73d313f0ad4b51ff3168713.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d87e6bb8b0e6e3f1b1f4da83a22ebf79f134fae0d73d313f0ad4b51ff3168713`
- [case-788621e3083b4afa669d](../../../store/cases/case-788621e3083b4afa669d/7c6bdf200e31da31d61dd7643c547ce6444a48660fbcb11a16a1a038250b06ba.json) · 结论：diagnosis, recommendation:2, recommendation:1
  卡片版本：`7c6bdf200e31da31d61dd7643c547ce6444a48660fbcb11a16a1a038250b06ba`
- [case-78de62b89de24d0f6477](../../../store/cases/case-78de62b89de24d0f6477/0d45f7e4a8005da39aefe003be4eb06b166b9377ff294af5bfe83b856a5bb2f3.json) · 结论：diagnosis
  卡片版本：`0d45f7e4a8005da39aefe003be4eb06b166b9377ff294af5bfe83b856a5bb2f3`
- [case-7b71b27d8bbbbbd73267](../../../store/cases/case-7b71b27d8bbbbbd73267/b4ae4280e2eff97e0f4b95342e4766b431a4800e3f5e9513bb7af3fe47cc4ff6.json) · 结论：recommendation:3
  卡片版本：`b4ae4280e2eff97e0f4b95342e4766b431a4800e3f5e9513bb7af3fe47cc4ff6`
- [case-7c03fc5d8adf33d51221](../../../store/cases/case-7c03fc5d8adf33d51221/cb0517f80d69679b243db0d067943bdb6f4ba21d02c554f6d31372e44b30a8d5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cb0517f80d69679b243db0d067943bdb6f4ba21d02c554f6d31372e44b30a8d5`
- [case-7c52334e05e859c7a3ba](../../../store/cases/case-7c52334e05e859c7a3ba/1ee9c63dfdeade1ae96ccef58d7dae7142acfeb90133c7801a5b1e1e5dfc16cb.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`1ee9c63dfdeade1ae96ccef58d7dae7142acfeb90133c7801a5b1e1e5dfc16cb`
- [case-7dd020f7c5a81ce99d57](../../../store/cases/case-7dd020f7c5a81ce99d57/d81df5a627020116a2017be145e3e14a868f41c16b4bcde73028231cce309c12.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d81df5a627020116a2017be145e3e14a868f41c16b4bcde73028231cce309c12`
- [case-805c6c24fdafa908f36d](../../../store/cases/case-805c6c24fdafa908f36d/f194b3e88900e3616c7f4e23661be3b756855377bdf658030e90d3cd8d725891.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f194b3e88900e3616c7f4e23661be3b756855377bdf658030e90d3cd8d725891`
- [case-8258c53723fea79970c9](../../../store/cases/case-8258c53723fea79970c9/c7e9e61c4a4000c09d11137cc18fce214764d2684abd4a589ebb85201cc1d1b8.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c7e9e61c4a4000c09d11137cc18fce214764d2684abd4a589ebb85201cc1d1b8`
- [case-88135494aacf1f250647](../../../store/cases/case-88135494aacf1f250647/57a228c46065a7d4ca1042724b54d2edcb059190eb5cc778ca4603c76f05e495.json) · 结论：recommendation:4
  卡片版本：`57a228c46065a7d4ca1042724b54d2edcb059190eb5cc778ca4603c76f05e495`
- [case-891f1131b1fea7607ae5](../../../store/cases/case-891f1131b1fea7607ae5/778656f8afd3d667c690f4d3fe550e2c391890f1a6e18c19bcfd45c3f8c32d70.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`778656f8afd3d667c690f4d3fe550e2c391890f1a6e18c19bcfd45c3f8c32d70`
- [case-89f398940a88e7ea8cfd](../../../store/cases/case-89f398940a88e7ea8cfd/3ac1239a79569c038c2b67240ac490de3464d96b1fffd3f02bc7f5baece60aba.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3ac1239a79569c038c2b67240ac490de3464d96b1fffd3f02bc7f5baece60aba`
- [case-8b307e33adf3d2817a04](../../../store/cases/case-8b307e33adf3d2817a04/1c10bf51ba7fd3df718b25b0dff68cef3c25c4298a3f469cdb39b1f2f4a69342.json) · 结论：recommendation:1
  卡片版本：`1c10bf51ba7fd3df718b25b0dff68cef3c25c4298a3f469cdb39b1f2f4a69342`
- [case-8b9812babdbc7623ce3f](../../../store/cases/case-8b9812babdbc7623ce3f/4a99d9c707c0d2d4cb41713602dc8a718f136a3857b62260c24f7d2d827f7df2.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4a99d9c707c0d2d4cb41713602dc8a718f136a3857b62260c24f7d2d827f7df2`
- [case-8c1ecd4886fe96c11588](../../../store/cases/case-8c1ecd4886fe96c11588/d304834f412be4aef7902030cf972e371981e8332b4d6502446b9f6d8bb4d4c8.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d304834f412be4aef7902030cf972e371981e8332b4d6502446b9f6d8bb4d4c8`
- [case-8d1f62d75e39070e7c62](../../../store/cases/case-8d1f62d75e39070e7c62/435f7cd9e7814e2b91ec124adbb221a6564f2aa5383f82f53d52741dbec1ae5c.json) · 结论：recommendation:1, recommendation:2
  卡片版本：`435f7cd9e7814e2b91ec124adbb221a6564f2aa5383f82f53d52741dbec1ae5c`
- [case-927e26bb7b18f83f2f38](../../../store/cases/case-927e26bb7b18f83f2f38/b04092b74bd21c3068523557d51ef1ecf2b409d3cbae4da6a15734c247c238c3.json) · 结论：recommendation:4
  卡片版本：`b04092b74bd21c3068523557d51ef1ecf2b409d3cbae4da6a15734c247c238c3`
- [case-96ce163d539ee09afdce](../../../store/cases/case-96ce163d539ee09afdce/f3a3a1d453ce721d33a29da42cfe0eeaf606faacd468e59690728c25724e6642.json) · 结论：diagnosis, recommendation:1
  卡片版本：`f3a3a1d453ce721d33a29da42cfe0eeaf606faacd468e59690728c25724e6642`
- [case-9980864a223f003c20c2](../../../store/cases/case-9980864a223f003c20c2/f8d239b681419c92a7685001e6c6a11fb8d8ca90d60a4a30090689da0148f6ef.json) · 结论：diagnosis, recommendation:1, recommendation:4, recommendation:2
  卡片版本：`f8d239b681419c92a7685001e6c6a11fb8d8ca90d60a4a30090689da0148f6ef`
- [case-9cfde635e67a08373fe6](../../../store/cases/case-9cfde635e67a08373fe6/982eab7a03d5c1fcc4e8e16679e5db1498df02c99b487fd16dec6ad3db25bbbe.json) · 结论：recommendation:1, recommendation:3
  卡片版本：`982eab7a03d5c1fcc4e8e16679e5db1498df02c99b487fd16dec6ad3db25bbbe`
- [case-a61269231147f4b250b0](../../../store/cases/case-a61269231147f4b250b0/49af1214942cda7ef359a2d822b95ead6206cb81adb4ef982cd199e43b55c03d.json) · 结论：diagnosis, recommendation:1
  卡片版本：`49af1214942cda7ef359a2d822b95ead6206cb81adb4ef982cd199e43b55c03d`
- [case-a767fbce6dbdeb152c90](../../../store/cases/case-a767fbce6dbdeb152c90/0a058041e511dfe0eed65cd347c394f17dea116c5003c14f5bbd134582b67448.json) · 结论：recommendation:1, recommendation:4
  卡片版本：`0a058041e511dfe0eed65cd347c394f17dea116c5003c14f5bbd134582b67448`
- [case-a8f6d4a96c62a0629782](../../../store/cases/case-a8f6d4a96c62a0629782/19b3312289c5ddc344b60b092a61179257621ba3e31c1e2b4cb15ecc13fbdb6c.json) · 结论：diagnosis, recommendation:3, recommendation:1
  卡片版本：`19b3312289c5ddc344b60b092a61179257621ba3e31c1e2b4cb15ecc13fbdb6c`
- [case-ac1b65b76f72e7be3fa6](../../../store/cases/case-ac1b65b76f72e7be3fa6/4c18acdcf19bbc8a5beef7bd7001af73c5edfb7b01e78e4bfa551f37be250362.json) · 结论：recommendation:2
  卡片版本：`4c18acdcf19bbc8a5beef7bd7001af73c5edfb7b01e78e4bfa551f37be250362`
- [case-b1975e676dbe39b0b2af](../../../store/cases/case-b1975e676dbe39b0b2af/ad387ed92938239bc5c29122b6c81f78e966a7682a398b9e01ce677ba721724e.json) · 结论：recommendation:3
  卡片版本：`ad387ed92938239bc5c29122b6c81f78e966a7682a398b9e01ce677ba721724e`
- [case-b2dd9270b77b819faf25](../../../store/cases/case-b2dd9270b77b819faf25/54a9ac67b08c7e6cd54defc4a22f55e69f05834b1d7d1918d311a6ff855235df.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`54a9ac67b08c7e6cd54defc4a22f55e69f05834b1d7d1918d311a6ff855235df`
- [case-b364567db5756d78d4b7](../../../store/cases/case-b364567db5756d78d4b7/d4f9cbb6a24e0fe57c118b3b1fd950732f20ea30a731a85bfc7d7907b1601bc1.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d4f9cbb6a24e0fe57c118b3b1fd950732f20ea30a731a85bfc7d7907b1601bc1`
- [case-b802cf74301529a2fb0c](../../../store/cases/case-b802cf74301529a2fb0c/2ed9e970116a4d2d00c2f993f804c9c83a6aaff413dda30b1c95accb39c3b8c9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`2ed9e970116a4d2d00c2f993f804c9c83a6aaff413dda30b1c95accb39c3b8c9`
- [case-b91668859cfa517d9aed](../../../store/cases/case-b91668859cfa517d9aed/a26cec55589250d12e50e08af5e4c349db9cc34bc413e887569fcd11f6076107.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`a26cec55589250d12e50e08af5e4c349db9cc34bc413e887569fcd11f6076107`
- [case-b9425ab2c117c8501da9](../../../store/cases/case-b9425ab2c117c8501da9/f40be9bdf736974e56d2fcfb6aa22fcb19c7f114a82aa80c14c20075d80d874b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`f40be9bdf736974e56d2fcfb6aa22fcb19c7f114a82aa80c14c20075d80d874b`
- [case-c102584ff1ce0ffb3664](../../../store/cases/case-c102584ff1ce0ffb3664/e20aca0d0f475eb403e106aa3d74704906f2193a6931dbcc6e134a02f3b7d054.json) · 结论：diagnosis
  卡片版本：`e20aca0d0f475eb403e106aa3d74704906f2193a6931dbcc6e134a02f3b7d054`
- [case-c4f422acf775f36289bf](../../../store/cases/case-c4f422acf775f36289bf/3ee746fef6704423537176b7fb7599e0986279ff60f941e27443f8a00e02f4fa.json) · 结论：diagnosis, recommendation:3
  卡片版本：`3ee746fef6704423537176b7fb7599e0986279ff60f941e27443f8a00e02f4fa`
- [case-ca741f35c09dbd9c1309](../../../store/cases/case-ca741f35c09dbd9c1309/9c3b49839b42f9e09fe5dd9a8b7d58e49e7b90de819a07f52f6dd250f5e297b2.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9c3b49839b42f9e09fe5dd9a8b7d58e49e7b90de819a07f52f6dd250f5e297b2`
- [case-cb9b2864a2f28bc5d10d](../../../store/cases/case-cb9b2864a2f28bc5d10d/998f9cc21d336d53074be54720946b0161cd19553f592040c3e0639a8bf2df5b.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`998f9cc21d336d53074be54720946b0161cd19553f592040c3e0639a8bf2df5b`
- [case-cfa31a0f8f73caf9c2ab](../../../store/cases/case-cfa31a0f8f73caf9c2ab/814c561836fc8299dd92d6bdc74909b92bf1817dbad4f3a59a4e7c5533491648.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`814c561836fc8299dd92d6bdc74909b92bf1817dbad4f3a59a4e7c5533491648`
- [case-d23537ecc4c87801075a](../../../store/cases/case-d23537ecc4c87801075a/106a520d41fe5ade5716a95762d14efe9408afe630ca45b179912ecb9f57a01e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`106a520d41fe5ade5716a95762d14efe9408afe630ca45b179912ecb9f57a01e`
- [case-d5fdf44997c48835faff](../../../store/cases/case-d5fdf44997c48835faff/7bd638ec94728939ff3c96dfe314c3ea750b62f6b90383e851a9db37d848ef06.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`7bd638ec94728939ff3c96dfe314c3ea750b62f6b90383e851a9db37d848ef06`
- [case-d741746875dfc98a61c8](../../../store/cases/case-d741746875dfc98a61c8/00848f76c1e8da0c17a035aa624b7365c309d7b78525e856edfa05bb80ed14c5.json) · 结论：diagnosis, recommendation:2, recommendation:1
  卡片版本：`00848f76c1e8da0c17a035aa624b7365c309d7b78525e856edfa05bb80ed14c5`
- [case-e0c1243ad3a8e05f6afa](../../../store/cases/case-e0c1243ad3a8e05f6afa/56e037dc76b1fa343923561357d5fe2a0b9e0c9dbad743e39b03346fcbcd6017.json) · 结论：diagnosis, recommendation:1
  卡片版本：`56e037dc76b1fa343923561357d5fe2a0b9e0c9dbad743e39b03346fcbcd6017`
- [case-e23e40146e045b7c9831](../../../store/cases/case-e23e40146e045b7c9831/4d553502f26220960b95cf080b65ac6c336f24c18aa55d8ba79cbd871cb20bd0.json) · 结论：diagnosis, recommendation:2
  卡片版本：`4d553502f26220960b95cf080b65ac6c336f24c18aa55d8ba79cbd871cb20bd0`
- [case-e35b020213e402855201](../../../store/cases/case-e35b020213e402855201/6dd1febd7da974a30c3bc68164e130fc15b368b28fffb78a90ec1f2347dca962.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`6dd1febd7da974a30c3bc68164e130fc15b368b28fffb78a90ec1f2347dca962`
- [case-e87a5a6d016c6108ad3d](../../../store/cases/case-e87a5a6d016c6108ad3d/3b960067351d17a60cfdc65f66c96a0a11ac7a459d3bad2bcf8d2612d299b96a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`3b960067351d17a60cfdc65f66c96a0a11ac7a459d3bad2bcf8d2612d299b96a`
- [case-e9189514e875ef00f96f](../../../store/cases/case-e9189514e875ef00f96f/26b11c87f7f780eb38679d3d12a8d069f54ea9e47ce3f30fbc0a793832a4b9b3.json) · 结论：recommendation:3
  卡片版本：`26b11c87f7f780eb38679d3d12a8d069f54ea9e47ce3f30fbc0a793832a4b9b3`
- [case-e91c0932980a2bb47273](../../../store/cases/case-e91c0932980a2bb47273/054f39285bd19f9aebc2454651c6b5dfa05a2c1e9cd97e575eeac268ed38c6ad.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`054f39285bd19f9aebc2454651c6b5dfa05a2c1e9cd97e575eeac268ed38c6ad`
- [case-e91d2b9a9a156d1023ec](../../../store/cases/case-e91d2b9a9a156d1023ec/905baa7efe68d0e28715efbd51c136b9dcfb4851cccd9d3570e0f81a23ee95d3.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`905baa7efe68d0e28715efbd51c136b9dcfb4851cccd9d3570e0f81a23ee95d3`
- [case-efd55c832b26e35b5aa9](../../../store/cases/case-efd55c832b26e35b5aa9/bf621134b70c1585b05621919a7b4d5852fcc96ce51889a259d61d09bcb80291.json) · 结论：recommendation:3
  卡片版本：`bf621134b70c1585b05621919a7b4d5852fcc96ce51889a259d61d09bcb80291`
- [case-f4ebb1d613a2d9343ee5](../../../store/cases/case-f4ebb1d613a2d9343ee5/ac1ff7af2e6a1a8b5dd9299c5dfb5e5ebb3a54e1c4af3dac7d565802387f214e.json) · 结论：recommendation:1
  卡片版本：`ac1ff7af2e6a1a8b5dd9299c5dfb5e5ebb3a54e1c4af3dac7d565802387f214e`
- [case-fef8301d82b9bdc8c533](../../../store/cases/case-fef8301d82b9bdc8c533/31ff4f1ee6eb96f52d8913b04671c0d5583adbaebb292ba5bb3e7996b6dd3281.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`31ff4f1ee6eb96f52d8913b04671c0d5583adbaebb292ba5bb3e7996b6dd3281`
