# 沿用已生成页面、兄弟任务的写法或已有解析函数前，回到源码核对该片段的语义

ID：`lesson-e9c6e8ef1b29a6fe9c26` · 版本：24

[本主题](index.md)

## 何时使用

页面转换、公共组件抽取、切片接线或页面重建阶段，参照已生成页面中的同名控件、弹窗、列表、顶栏或导航栈写法时；数据层为新增接口方法复用已有的解析、封装函数时；复用工程已有的共享状态 key 时；按“与 Android 1:1 对齐”修改已有页面（含基线遗留骨架）时；在已有按钮、工具栏或面板上按 Android 契约改写时；把已转换页面的逻辑下沉到服务或 ViewModel 时

## 适用情境

后写的 worker 同时读到源码与先前 agent 已生成的目标代码片段（@Builder 控件、输入弹窗、弹窗承载方式、列表键函数、顶栏折叠、图标控件行、安全控件样式、全屏遮罩、onReady 取栈写法、共享状态 key、登录结果解析函数等），准备当作项目约定直接沿用。或对齐任务在一个与源端结构不同的既有页面上进行，写者已读到源布局 XML。 也包括后一批执行代理把同批尚未验收的兄弟页（如只回显接口 JSON 的页面）当作模板，照同一模式写出更多页面。也包括 1:1 返修重写已有片段时，沿用目标端已有的尺寸、颜色、限制属性（如三框统一的 maxLength、硬编码字色）或注释里的结论（“源码未设，保真”“已裁定”），以及以仓内同族页面为模板复刻输入行时照搬其图标尺寸与光标色。 也包括目标页面在本轮前已有一版可用实现（占位按钮各带回调、页内简化面板、既有字号与字数上限），本轮契约已写明 Android 的按钮 → 动作绑定、跳转目标与参数及数值，写者只换图标、文字或颜色。也包括先例里夹带登记为不确定、近似或“需真机校对”的取值（弹窗族底色与圆角、折叠头部近似、M2 工具栏度量），或行为类先例（弹窗回调接线时序、链式弹层参数、解析循环、定位写法）只经过类型检查。也包括服务或 VM 抽取时，把页面里已写的切片区间、空输入分支或同名 API 近似原样搬进服务，并在注释里写成“等价 Android”的新契约。

## 例外与边界

- 第 1、5 步说的“源中没有的属性”指源端实际没有这个值，不是源布局 XML 里没写：没写的属性先顺着控件 style、主题和框架默认解析出实际值；值来自主题或框架、又和目标端默认不同时，目标端要显式写出，不按“源布局没写”删掉。例如主题继承 Theme.Material 一族、没另设 textCursorDrawable 时，输入框光标按主题的 colorControlActivated（没覆盖时取 colorAccent）着色，而 TextInput 的 caretColor 不写时是 #007DFF；源图片视图不写具体尺寸时，位图按所在密度桶显示成固定 dp（dp = px × 160 ÷ 桶的 dpi），目标端 Image 要按算出的 dp 写宽高

## 原因

已有目标代码可能带有尚未暴露的偏差，或依赖原来的输入来源、状态更新、挂载方式与生命周期。把它直接当成项目约定，会让先例覆盖当前已经读到的源端语义，并把同一偏差复制到更多文件。来源中的这些先例尚未经相应运行验证，不能仅凭存在相似写法推断当前场景可用；对齐已有页面时，旧骨架也可能包含源端没有的结构。另一应用的返修会话三次出现同一机制：以同族页面为模板写弹窗输入行，沿用其 24×24 图标和蓝色光标而没解析源 drawable；改写密码页时把只在一个源控件上的 maxLength 写回三个框、把未声明的字色硬编码；把旧注释“组头不可点，保真”当作源端结论继续扩写。 已有回调与数值同样是待核对的先例：只换显示内容会把旧槽位的回调带到新按钮上，页内简化面板、旧字号与旧字数上限也会以“保留既有实现”为名留下。另一应用的漫画阅读页如此：“票”按钮沿用旧槽位回调跳到购买章节页，底部目录仍开页内面板，字号与字数上限未按契约修改。

