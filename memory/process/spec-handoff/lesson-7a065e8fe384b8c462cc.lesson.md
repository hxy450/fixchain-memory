# 规格或派工与写前读到的源码、主题或映射参考冲突或遗漏时，按源端可观察行为实现并回报规格分歧；只有决策台账中带决策 ID 的取舍才例外，source-notes 登记与转述不算批准

ID：`lesson-7a065e8fe384b8c462cc` · 版本：21

[本主题](index.md)

## 何时使用

页面或数据层实现阶段，规格或派工给出的容器、样式、类型写法、槽位或验收条目与写前读到的源码、主题或映射参考不一致，或验收条目没有列出源码里可见的行为时；重构或模块迁移阶段，规格清单要求改变已与源端一致的现有行为时

## 适用情境

实现者同时读到规格或派工与源布局、源码、主题文件、映射参考或 SDK 声明，规格的具体写法（含验收条目里的列表范围、过滤条件、容器类型、要求新建的槽位、所引源布局、列举顺序、启动去向）与源端可观察行为或参考映射不符，或验收条目漏掉了源码对展示内容的加工；规格对该处只有概括性理由或没有提及。也包括规格的 gap 条目写着“源端是 X、规格要求 Y、按规格实现”，而现有目标实现已与源端一致。派工声明“规格为权威”、规格条款（取值、方向、数量等）与源码运行语义矛盾而已有实现恰好符合源码时同样适用。也包括巡检或修复单的修法与决策台账总则（如核心流程必须真实可用）、工程硬性条款或源端行为冲突，修复者写前同时读到了双方。 也包括上游审计或规格写入了源码没有的防护属性（如“有界去重队列”），或摘要漏写源码里的分支（手势专用的动画时长、一次性引导），而实现者写前手里同时有源码。

## 例外与边界

- 决策台账中有带决策 ID（如 D-、PD-）的条目明确声明与源端不同的取舍（验收条目带决策锚点或 decision_ref），此时按该决策实现，并在报告里写明与源码的差异；规格或派工里的转述值、锚点仍指向源码而 decision_ref 为空的条目不算决策
- 按源端实现时，目标组件不写的属性会带出目标平台自己的默认表现，不等于和源端一致：如 NavDestination 不设 hideTitleBar 时显示系统标题栏，Button 不设 type 时 API 18 起为圆角矩形、之前为胶囊，animateTo 不写 duration 时为 1000ms；源端没有或取值不同的，显式关掉或写成源端的值。

## 原因

规格、派工和映射参考是对源端行为的二手概括，可能写错容器、取值范围或顺序，也可能漏掉可见行为。实现者已读到相反输入，却以符合规格或验收项未列为由保留差异，就会把概括错误落实到代码；重构时同样可能把已正确的行为改偏。这里的偏差是转述错误覆盖已确认的源端语义，而非明确批准的行为取舍。例外条款若只写“规格或决策记录写明取舍”，转述成另一个字面值的验收条目也会被当成决策；“标注差异”又会被读成目标相对源端的收敛写进笔记即可保留。

## 做法

