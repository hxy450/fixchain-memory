# 页面、控件、算法或实体基类由二进制三方库承载时，按依赖坐标取库制品核对真值，不按调用面推断或以原生组件近似

ID：`lesson-033b8254b5b6de0bd9e1` · 版本：9

[本主题](index.md)

## 何时使用

规格提取与实现阶段，为 build.gradle 二进制依赖（AAR/jar）承载的界面、提示条与对话框、手势、算法输出或实体基类写映射决策、行为契约或自研等价实现，以及为它们登记占位时（目标端没有该库的同名移植或等价库时）

## 适用情境

仓库内只有调用面：Activity extends 库类，布局根节点或 UI 快照只剩库的自定义 View 类名，应用侧只留 Style/Configuration 常量或 Builder 调用，实体 extends 库基类，常量或正则来自库类；行为、几何、动画、队列、手势阈值、字段集或输出字符串都在库内。规格或映射参考写成「Toast / 原生组件 / 自研 / 系统 intl 替代」并标 Auto，或写「库源不可见→默认样式即可对齐」；本机 Gradle 缓存可能还没有该制品。前提是目标端没有该库的同名移植或等价库，库的行为要靠自研、原生组件或系统接口承接。

## 例外与边界

- 决策台账里有带编号、经用户批准的范围裁剪或降级，明确该库功能不复刻
- 按库真值改写近似实现时，应用侧调用显式给出的参数、按钮与文案、回调照应用侧保留，库缺省值只补应用没有显式给出的项；不因库的默认形态增减应用侧给出的入口

## 原因

目标端没有同名库时，写者只看得到应用侧的调用、常量与类名，便按名字、属性或常量反推：库内的队列与出队时机、动画时长与插值、dimens 与布局、截断与行距、手势阈值与惯性、字段集与 equals、序列化字面形态和文案阈值都会丢失。登记成“近似”“待视觉对齐”的占位没有真值可对齐，到交付也兑现不了。坐标与版本就写在构建脚本里，“仓库内无源码”是可补的材料缺口，不等于行为不可知。

## 做法

1. 从 build.gradle（含 gradle.properties、版本目录）读出库坐标与版本，按序取制品：本机 ~/.gradle/caches/modules-2/files-2.1；没有就用 Gradle 解析下载该依赖，或按坐标从 Maven 仓库、JitPack（https://jitpack.io/com/github/<owner>/<repo>/<version>/）、上游仓库对应版本 tag 获取，有 sources jar 时优先。
2. 解包后按库的职责取真值：UI 库读 res 的 layout、values（aar 里每个 values 限定目录只有一份合并后的文件，如 res/values/values.xml、res/values-large-v4/values-large-v4.xml，dimens、styles、strings、integers 都在里面）、anim/animator、drawable 及其限定目录（layout-land、values-sw600dp 等），并用 javap -p -c 或反编译读控件、管理器与 Builder 的测量、缺省参数、动画、队列与触摸分支；先列出库内全部视图类，再判断目标组件是否足够（图片查看器的缩放、平移、双击、惯性属于库行为，不是可省略的增强）。实体基类读字段集、类型、缺省值、equals/toString 与序列化规则；库里的常量与正则按库值迁移。 只有编译 jar、没有 sources jar 不等于不可核：用 javap -p -c -constants 读构造器缺省分支（Kotlin 缺省参数在参数表末尾带 DefaultConstructorMarker 的合成构造器里）与 companion 常量（const val 落在外层类上；非 const 的值只在 static {} 的字节码里，-constants 不印），本机未装 JDK 时用 Android Studio 自带的 jbr/bin/javap（DevEco Studio 自带的 jbr 没有 javap）；动效与物理类库读更新与发射方法，确认参数的时间域（每帧还是每秒）、帧率归一化、重力与质量、阻尼、寿命与淡出，再写常量与步进。上游提醒或注释写“库源不可核”时先自己核一次。
3. 算法库（重复规则、相对时间、日期格式、文本拆分与序列化）用 JDK 小程序加载同版本 jar 跑代表输入，把输出的字面形态（时区形态、行尾、文案模板、单位阈值与取整）写成契约；登记常量时同时登记它经库序列化后的字符串。系统 i18n/intl 只在与库输出对代表输入逐字一致时替代；库有自有阈值、模板或资源表时移植算法与资源。
4. 把真值写进规格映射行或组件头注释，注明库内文件、资源名或类方法与版本；映射行的依据只是仓库内调用行、README、单元测试或分析产物里的“建议”时，不标 Auto、不进跨栈硬映射基线，实现也不凭样式常量类自定时长、角度或间距。
5. 确实取不到时，在规格逐项列出缺失的库真值（队列时序、几何、手势、序列化格式、文案）及其影响，登记为阻塞或交用户改判；不写「默认样式即可对齐」，也不把这类占位的兑现交给视觉对齐步骤。派工给出 Android 源码路径时，一并给出库制品缓存路径与可解包提示。