## 做法

1. 沿用前逐个核对片段在源码里对应的行为：参数是否随状态变化、输入约束是否真的阻止显示、条目更新后键是否变化、折叠是否连续、取值来源（响应头还是响应体）是否相同、本页与先例页的挂载方式（压栈还是嵌入容器）是否相同；核对通过再落盘，已有代码不能代替对源码的核对。以同族页面为代码模板时只复用结构和逻辑，复制来的每个尺寸、颜色和修饰符都回到当前源布局逐项核对，源中没有的属性不带入。
2. 已有写法与本处源码不一致时按源码实现，并在报告写明差异，不把近似复制到新文件。
3. 先例本身没有经过运行验证（弹窗打开路径、真机截图）时，不以“先例能用”推断可运行；某处写法被修复后，搜索同一写法的其他页面一并核对。
4. 对齐既有页面时先按源 XML 列组件清单（背景、标题栏、卡片子项、主按钮文案、页签/ViewPager、空态），与现有组件树逐项比对；源端不存在的区块替换，不在旧骨架上只调尺寸。
5. 旧代码注释里的结论（“源码未设/保真/已裁定”）当作待核实的假设，用源码和框架默认行为重新验证后再保留；用 replace_all 或多控件模板批量改写前，确认一并写回的每个属性在每个对应源控件上确实存在。
6. 在已有按钮或面板上对齐时，先按源端监听代码列“按钮 → 点击目标”表，并把契约中的数值与跳转（字号、字数上限、目标页与参数）逐条映射到现有表达式，再逐个改写；只换图标、文字或颜色不算对齐。改完列出每个按钮的资源与 onClick 目标：两个按钮指向同一目标、或某个分支失去入口时回源码复核；单独改一个按钮的动作时，把它原来承担的动作迁到 Android 中对应的按钮。
7. 先例中登记为不确定、近似或“需真机校对”的值不当作已验证的族定值沿用；行为类先例（回调接线、弹层参数、定位写法、解析循环）先确认已运行验证，类型检查通过不代表行为正确。发现先例与源不符时改正先例或登记，不为“保持一致”沿用。
8. 把页面逻辑下沉到服务或 VM 时，以源码为准复核被搬运的每个分支与区间，不把页面里的近似写成服务契约或注释里的“等价”结论。

## 可选检查

- 对齐既有页面后，用契约关键值（目标页名、数值、状态参数）检索本次改动处，确认没有只停留在样式层。

来源支持：67 张卡 · 已知 22 次迁移（部分未记录） · 已知 21 个应用（部分未记录）

## 来源（按需复核）

- [case-0693d5ce6cf6356203d5](../../../store/cases/case-0693d5ce6cf6356203d5/aa6dd448e4eb58a219d0e7ef55b42b7eced7155acd10154b6a307a8663ad74eb.json) · 结论：recommendation:2
  卡片版本：`aa6dd448e4eb58a219d0e7ef55b42b7eced7155acd10154b6a307a8663ad74eb`
- [case-0848ab137044cb92d1bc](../../../store/cases/case-0848ab137044cb92d1bc/67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939.json) · 结论：diagnosis, recommendation:2
  卡片版本：`67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939`
- [case-0f6a415a98c875e01440](../../../store/cases/case-0f6a415a98c875e01440/22d4dcdbd8d2f93041dd54e4f5642323598e13fd41fbc7eb211fd165b4ed59c3.json) · 结论：recommendation:2
  卡片版本：`22d4dcdbd8d2f93041dd54e4f5642323598e13fd41fbc7eb211fd165b4ed59c3`
- [case-1740a4d06903ea105e81](../../../store/cases/case-1740a4d06903ea105e81/a9addcc0ea437abb0fc98b9051c7362476e857693b158c1870ccaff1c9bf915a.json) · 结论：recommendation:2
  卡片版本：`a9addcc0ea437abb0fc98b9051c7362476e857693b158c1870ccaff1c9bf915a`