1. 写码前对冲突点逐一取舍：先查决策台账有无带决策 ID 的条目覆盖该差异；没有就以源端可观察行为为准实现（规格只有概括性理由，或把源资源值转述成另一个字面值、锚点仍是源码时同样如此）；涉及 API 签名的以本地 SDK 声明为准。验收条目标注了源码出处时，打开该出处核对。
2. 源码里有、验收条目没写的可见行为，不能据此判定可删：按源码实现；做不了就登记占位，并在报告未决项里写明降级。
3. 在转换或迁移报告里列出与规格不同的每一处及依据，供规格阶段回改；不要为了与规格一致而删掉已确认的源端语义，也不要在注释写“交验证复核”后仍按规格值改掉已符合源码的实现。
4. 重构或模块迁移默认保持现有行为：现有实现已与源端一致、只有规格清单不同时，改规格或登记决策，不按清单改代码行为；真机验证也按源端期望断言，不把“符合当前规格”当作通过依据。
5. 执行巡检或修复单时同样对照台账与工程硬性条款：修复单把某项失败语义扩大成阻断核心功能等与台账冲突的要求时，按台账与源端行为实现，并在回执里标出与修复单的分歧。
6. 上游审计或规格加入源码没有的属性（去重、条数上限、点击清空）或漏写源码分支时，同样以源码为准实现，在交接里写明冲突；确需目标侧保护的另列为适配策略，说明对可见结果的影响后交负责方确认。
7. “标注差异”只记录规格与源码的分歧，实现仍按源端；目标相对源端少了可见行为（弹窗个数、回调次数、Toast）时不属于可标注的差异，要么按源端实现，要么作为待批决策写入台账或 handback 的 decision_gaps 等待裁决，source-notes 与注释里的登记不算批准。

来源支持：38 张卡 · 已知 20 次迁移（部分未记录） · 已知 19 个应用（部分未记录）

## 来源（按需复核）

- [case-0635d764a335bf75e7a8](../../../store/cases/case-0635d764a335bf75e7a8/c6bcc05ffa1e7fdff7f7dfe57084d7a9bf3e54b6ed675a286bb281125353f6db.json) · 结论：recommendation:3
  卡片版本：`c6bcc05ffa1e7fdff7f7dfe57084d7a9bf3e54b6ed675a286bb281125353f6db`
- [case-0848ab137044cb92d1bc](../../../store/cases/case-0848ab137044cb92d1bc/67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939.json) · 结论：diagnosis
  卡片版本：`67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939`
- [case-0a19acd6cfea1aafecbe](../../../store/cases/case-0a19acd6cfea1aafecbe/5ea260b14693efafbfa932f87983796724e9f3287717e3db0e987c4dab015341.json) · 结论：recommendation:3
  卡片版本：`5ea260b14693efafbfa932f87983796724e9f3287717e3db0e987c4dab015341`
- [case-1674c354526c95ef6758](../../../store/cases/case-1674c354526c95ef6758/47705d6e30a1060ba67e60537016fd67dc71a28874f55c5bd9da9c92dfb23db6.json) · 结论：recommendation:2
  卡片版本：`47705d6e30a1060ba67e60537016fd67dc71a28874f55c5bd9da9c92dfb23db6`
- [case-1d6dca36cb9c3cec5d87](../../../store/cases/case-1d6dca36cb9c3cec5d87/5212fffae491f8c2c2e034084697c2d2b5e1ac984d86fda13c269ab21365a697.json) · 结论：diagnosis, recommendation:2
  卡片版本：`5212fffae491f8c2c2e034084697c2d2b5e1ac984d86fda13c269ab21365a697`
- [case-29fdf1fe3faadb5933b9](../../../store/cases/case-29fdf1fe3faadb5933b9/c925a5dbedff7d8c688618259c5b5a062d3161ea25d04d61b51777b7b7f1dc10.json) · 结论：recommendation:2
  卡片版本：`c925a5dbedff7d8c688618259c5b5a062d3161ea25d04d61b51777b7b7f1dc10`
- [case-3094b57f19bdd601c03e](../../../store/cases/case-3094b57f19bdd601c03e/80916cf4d6a529c432844f744680880a5f8f130eac2271998878fdc2a434cae9.json) · 结论：recommendation:2
  卡片版本：`80916cf4d6a529c432844f744680880a5f8f130eac2271998878fdc2a434cae9`
- [case-3393a7b63a1c499d3e05](../../../store/cases/case-3393a7b63a1c499d3e05/ea0ca8f20c4d4aa1b2ced3d53b43ab00e1db258954ddeb1a204db4418122fa82.json) · 结论：diagnosis, recommendation:3
  卡片版本：`ea0ca8f20c4d4aa1b2ced3d53b43ab00e1db258954ddeb1a204db4418122fa82`