来源支持：30 张卡 · 已知 5 次迁移（部分未记录） · 已知 5 个应用（部分未记录）

## 来源（按需复核）

- [case-087050b57a3e1a6ac4ce](../../../store/cases/case-087050b57a3e1a6ac4ce/4ac2ddec103412bcd7eba907b420574b8e3dd6ef99076e670dcc7ba31042dcfd.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`4ac2ddec103412bcd7eba907b420574b8e3dd6ef99076e670dcc7ba31042dcfd`
- [case-1a09dd649093f650a6fc](../../../store/cases/case-1a09dd649093f650a6fc/ddd5705bc220e5672cdc7f02892e70e49262f1b04f81185fa8c10ba5d5a86569.json) · 结论：recommendation:4
  卡片版本：`ddd5705bc220e5672cdc7f02892e70e49262f1b04f81185fa8c10ba5d5a86569`
- [case-1bee3e42eae9e1092ceb](../../../store/cases/case-1bee3e42eae9e1092ceb/6e3eb273c798a7740d4b3b92e2116dc697ce3551c3d0c1ee9b975b9e1c2246f0.json) · 结论：recommendation:2
  卡片版本：`6e3eb273c798a7740d4b3b92e2116dc697ce3551c3d0c1ee9b975b9e1c2246f0`
- [case-25eda5cb37177902877b](../../../store/cases/case-25eda5cb37177902877b/9710bf1e58a428e53cb16411843c300d498300abc09359d15676509951bf994c.json) · 结论：recommendation:2
  卡片版本：`9710bf1e58a428e53cb16411843c300d498300abc09359d15676509951bf994c`
- [case-26a33a2e7aaca5d2cbd6](../../../store/cases/case-26a33a2e7aaca5d2cbd6/9a31d6e67f201c79d2c1a79ad92b915acf3a89cad5ca0a6a2a92d5e52e9f80f0.json) · 结论：diagnosis, recommendation:3
  卡片版本：`9a31d6e67f201c79d2c1a79ad92b915acf3a89cad5ca0a6a2a92d5e52e9f80f0`
- [case-3650ab3c10b5600e2be0](../../../store/cases/case-3650ab3c10b5600e2be0/2fff7f6fb8e2948bbbdfa491ad0e0ab97d42663156f9eb2d708541435b1a9bbd.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`2fff7f6fb8e2948bbbdfa491ad0e0ab97d42663156f9eb2d708541435b1a9bbd`
- [case-44a53125e4f44a862c80](../../../store/cases/case-44a53125e4f44a862c80/1af9468687a65999386cf522d5de90bc6abf37b501c5513d8476d6c38fa3dd81.json) · 结论：recommendation:1
  卡片版本：`1af9468687a65999386cf522d5de90bc6abf37b501c5513d8476d6c38fa3dd81`
- [case-49a2270970314f62c95f](../../../store/cases/case-49a2270970314f62c95f/ee55dabf73ac6b1cdf1932d32187b9ebff5331910d036bd42217ce206cd32f4a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`ee55dabf73ac6b1cdf1932d32187b9ebff5331910d036bd42217ce206cd32f4a`
- [case-5e7f81b1b1ef0753d249](../../../store/cases/case-5e7f81b1b1ef0753d249/e66347b842b7612229f8b8562c18e2eef93f6f906afe8be0acdad409bb94e726.json) · 结论：recommendation:1
  卡片版本：`e66347b842b7612229f8b8562c18e2eef93f6f906afe8be0acdad409bb94e726`
- [case-65e0c79d46f36cb5abe7](../../../store/cases/case-65e0c79d46f36cb5abe7/aa16be441eebf9f3dc4c049f2d75e5a4626eb21109d338227e0b064c06e1acea.json) · 结论：diagnosis, recommendation:2
  卡片版本：`aa16be441eebf9f3dc4c049f2d75e5a4626eb21109d338227e0b064c06e1acea`
- [case-67ee41a265150362c3e5](../../../store/cases/case-67ee41a265150362c3e5/66818d4d5fb6732738ac5223fa75ddf6f1cc0c9652486f28f92a511cfa4582da.json) · 结论：recommendation:2, recommendation:6
  卡片版本：`66818d4d5fb6732738ac5223fa75ddf6f1cc0c9652486f28f92a511cfa4582da`
- [case-6984b2614fabe391f2e7](../../../store/cases/case-6984b2614fabe391f2e7/d1aabfa58b30a3c18124294a2ad58b47e99f3827c9eeea3226eebfadb32ff9c1.json) · 结论：diagnosis, recommendation:2
  卡片版本：`d1aabfa58b30a3c18124294a2ad58b47e99f3827c9eeea3226eebfadb32ff9c1`
- [case-69a2766b2050118ebd5a](../../../store/cases/case-69a2766b2050118ebd5a/d4924148d4bb974c319ec036d3b0feb12e74ce0807e14eb3366144dcfb5dca1b.json) · 结论：recommendation:4
  卡片版本：`d4924148d4bb974c319ec036d3b0feb12e74ce0807e14eb3366144dcfb5dca1b`
- [case-74b07cb94daa311f36b1](../../../store/cases/case-74b07cb94daa311f36b1/5bb959feaa1abd6769e8731f07bef31e6a5398e3ac5e90355eb3dc87716acc03.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`5bb959feaa1abd6769e8731f07bef31e6a5398e3ac5e90355eb3dc87716acc03`
- [case-7b71b27d8bbbbbd73267](../../../store/cases/case-7b71b27d8bbbbbd73267/b4ae4280e2eff97e0f4b95342e4766b431a4800e3f5e9513bb7af3fe47cc4ff6.json) · 结论：recommendation:3
  卡片版本：`b4ae4280e2eff97e0f4b95342e4766b431a4800e3f5e9513bb7af3fe47cc4ff6`
- [case-7c03fc5d8adf33d51221](../../../store/cases/case-7c03fc5d8adf33d51221/cb0517f80d69679b243db0d067943bdb6f4ba21d02c554f6d31372e44b30a8d5.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cb0517f80d69679b243db0d067943bdb6f4ba21d02c554f6d31372e44b30a8d5`
- [case-7dd020f7c5a81ce99d57](../../../store/cases/case-7dd020f7c5a81ce99d57/d81df5a627020116a2017be145e3e14a868f41c16b4bcde73028231cce309c12.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`d81df5a627020116a2017be145e3e14a868f41c16b4bcde73028231cce309c12`
- [case-805c6c24fdafa908f36d](../../../store/cases/case-805c6c24fdafa908f36d/f194b3e88900e3616c7f4e23661be3b756855377bdf658030e90d3cd8d725891.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f194b3e88900e3616c7f4e23661be3b756855377bdf658030e90d3cd8d725891`
- [case-88135494aacf1f250647](../../../store/cases/case-88135494aacf1f250647/57a228c46065a7d4ca1042724b54d2edcb059190eb5cc778ca4603c76f05e495.json) · 结论：recommendation:4
  卡片版本：`57a228c46065a7d4ca1042724b54d2edcb059190eb5cc778ca4603c76f05e495`
- [case-8b307e33adf3d2817a04](../../../store/cases/case-8b307e33adf3d2817a04/1c10bf51ba7fd3df718b25b0dff68cef3c25c4298a3f469cdb39b1f2f4a69342.json) · 结论：recommendation:1
  卡片版本：`1c10bf51ba7fd3df718b25b0dff68cef3c25c4298a3f469cdb39b1f2f4a69342`
- [case-8d1f62d75e39070e7c62](../../../store/cases/case-8d1f62d75e39070e7c62/435f7cd9e7814e2b91ec124adbb221a6564f2aa5383f82f53d52741dbec1ae5c.json) · 结论：recommendation:1, recommendation:2
  卡片版本：`435f7cd9e7814e2b91ec124adbb221a6564f2aa5383f82f53d52741dbec1ae5c`
- [case-927e26bb7b18f83f2f38](../../../store/cases/case-927e26bb7b18f83f2f38/b04092b74bd21c3068523557d51ef1ecf2b409d3cbae4da6a15734c247c238c3.json) · 结论：recommendation:4
  卡片版本：`b04092b74bd21c3068523557d51ef1ecf2b409d3cbae4da6a15734c247c238c3`
- [case-9cfde635e67a08373fe6](../../../store/cases/case-9cfde635e67a08373fe6/982eab7a03d5c1fcc4e8e16679e5db1498df02c99b487fd16dec6ad3db25bbbe.json) · 结论：recommendation:1, recommendation:3
  卡片版本：`982eab7a03d5c1fcc4e8e16679e5db1498df02c99b487fd16dec6ad3db25bbbe`
- [case-a767fbce6dbdeb152c90](../../../store/cases/case-a767fbce6dbdeb152c90/0a058041e511dfe0eed65cd347c394f17dea116c5003c14f5bbd134582b67448.json) · 结论：recommendation:1, recommendation:4
  卡片版本：`0a058041e511dfe0eed65cd347c394f17dea116c5003c14f5bbd134582b67448`
- [case-ac1b65b76f72e7be3fa6](../../../store/cases/case-ac1b65b76f72e7be3fa6/4c18acdcf19bbc8a5beef7bd7001af73c5edfb7b01e78e4bfa551f37be250362.json) · 结论：recommendation:2
  卡片版本：`4c18acdcf19bbc8a5beef7bd7001af73c5edfb7b01e78e4bfa551f37be250362`
- [case-cfa31a0f8f73caf9c2ab](../../../store/cases/case-cfa31a0f8f73caf9c2ab/814c561836fc8299dd92d6bdc74909b92bf1817dbad4f3a59a4e7c5533491648.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`814c561836fc8299dd92d6bdc74909b92bf1817dbad4f3a59a4e7c5533491648`
- [case-d23537ecc4c87801075a](../../../store/cases/case-d23537ecc4c87801075a/106a520d41fe5ade5716a95762d14efe9408afe630ca45b179912ecb9f57a01e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`106a520d41fe5ade5716a95762d14efe9408afe630ca45b179912ecb9f57a01e`
- [case-e9189514e875ef00f96f](../../../store/cases/case-e9189514e875ef00f96f/26b11c87f7f780eb38679d3d12a8d069f54ea9e47ce3f30fbc0a793832a4b9b3.json) · 结论：recommendation:3
  卡片版本：`26b11c87f7f780eb38679d3d12a8d069f54ea9e47ce3f30fbc0a793832a4b9b3`
- [case-e91d2b9a9a156d1023ec](../../../store/cases/case-e91d2b9a9a156d1023ec/905baa7efe68d0e28715efbd51c136b9dcfb4851cccd9d3570e0f81a23ee95d3.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`905baa7efe68d0e28715efbd51c136b9dcfb4851cccd9d3570e0f81a23ee95d3`
- [case-f4ebb1d613a2d9343ee5](../../../store/cases/case-f4ebb1d613a2d9343ee5/ac1ff7af2e6a1a8b5dd9299c5dfb5e5ebb3a54e1c4af3dac7d565802387f214e.json) · 结论：recommendation:1
  卡片版本：`ac1ff7af2e6a1a8b5dd9299c5dfb5e5ebb3a54e1c4af3dac7d565802387f214e`