- [case-18113e210e1369d79e1d](../../../store/cases/case-18113e210e1369d79e1d/4ec690ce5cb94819e0d93b32dea340323c5d7a626111d94f003ef098674639d5.json) · 结论：recommendation:3
  卡片版本：`4ec690ce5cb94819e0d93b32dea340323c5d7a626111d94f003ef098674639d5`
- [case-1a45d524753afa529084](../../../store/cases/case-1a45d524753afa529084/e8e33584d48598f9414718581e60f94dc6d4bdbfb9d5b36cd6d48008c94e2f10.json) · 结论：diagnosis
  卡片版本：`e8e33584d48598f9414718581e60f94dc6d4bdbfb9d5b36cd6d48008c94e2f10`
- [case-1b07986db5d21966ae6d](../../../store/cases/case-1b07986db5d21966ae6d/f659b7dffdcc5d1ac41d283c0ff58fb149c5a9001a86ed67e3182930ffff4dd1.json) · 结论：recommendation:2
  卡片版本：`f659b7dffdcc5d1ac41d283c0ff58fb149c5a9001a86ed67e3182930ffff4dd1`
- [case-1d1640849d48e2a8a1f3](../../../store/cases/case-1d1640849d48e2a8a1f3/45a4217fad4107e9de24667a3b918c67189ff9c074ef5e32639fcefbdbff5aec.json) · 结论：recommendation:3
  卡片版本：`45a4217fad4107e9de24667a3b918c67189ff9c074ef5e32639fcefbdbff5aec`
- [case-1ff61bb8eea97c7cac7f](../../../store/cases/case-1ff61bb8eea97c7cac7f/082345036ba37e0f3a69254fe6bacb1b48ddf3c53f9de3c606888e83795320a0.json) · 结论：recommendation:4
  卡片版本：`082345036ba37e0f3a69254fe6bacb1b48ddf3c53f9de3c606888e83795320a0`
- [case-2974b52ef0b415dbf4bc](../../../store/cases/case-2974b52ef0b415dbf4bc/c7cbcacb979e65119f7caab06c85f7023af9285cd889b0613a24889558f21aa3.json) · 结论：diagnosis, recommendation:2
  卡片版本：`c7cbcacb979e65119f7caab06c85f7023af9285cd889b0613a24889558f21aa3`
- [case-2e5a8c9bed405f41a6ce](../../../store/cases/case-2e5a8c9bed405f41a6ce/9836a99249b69f0162ece7f5fbc365ff691b8acce684ac50f0d1ffcbd82100a5.json) · 结论：diagnosis
  卡片版本：`9836a99249b69f0162ece7f5fbc365ff691b8acce684ac50f0d1ffcbd82100a5`
- [case-3045f4019d7d543e18ca](../../../store/cases/case-3045f4019d7d543e18ca/2d96e8e412fe7051eadf2b0ba2655ebed61ff4e00228f5b46ae371d6f3dbc89c.json) · 结论：diagnosis
  卡片版本：`2d96e8e412fe7051eadf2b0ba2655ebed61ff4e00228f5b46ae371d6f3dbc89c`
- [case-31852e28af4327a408a3](../../../store/cases/case-31852e28af4327a408a3/a57624b9d72fc6eefc343a63820c1e8ef8b8fb9682e471c90a75d9042244137e.json) · 结论：diagnosis, recommendation:3
  卡片版本：`a57624b9d72fc6eefc343a63820c1e8ef8b8fb9682e471c90a75d9042244137e`
- [case-32e10a93f9a585a4ef50](../../../store/cases/case-32e10a93f9a585a4ef50/dc3d5948caea42442064f23665042da1eabf649b33f5159956c46c0dad35ddd7.json) · 结论：recommendation:3
  卡片版本：`dc3d5948caea42442064f23665042da1eabf649b33f5159956c46c0dad35ddd7`
- [case-37ef7d33ab4655385e6f](../../../store/cases/case-37ef7d33ab4655385e6f/2693b4069eee7c06ab98a47ee94a777f888a7041ab1542a13a2081f07ff6def6.json) · 结论：recommendation:2
  卡片版本：`2693b4069eee7c06ab98a47ee94a777f888a7041ab1542a13a2081f07ff6def6`