- [case-34903093a988aad52061](../../../store/cases/case-34903093a988aad52061/9ce51b00db4b76919a643adb63a75905e441215ab6c6f8938e97d1e8b378a26a.json) · 结论：diagnosis, recommendation:2
  卡片版本：`9ce51b00db4b76919a643adb63a75905e441215ab6c6f8938e97d1e8b378a26a`
- [case-356f707ace6e648548be](../../../store/cases/case-356f707ace6e648548be/d46229cb7e5d5e313ac450f289c31ab99ead8e04ba6ee82b873806a28e8ab8a6.json) · 结论：recommendation:4
  卡片版本：`d46229cb7e5d5e313ac450f289c31ab99ead8e04ba6ee82b873806a28e8ab8a6`
- [case-3ceab2782faa0c414d88](../../../store/cases/case-3ceab2782faa0c414d88/fcad0a260c3b47fd445d25c8022c0a53977316738810b6c684ce6846d949fa6c.json) · 结论：recommendation:3
  卡片版本：`fcad0a260c3b47fd445d25c8022c0a53977316738810b6c684ce6846d949fa6c`
- [case-3db1068ed462e12cf813](../../../store/cases/case-3db1068ed462e12cf813/2e50ba55f9c2ba3ab72676f8b9da9f8cc2e6e49250013c3ce023cfef75941c4d.json) · 结论：recommendation:4
  卡片版本：`2e50ba55f9c2ba3ab72676f8b9da9f8cc2e6e49250013c3ce023cfef75941c4d`
- [case-3f05228d17f878067234](../../../store/cases/case-3f05228d17f878067234/3adb509e1d642718f8f00182ba9f00520c6b9cf7046013fd91de2f318c13511e.json) · 结论：recommendation:2
  卡片版本：`3adb509e1d642718f8f00182ba9f00520c6b9cf7046013fd91de2f318c13511e`
- [case-58b7b9c32dd320dca714](../../../store/cases/case-58b7b9c32dd320dca714/8678fab193b1a43498df4539b3ae33301905e4c76320f78ec997fde0bbee3171.json) · 结论：diagnosis, recommendation:3
  卡片版本：`8678fab193b1a43498df4539b3ae33301905e4c76320f78ec997fde0bbee3171`
- [case-5e250111257a35bc9558](../../../store/cases/case-5e250111257a35bc9558/169d4323b9ab4c1fd75f4a8ac8ac27a278814e8b043e90c7be96df05c1481628.json) · 结论：diagnosis, recommendation:2
  卡片版本：`169d4323b9ab4c1fd75f4a8ac8ac27a278814e8b043e90c7be96df05c1481628`
- [case-6448a485599bfc0740c6](../../../store/cases/case-6448a485599bfc0740c6/6a0c664b4b08e5af93142cada5ed1a65cd5c23d174419c3f0df2e98fbab947dd.json) · 结论：recommendation:3
  卡片版本：`6a0c664b4b08e5af93142cada5ed1a65cd5c23d174419c3f0df2e98fbab947dd`
- [case-64d73b23ce87a7bad738](../../../store/cases/case-64d73b23ce87a7bad738/923d7e75279392f0aff05903f38c0f442ba0de48f557e3b8a7ef57b42668f3b7.json) · 结论：diagnosis, recommendation:1, recommendation:3, recommendation:4
  卡片版本：`923d7e75279392f0aff05903f38c0f442ba0de48f557e3b8a7ef57b42668f3b7`
- [case-730269321014e7e1d765](../../../store/cases/case-730269321014e7e1d765/f2182175508ab3b6202fd241541f04e06ce3c88cbc2b172db564f7d39223f256.json) · 结论：recommendation:2
  卡片版本：`f2182175508ab3b6202fd241541f04e06ce3c88cbc2b172db564f7d39223f256`
- [case-7c2d5eb3b8d385b5c7b7](../../../store/cases/case-7c2d5eb3b8d385b5c7b7/4d6823d1fa56a1665555457f946dc7471aa54f8e062a23e3aaab559926ff4288.json) · 结论：diagnosis, recommendation:3
  卡片版本：`4d6823d1fa56a1665555457f946dc7471aa54f8e062a23e3aaab559926ff4288`
- [case-7e6984a7fa6d5845737b](../../../store/cases/case-7e6984a7fa6d5845737b/98a26ca547fd9a5989af55e5c2126a2731c09a03735b909f76185cb5ea098af1.json) · 结论：diagnosis
  卡片版本：`98a26ca547fd9a5989af55e5c2126a2731c09a03735b909f76185cb5ea098af1`
- [case-7f41c5604c3a5213023b](../../../store/cases/case-7f41c5604c3a5213023b/f433d330cfc3f6040de994c3914fa4c5c801b8bf03e51db596b94260b5c0eb64.json) · 结论：diagnosis, recommendation:3
  卡片版本：`f433d330cfc3f6040de994c3914fa4c5c801b8bf03e51db596b94260b5c0eb64`
- [case-8128c57ee5fb2e4f49d1](../../../store/cases/case-8128c57ee5fb2e4f49d1/2d311b6ded4f7bab98eb58a772af3332ed111ab1f877fdd07ad07dd44da92bc4.json) · 结论：diagnosis, recommendation:2
  卡片版本：`2d311b6ded4f7bab98eb58a772af3332ed111ab1f877fdd07ad07dd44da92bc4`
- [case-8572b9913886046a4b8f](../../../store/cases/case-8572b9913886046a4b8f/f1c365fc45019f8fb8b2933f79263ed78666e63403a5d85b4a737e4b7fb0b650.json) · 结论：recommendation:3
  卡片版本：`f1c365fc45019f8fb8b2933f79263ed78666e63403a5d85b4a737e4b7fb0b650`
- [case-86c8fa271c070b09cb92](../../../store/cases/case-86c8fa271c070b09cb92/48395b7252c46a2e4730d7692ba6ea2b12bec2e73787a3ea5dd996530118aa75.json) · 结论：recommendation:3
  卡片版本：`48395b7252c46a2e4730d7692ba6ea2b12bec2e73787a3ea5dd996530118aa75`
- [case-8c249997059a2524ea7b](../../../store/cases/case-8c249997059a2524ea7b/9f3dd6caad0337961c0b6cd6de966bc043c2aaf7c3f828916b1e640473e33889.json) · 结论：recommendation:3
  卡片版本：`9f3dd6caad0337961c0b6cd6de966bc043c2aaf7c3f828916b1e640473e33889`
- [case-8dd5c1f1f269d142cc22](../../../store/cases/case-8dd5c1f1f269d142cc22/2b14510cd580c3dae491f2c27cf06ea340632680c0f93d1e7d81091e868e8352.json) · 结论：diagnosis
  卡片版本：`2b14510cd580c3dae491f2c27cf06ea340632680c0f93d1e7d81091e868e8352`
- [case-8fced432ea0fe7c8b86f](../../../store/cases/case-8fced432ea0fe7c8b86f/6242ca91d9d40d71d9cd09318b8825d14d824f3b345375a1c44297019c787227.json) · 结论：recommendation:2
  卡片版本：`6242ca91d9d40d71d9cd09318b8825d14d824f3b345375a1c44297019c787227`
- [case-91084f18203ecc5e7036](../../../store/cases/case-91084f18203ecc5e7036/d9ad5d1c63c98cfff7de4762523378aaa11f140e2a604849f70f767dd0dd60cb.json) · 结论：recommendation:2
  卡片版本：`d9ad5d1c63c98cfff7de4762523378aaa11f140e2a604849f70f767dd0dd60cb`