- [case-3b8b620c1c7fa2848a34](../../../store/cases/case-3b8b620c1c7fa2848a34/8f4ccc89c925d1946e75c49339a8eebe2ec2feed5ce4cdd4cdc5a3d0ee059eee.json) · 结论：diagnosis, recommendation:2
  卡片版本：`8f4ccc89c925d1946e75c49339a8eebe2ec2feed5ce4cdd4cdc5a3d0ee059eee`
- [case-45230e39613edd881823](../../../store/cases/case-45230e39613edd881823/e2b43bb1161ddb4e4cc752c5c779c5b029c5900b74ab4df46608ed55fbfd390a.json) · 结论：recommendation:5
  卡片版本：`e2b43bb1161ddb4e4cc752c5c779c5b029c5900b74ab4df46608ed55fbfd390a`
- [case-4be691bdebc8589136d1](../../../store/cases/case-4be691bdebc8589136d1/9cf2945adfee9dfe43aa5e03f3664dfbefc01952d4ff4139245d666d82bb0df1.json) · 结论：diagnosis, recommendation:2
  卡片版本：`9cf2945adfee9dfe43aa5e03f3664dfbefc01952d4ff4139245d666d82bb0df1`
- [case-4fcc5b67ed9185e18044](../../../store/cases/case-4fcc5b67ed9185e18044/3e1ffaf8aa33f419dc54f5f8cb7964803182c7655d3644942dab38cebfa6c6d7.json) · 结论：recommendation:2
  卡片版本：`3e1ffaf8aa33f419dc54f5f8cb7964803182c7655d3644942dab38cebfa6c6d7`
- [case-502236d33abfbc31bb74](../../../store/cases/case-502236d33abfbc31bb74/c4cd3920460c2bbb35b149c91e1cd5e3ee33ecc4b7649ebdd5a893bc131343e8.json) · 结论：diagnosis, recommendation:2
  卡片版本：`c4cd3920460c2bbb35b149c91e1cd5e3ee33ecc4b7649ebdd5a893bc131343e8`
- [case-50d84809509dfadabf5c](../../../store/cases/case-50d84809509dfadabf5c/0d090766e8b389f8593c3cfe309f08397e8f4c59a5d8ebca7dead255cbc826f9.json) · 结论：recommendation:3
  卡片版本：`0d090766e8b389f8593c3cfe309f08397e8f4c59a5d8ebca7dead255cbc826f9`
- [case-526d6b56241863d015dd](../../../store/cases/case-526d6b56241863d015dd/26ba9899c29ff7e0ddbdb167c4e1efd78f4587bc31afe5c7c8739f83652e332c.json) · 结论：recommendation:6
  卡片版本：`26ba9899c29ff7e0ddbdb167c4e1efd78f4587bc31afe5c7c8739f83652e332c`
- [case-5a84af0e2f5c593b9f0c](../../../store/cases/case-5a84af0e2f5c593b9f0c/241e1070ab6f176ddba07b471d853674dfaf2f0954e143bd7ff3f8087d4c9edf.json) · 结论：diagnosis, recommendation:5
  卡片版本：`241e1070ab6f176ddba07b471d853674dfaf2f0954e143bd7ff3f8087d4c9edf`
- [case-5b1b0e2ce03be0dc6d37](../../../store/cases/case-5b1b0e2ce03be0dc6d37/f2441ab00bdd749997c79ceb45b30f2bc59c06061ca2ab50ecf931335880e64f.json) · 结论：diagnosis, recommendation:3
  卡片版本：`f2441ab00bdd749997c79ceb45b30f2bc59c06061ca2ab50ecf931335880e64f`
- [case-5ecf26767bdc7a1be838](../../../store/cases/case-5ecf26767bdc7a1be838/bb22e9455a975d3c2463fb6c76f60c8cbb39f88fe1e887b7edafdd378f453b9d.json) · 结论：diagnosis, recommendation:2
  卡片版本：`bb22e9455a975d3c2463fb6c76f60c8cbb39f88fe1e887b7edafdd378f453b9d`
- [case-605ca2c835a2d8b2950f](../../../store/cases/case-605ca2c835a2d8b2950f/0593c909a4d1bb21f1ab8643330e6a81133ac0c05a02268c71af9b6f6eb19743.json) · 结论：recommendation:3
  卡片版本：`0593c909a4d1bb21f1ab8643330e6a81133ac0c05a02268c71af9b6f6eb19743`
- [case-6597b7f7858db941262c](../../../store/cases/case-6597b7f7858db941262c/50fe73ab54a210b3b654d00053fb33cfc3884c05cb480a72c674e2319ab85395.json) · 结论：recommendation:5
  卡片版本：`50fe73ab54a210b3b654d00053fb33cfc3884c05cb480a72c674e2319ab85395`
- [case-66f3c1649b7b5c4f38b5](../../../store/cases/case-66f3c1649b7b5c4f38b5/7f7ed4e0236f9127dde1023e702b9d4e0c2342c4e687a8f76b7607353dc06101.json) · 结论：diagnosis, recommendation:2
  卡片版本：`7f7ed4e0236f9127dde1023e702b9d4e0c2342c4e687a8f76b7607353dc06101`
- [case-701f2e2280bcc31423bd](../../../store/cases/case-701f2e2280bcc31423bd/5ba123933f7a9416b06e093627f8517eac62ca4450a4847fa770373003bca484.json) · 结论：recommendation:5
  卡片版本：`5ba123933f7a9416b06e093627f8517eac62ca4450a4847fa770373003bca484`
- [case-747484a613e86334516d](../../../store/cases/case-747484a613e86334516d/e6f1492062b23caf01df2cfaba42ba9fe7d42a88874ea867b6486e7df26deb2d.json) · 结论：recommendation:4
  卡片版本：`e6f1492062b23caf01df2cfaba42ba9fe7d42a88874ea867b6486e7df26deb2d`
- [case-74bcab538b062ee7cac8](../../../store/cases/case-74bcab538b062ee7cac8/d7d05a91de07d20bd578b3660b24a1bb63550c903f045058d9f06bbfa5c8f253.json) · 结论：recommendation:4
  卡片版本：`d7d05a91de07d20bd578b3660b24a1bb63550c903f045058d9f06bbfa5c8f253`
- [case-7825d414bc05105dc41b](../../../store/cases/case-7825d414bc05105dc41b/403a90ffcad1bae7259f94cdf71c81065d56830b30c2d8e38dbc5fbfead3fb33.json) · 结论：diagnosis, recommendation:3
  卡片版本：`403a90ffcad1bae7259f94cdf71c81065d56830b30c2d8e38dbc5fbfead3fb33`
- [case-784ba4ab52f98f7156b6](../../../store/cases/case-784ba4ab52f98f7156b6/de4cbe05803cb16a24e9292f86fd2cb1e43e1103c7ab08cbb58b2f68c1e4da6f.json) · 结论：diagnosis, recommendation:2
  卡片版本：`de4cbe05803cb16a24e9292f86fd2cb1e43e1103c7ab08cbb58b2f68c1e4da6f`
- [case-79781a308d7df8726820](../../../store/cases/case-79781a308d7df8726820/a7bb0806e65fb05dd7a4c8281c4b7dc4bdd0d3b038ea5c7e0b6f654e856da260.json) · 结论：recommendation:2
  卡片版本：`a7bb0806e65fb05dd7a4c8281c4b7dc4bdd0d3b038ea5c7e0b6f654e856da260`
- [case-7bc774bebe74d00dfa24](../../../store/cases/case-7bc774bebe74d00dfa24/d58690f8192aa77c7d34f1fb5c80e369579da4423ee1d3cd47d45031c2f10ed4.json) · 结论：recommendation:3
  卡片版本：`d58690f8192aa77c7d34f1fb5c80e369579da4423ee1d3cd47d45031c2f10ed4`