- [case-97a40a9d2dce65dc9f9c](../../../store/cases/case-97a40a9d2dce65dc9f9c/333d237e2652b904561cea3c16d13d359d7987168f84abbc906b6e2decc38bd1.json) · 结论：diagnosis, recommendation:3
  卡片版本：`333d237e2652b904561cea3c16d13d359d7987168f84abbc906b6e2decc38bd1`
- [case-9e50f3aa8db41be6d2fe](../../../store/cases/case-9e50f3aa8db41be6d2fe/d9f96b2779c886d84c1048d0a3139abdc0394827e6a173585300dccf8e6140b4.json) · 结论：diagnosis, recommendation:1
  卡片版本：`d9f96b2779c886d84c1048d0a3139abdc0394827e6a173585300dccf8e6140b4`
- [case-b2793695ef65617c820a](../../../store/cases/case-b2793695ef65617c820a/13b912584a6021a81b9566982f566a86e7d65dbd86cc038dd7c14d5c48a97e2c.json) · 结论：diagnosis, recommendation:4
  卡片版本：`13b912584a6021a81b9566982f566a86e7d65dbd86cc038dd7c14d5c48a97e2c`
- [case-d2af95bbdf5a9de4175f](../../../store/cases/case-d2af95bbdf5a9de4175f/5dfc2f09abdf556310f62eea6dbfdcb106136c00d251ed5452da623f27393f7c.json) · 结论：diagnosis
  卡片版本：`5dfc2f09abdf556310f62eea6dbfdcb106136c00d251ed5452da623f27393f7c`
- [case-e74edb1116e46accfed6](../../../store/cases/case-e74edb1116e46accfed6/fa66bad3934fed57a9996fec0c168c19a6b00bcdd13ec5f8c4e6be63c8d4d626.json) · 结论：recommendation:2, recommendation:3
  卡片版本：`fa66bad3934fed57a9996fec0c168c19a6b00bcdd13ec5f8c4e6be63c8d4d626`
- [case-efe142b20bd2193d99da](../../../store/cases/case-efe142b20bd2193d99da/ec105b9e47b7e78297df2d3a39ad24fac28e69846800c73141fdea2b1ceed33f.json) · 结论：recommendation:5
  卡片版本：`ec105b9e47b7e78297df2d3a39ad24fac28e69846800c73141fdea2b1ceed33f`
- [case-f85c825bb16d5a79901c](../../../store/cases/case-f85c825bb16d5a79901c/dcb3f8ad8dfbf5f829298f74ff117d5426e594caeb4ca17d8d771e44ab37c538.json) · 结论：recommendation:3
  卡片版本：`dcb3f8ad8dfbf5f829298f74ff117d5426e594caeb4ca17d8d771e44ab37c538`
- [case-fa7bbda457517260efc4](../../../store/cases/case-fa7bbda457517260efc4/d39b4716c842b808a24884332b3a0c9cf76450e7070e7eb4b1c452005db1d53c.json) · 结论：recommendation:2
  卡片版本：`d39b4716c842b808a24884332b3a0c9cf76450e7070e7eb4b1c452005db1d53c`
- [case-fe9e7a0905bfe755e601](../../../store/cases/case-fe9e7a0905bfe755e601/e9bb652ecd55cb22c15a61fba9152d811981f66091c131ec0b6ae05862d12d10.json) · 结论：recommendation:3
  卡片版本：`e9bb652ecd55cb22c15a61fba9152d811981f66091c131ec0b6ae05862d12d10`
- [case-ff24fb8ea8e66a1cadd5](../../../store/cases/case-ff24fb8ea8e66a1cadd5/2b2cc5166faf69734346f5c8e9833eed1c19741c9aca1c2258f55d972e59dee2.json) · 结论：diagnosis
  卡片版本：`2b2cc5166faf69734346f5c8e9833eed1c19741c9aca1c2258f55d972e59dee2`