- [case-84754321501fb68838ca](../../../store/cases/case-84754321501fb68838ca/6d8947b991baae4347c6ef5c48fd86089b005928f2e911d848966c8096734f4d.json) · 结论：recommendation:2
  卡片版本：`6d8947b991baae4347c6ef5c48fd86089b005928f2e911d848966c8096734f4d`
- [case-85baa9234cc4f4798784](../../../store/cases/case-85baa9234cc4f4798784/1def5cc54f97685d608413bd1596cf5f814bbe76e86abea7fcaa749fcfe837a8.json) · 结论：recommendation:2
  卡片版本：`1def5cc54f97685d608413bd1596cf5f814bbe76e86abea7fcaa749fcfe837a8`
- [case-8dd5c1f1f269d142cc22](../../../store/cases/case-8dd5c1f1f269d142cc22/2b14510cd580c3dae491f2c27cf06ea340632680c0f93d1e7d81091e868e8352.json) · 结论：diagnosis, recommendation:3
  卡片版本：`2b14510cd580c3dae491f2c27cf06ea340632680c0f93d1e7d81091e868e8352`
- [case-8f78074db5808aa23638](../../../store/cases/case-8f78074db5808aa23638/0966daa22f7b338de3eec173caa8b99dfab53369d1bc29370bc37cd6b1ba1b5b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`0966daa22f7b338de3eec173caa8b99dfab53369d1bc29370bc37cd6b1ba1b5b`
- [case-9058ac868b6feb3a04e0](../../../store/cases/case-9058ac868b6feb3a04e0/e52f93ae97e01ff42a696fa303c481a2296eeed9c0d7cdd2eff1441fcdd31c05.json) · 结论：recommendation:1
  卡片版本：`e52f93ae97e01ff42a696fa303c481a2296eeed9c0d7cdd2eff1441fcdd31c05`
- [case-9174c62c22f8d979372e](../../../store/cases/case-9174c62c22f8d979372e/a45ff3de1b025cb7268622fb5b5444b97546a558107af1b6ae9e9438d2eefeb8.json) · 结论：recommendation:3
  卡片版本：`a45ff3de1b025cb7268622fb5b5444b97546a558107af1b6ae9e9438d2eefeb8`
- [case-94a16d75664ea9775e5e](../../../store/cases/case-94a16d75664ea9775e5e/7906877e6458d42fc54e172c4ec31cda78902fa57de79a7e354f1b8b495094d7.json) · 结论：recommendation:5
  卡片版本：`7906877e6458d42fc54e172c4ec31cda78902fa57de79a7e354f1b8b495094d7`
- [case-997587966a65e79790b5](../../../store/cases/case-997587966a65e79790b5/12b070379e687ad94d5d0a1eb8052b18c4aa79628acafeaa9d37d11fa2f322c4.json) · 结论：recommendation:4
  卡片版本：`12b070379e687ad94d5d0a1eb8052b18c4aa79628acafeaa9d37d11fa2f322c4`
- [case-9c819765c4d3d422d7bb](../../../store/cases/case-9c819765c4d3d422d7bb/eba695a83fc0caf99e31db9aaed1397c3fce5756b9fa10857199752ecb5bce93.json) · 结论：recommendation:2
  卡片版本：`eba695a83fc0caf99e31db9aaed1397c3fce5756b9fa10857199752ecb5bce93`
- [case-a3dc4d0187d7ddc456e8](../../../store/cases/case-a3dc4d0187d7ddc456e8/712346aed3752275fa67374b48a7090cc5a3659daa171cbc47ad18314a77a576.json) · 结论：recommendation:3
  卡片版本：`712346aed3752275fa67374b48a7090cc5a3659daa171cbc47ad18314a77a576`
- [case-ade64c02b26b41ab3d27](../../../store/cases/case-ade64c02b26b41ab3d27/2019d3490fa88ab927fbbab897581b8d9ce965fe7243f908999e476970c1be67.json) · 结论：recommendation:3
  卡片版本：`2019d3490fa88ab927fbbab897581b8d9ce965fe7243f908999e476970c1be67`
- [case-ae26f8358584821ce4d4](../../../store/cases/case-ae26f8358584821ce4d4/510686e49e9381d986c609f9031628e9a502a9586cc55cde3245b4847ba6c298.json) · 结论：diagnosis, recommendation:3
  卡片版本：`510686e49e9381d986c609f9031628e9a502a9586cc55cde3245b4847ba6c298`
- [case-aebac48fa7acdb86e57e](../../../store/cases/case-aebac48fa7acdb86e57e/fa0830d8fbca926c330b6f4612bec2b1919e4c7aea16aee24429d69662312798.json) · 结论：diagnosis, recommendation:2
  卡片版本：`fa0830d8fbca926c330b6f4612bec2b1919e4c7aea16aee24429d69662312798`
- [case-affc8177e24ce9f71b47](../../../store/cases/case-affc8177e24ce9f71b47/2a71c1ba9759153fca764df3b700fc3c6aceb5c516101357c65fc6b919626b56.json) · 结论：recommendation:3
  卡片版本：`2a71c1ba9759153fca764df3b700fc3c6aceb5c516101357c65fc6b919626b56`
- [case-b5cceb2aa00d9c09058a](../../../store/cases/case-b5cceb2aa00d9c09058a/42b7e612f507b93a1a7c8e4ab0be649dc268fcf8958f377c9d13127fb3a8f9c8.json) · 结论：recommendation:4
  卡片版本：`42b7e612f507b93a1a7c8e4ab0be649dc268fcf8958f377c9d13127fb3a8f9c8`
- [case-b76baecf687e5ab5817a](../../../store/cases/case-b76baecf687e5ab5817a/76ff2403da629d26bce408f1e329aa296fae9ec2b3755920d624360bf7d559ba.json) · 结论：recommendation:4
  卡片版本：`76ff2403da629d26bce408f1e329aa296fae9ec2b3755920d624360bf7d559ba`
- [case-bd76c218ac0773e443e3](../../../store/cases/case-bd76c218ac0773e443e3/0e74d16e98e9aec424b22c7b084925bb1d677cba9e8b5f5f70556951ae244b73.json) · 结论：diagnosis, recommendation:1
  卡片版本：`0e74d16e98e9aec424b22c7b084925bb1d677cba9e8b5f5f70556951ae244b73`
- [case-c40332380c19d002090d](../../../store/cases/case-c40332380c19d002090d/f9e0154448f3a6f30ab72b8245e53dba6b9ad60b539c17b7ccffc81ed3dbfde5.json) · 结论：recommendation:4
  卡片版本：`f9e0154448f3a6f30ab72b8245e53dba6b9ad60b539c17b7ccffc81ed3dbfde5`
- [case-c4b0a71b1ff405c63013](../../../store/cases/case-c4b0a71b1ff405c63013/8732edc3bc88f7c714a7e6bbad316c70a777f7d416c909a659706312b0757cee.json) · 结论：diagnosis, recommendation:3
  卡片版本：`8732edc3bc88f7c714a7e6bbad316c70a777f7d416c909a659706312b0757cee`
- [case-c4e5b6ca6da92a568d18](../../../store/cases/case-c4e5b6ca6da92a568d18/7ffc9ed8885b7f081081756ba6526f50c45f75c62a96f565f4fd0491c3c01167.json) · 结论：recommendation:2
  卡片版本：`7ffc9ed8885b7f081081756ba6526f50c45f75c62a96f565f4fd0491c3c01167`
- [case-c6be08b1a56bd0fc8e88](../../../store/cases/case-c6be08b1a56bd0fc8e88/b498acca87c4118c2811bf606806cc72cf52fdd4826b0c14cf61902288f54883.json) · 结论：recommendation:3
  卡片版本：`b498acca87c4118c2811bf606806cc72cf52fdd4826b0c14cf61902288f54883`
- [case-c9cc6663456a2ef02f89](../../../store/cases/case-c9cc6663456a2ef02f89/6dcb9f38f75ab3c846188bd7f2a1fbea7123636b8cdb51b0275506217d73f7d7.json) · 结论：recommendation:2, recommendation:3
  卡片版本：`6dcb9f38f75ab3c846188bd7f2a1fbea7123636b8cdb51b0275506217d73f7d7`
- [case-ca8dec09be8655edbb02](../../../store/cases/case-ca8dec09be8655edbb02/233aac54915851c21934371acb85c20b970c7783216687b53361f50527e9b1b4.json) · 结论：diagnosis, recommendation:3
  卡片版本：`233aac54915851c21934371acb85c20b970c7783216687b53361f50527e9b1b4`
- [case-caa0a4c6289286b0e6ba](../../../store/cases/case-caa0a4c6289286b0e6ba/940cfcf14dd8d3c4ca63df699d25bc146a30ac39369301844230a132c382f6f2.json) · 结论：recommendation:4
  卡片版本：`940cfcf14dd8d3c4ca63df699d25bc146a30ac39369301844230a132c382f6f2`
- [case-cdc57384e71fa7c70345](../../../store/cases/case-cdc57384e71fa7c70345/5a800125b6a9844f86a155580cd128bb20af2712cd47895b8a72031451085fb5.json) · 结论：diagnosis, recommendation:2
  卡片版本：`5a800125b6a9844f86a155580cd128bb20af2712cd47895b8a72031451085fb5`
- [case-d53f19cb359b879b340c](../../../store/cases/case-d53f19cb359b879b340c/95a2ab2a748a85fcfc543ebc5a09bf117fc5e8fa875683a36a91768370543427.json) · 结论：recommendation:3
  卡片版本：`95a2ab2a748a85fcfc543ebc5a09bf117fc5e8fa875683a36a91768370543427`
- [case-d9c2b75062eb57796ca2](../../../store/cases/case-d9c2b75062eb57796ca2/96d5358a83bb1a75c97ab269ab0b79768a1689f9c3887d6765e3e913c3ad55b7.json) · 结论：diagnosis
  卡片版本：`96d5358a83bb1a75c97ab269ab0b79768a1689f9c3887d6765e3e913c3ad55b7`
- [case-dcf561a1166d0fbde643](../../../store/cases/case-dcf561a1166d0fbde643/85278167630bb6f38bdcbf0642e8842adbfa7568b2ae8cf6a0c5bbbfc0f77ac8.json) · 结论：recommendation:3
  卡片版本：`85278167630bb6f38bdcbf0642e8842adbfa7568b2ae8cf6a0c5bbbfc0f77ac8`
- [case-e364fc4ed310fa72992c](../../../store/cases/case-e364fc4ed310fa72992c/133308616e2af4c323ce5c5999b2005e2446cd42cbbaf591afca98fdbe963985.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`133308616e2af4c323ce5c5999b2005e2446cd42cbbaf591afca98fdbe963985`
- [case-e3cd92963aa40d922fdc](../../../store/cases/case-e3cd92963aa40d922fdc/4bb20bd05e845f2ebe8540af9abad35ef74f835a35a30956d0b5447af0219744.json) · 结论：diagnosis, recommendation:3
  卡片版本：`4bb20bd05e845f2ebe8540af9abad35ef74f835a35a30956d0b5447af0219744`
- [case-f226842558d82e3f3ad9](../../../store/cases/case-f226842558d82e3f3ad9/408b43b3ae3bf845393b0d0f72b00008dd8f674607cca515bd16a6a6de08d56d.json) · 结论：recommendation:4
  卡片版本：`408b43b3ae3bf845393b0d0f72b00008dd8f674607cca515bd16a6a6de08d56d`
- [case-f4ebb1d613a2d9343ee5](../../../store/cases/case-f4ebb1d613a2d9343ee5/ac1ff7af2e6a1a8b5dd9299c5dfb5e5ebb3a54e1c4af3dac7d565802387f214e.json) · 结论：recommendation:3
  卡片版本：`ac1ff7af2e6a1a8b5dd9299c5dfb5e5ebb3a54e1c4af3dac7d565802387f214e`
