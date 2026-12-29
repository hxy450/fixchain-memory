# 编译修复只改报错定位的行与符号，不以删掉功能或语义不同的替代换取通过；必须整文件重写时逐段对照上一版，未报错的写法原样保留

ID：`lesson-29744eb694376e8acaca` · 版本：11

[本主题](index.md)

## 何时使用

编译修复阶段，为修某条编译错误决定局部修改还是整文件重写时

## 适用情境

修复循环用 here-string 或 Write 整文件重写页面来处理导入导出、@Entry 等报错，文件里还有未被报错的组件用法（页签 builder、状态绑定、导入等）。或报错只涉及某个导入或符号，修复者考虑把相关功能块（如自绘趋势图）整体换成占位以通过编译。“报错定位的符号”包括它的声明处：报属性不存在、而这个字段确实属于源端模型时，在目标的数据类声明里补上字段也算定位内的修改，不改用名字相近但语义不同的字段。也包括报错来自调用了 SDK 不存在的参数字段（如在 AlertDialog 参数里写自定义内容 builder），修复者准备删掉该字段连同其中承载的控件。也包括编译报某 API 在当前上下文不受支持（如服务卡片页不支持通用尺寸事件），删掉该调用后能编译但行为退化（取不到尺寸、状态永不赋值）。 也包括报错指向 SDK 中不存在的 API（如映射给单调时钟的 Web API），修复者准备换成语义不同的替代（如会随校时跳变的墙钟）。也包括报错指出枚举没有某成员（如 FontWeight.SemiBold），修复者准备按名称就近批量替换成相邻成员（如 Medium）。也包括类型不符的报错（如 Resource 不能赋给只收 string 的 PopupOptions.message），修复者准备把本地化资源换成枚举名、原始标识等字面串。 也包括修复者按类比把同一改法扩散到没有报错的文件（“潜伏同型”），或以“未检索到某关键字”推断某类写法不受支持。“未报错的写法原样保留”只管编译修复这一步的改动范围，不等于这些写法运行正确：例如 stateStyles 的状态值写成属性键值对象能编译、页面一渲染就崩，这类运行期问题按运行表现另行修正，不拿本条拦着不改。

## 原因

整文件重写时顺手换掉未报错的写法，会引入新的编译错误或行为变化；修复者只盯着原报错，新错误被当成原问题的延续，一直拖到交付。来源中为修导入导出错误重写主页，把未见报错的 @Builder 页签改成不存在的 { title } 重载，构建因此在生成结束时仍失败。又一应用中构建修复者看到的日志只报 '@kit.ArkUI' 未导出两个 Canvas 相关类型，却把整个 Canvas 趋势图换成文字点列，规格要求的 15 日折线随之消失，直到用户返修才重建。第三个应用里，修复者为消除 AlertDialog 不存在的 builder 字段引发的连锁错误，把警告文本降成 message，同时删掉了“不再提示”复选框及其偏好写入，只留注释待后续切片回补；它自己也判断真正对等的是自定义弹窗，截至观察截止复选框仍缺失。删掉承载行为的调用后，若注释与文件头仍声称该行为存在，后续读者会以为功能完整，退化被掩盖到运行时。第四个应用里，编译门把找不到的单调时钟换成墙钟，只把差异作为缺口上报，主线程也只记入遗留披露，帧计时语义一直错到返修。另一应用的编译门只收到一处 stateStyles 报错，修复者却按类比把未报错的同型文件也改成键值对象写法，编译放行而页面运行即崩；事后该文件的原写法被证实可编译可运行。

## 做法

1. 只改报错指向的行和符号；必须重写时先与上一版逐段对照，未报错的组件用法保持原样，确需改动的先按 API 签名或编译器重载提示确认可用形态。
2. 报错只指向导入或单个符号时，修正导入（如改用全局可用的类型）并保留功能；确需降级时回写规格、把对应验收保持未完成，不以占位替换后报告通过。
3. 报错指向不存在的 API 字段时，改用能承载同一内容的可用 API（例如用自定义弹窗承载复选框），而不是连内容一起删掉；替换缺失的 API 或枚举成员时，按原调用注释与规格写明的语义在本地 d.ts 中检索候选并读完声明，包括属性方法是否另接受数值、字符串等能精确表达原值的形式（如 fontWeight 接受 100～900、间隔 100 的数值，600 合法；不合范围或间隔的数值编译能过，运行时按默认 400 处理），不按名称就近换成相邻成员；只剩语义不同的替代时不在门内落地，作为决策缺口回报，由主线程在生成期补查修正，不只记入遗留披露；只能临时降级时按占位规则登记丢失的控件与写入、回补位置，并在报告中列为行为差异。
4. 确需删除承载核心行为的调用时，同步改掉仍声称该行为存在的注释与文件头，把行为退化和可替代的平台 API 列为待修项回报，不以“编译通过”收口。
5. 类型不符时只转换类型、不换数据来源：Resource 赋给只收 string 的字段时，用 resourceManager.getStringSync($r(...).id) 一类写法取当前语言的字符串，或改用接受 Resource 或自定义 builder 的重载；不以枚举名、rawName 等字面串代替本地化文案。要以“源端本来如此”解释改动时，先回读对应源码。
6. 不把修复按类比扩散到没有报错的文件；基于“未检索到关键字”得出的推断先用一个未报错的同型文件反证。UI DSL 的替代写法在编译门报告里列为需打开页面验证的项。
7. 报“某类型上不存在某成员”时，不用本地接口加类型断言（如 as Object as 接口）换通过：强转不会在运行时补出成员，调用即抛 TypeError。在 .d.ts 里按整个类体确认成员声明在哪个类（同一文件可含多个类，不凭固定行数的 grep -A 窗口下结论），改调那个类的实例；接手别人写的强转时同样回声明核对，不以注释里“运行时有该方法”为据。
8. 为补某个类型上缺的属性（如 ApplicationContext 没有 config）时，另取一个有该属性的引用只用来读，原变量、字段和经它发出的调用不动：整体改声明类型或取值对象，会让一行没改的调用换接收方，两种类型的同名成员作用级别可能不同（如两级 Context 的 setColorMode），这就是语义替换。

来源支持：16 张卡 · 已知 9 次迁移（部分未记录） · 已知 9 个应用（部分未记录）

## 来源（按需复核）

- [case-036361d8949e7daf5247](../../../store/cases/case-036361d8949e7daf5247/5136d94c355848b625904c0eeca5147e454c4f88f0617d2ee177c69990402460.json) · 结论：recommendation:4
  卡片版本：`5136d94c355848b625904c0eeca5147e454c4f88f0617d2ee177c69990402460`
- [case-0848ab137044cb92d1bc](../../../store/cases/case-0848ab137044cb92d1bc/67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939.json) · 结论：recommendation:7
  卡片版本：`67d0ec01eee106b7acdd08b4fcb7cf68a0c43b5c4445667fcb0918d1c2f8f939`
- [case-11c15d99c36e52d8aa59](../../../store/cases/case-11c15d99c36e52d8aa59/75bf43b3a6fd91e6567c8d3acfaf8d26f8ebe41aad27d33aa1687807d8c6365e.json) · 结论：diagnosis, recommendation:1
  卡片版本：`75bf43b3a6fd91e6567c8d3acfaf8d26f8ebe41aad27d33aa1687807d8c6365e`
- [case-149fd657e7134bf86261](../../../store/cases/case-149fd657e7134bf86261/d58cae32a80cf10c89b736cc9e0a68b0d5e3d4813ce9ff80eaf54dc588258bf5.json) · 结论：recommendation:6
  卡片版本：`d58cae32a80cf10c89b736cc9e0a68b0d5e3d4813ce9ff80eaf54dc588258bf5`
- [case-17cc6385b404d180e82e](../../../store/cases/case-17cc6385b404d180e82e/d33ec1731d2992a8a832c7647a08be646889a0bf741f97e0a436087a81e70b73.json) · 结论：recommendation:3
  卡片版本：`d33ec1731d2992a8a832c7647a08be646889a0bf741f97e0a436087a81e70b73`
- [case-3b8b620c1c7fa2848a34](../../../store/cases/case-3b8b620c1c7fa2848a34/8f4ccc89c925d1946e75c49339a8eebe2ec2feed5ce4cdd4cdc5a3d0ee059eee.json) · 结论：diagnosis, recommendation:4
  卡片版本：`8f4ccc89c925d1946e75c49339a8eebe2ec2feed5ce4cdd4cdc5a3d0ee059eee`
- [case-3f660835fdef22a08b16](../../../store/cases/case-3f660835fdef22a08b16/c362f8f4873a3ff54c2139081b0f0f5dc1adc978afdcd542dbc89d2d810a015c.json) · 结论：diagnosis, recommendation:3
  卡片版本：`c362f8f4873a3ff54c2139081b0f0f5dc1adc978afdcd542dbc89d2d810a015c`
- [case-5d52c1e743bceb68ba70](../../../store/cases/case-5d52c1e743bceb68ba70/75942e87b4fd126a84a6f343d1224bea245df773ad4dac88117a2cfbfd0f20b9.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`75942e87b4fd126a84a6f343d1224bea245df773ad4dac88117a2cfbfd0f20b9`
- [case-77c6596fcdf362f9e832](../../../store/cases/case-77c6596fcdf362f9e832/8aca699b3f871f098dfd91225778d92edaac79be9d9a8a181cdf70356647e2e8.json) · 结论：recommendation:6
  卡片版本：`8aca699b3f871f098dfd91225778d92edaac79be9d9a8a181cdf70356647e2e8`
- [case-7ced02d9c41ab6f4919a](../../../store/cases/case-7ced02d9c41ab6f4919a/d8cfe7cab0aaa34b4c440d493a9732152e264b67406ba92f9a85542c62948466.json) · 结论：recommendation:4
  卡片版本：`d8cfe7cab0aaa34b4c440d493a9732152e264b67406ba92f9a85542c62948466`
- [case-7f8dcb2d9341693d1225](../../../store/cases/case-7f8dcb2d9341693d1225/1662384d82611055ab59ca99bd3cfeb376a25f2adde9b71ee552f5c40c0b9479.json) · 结论：recommendation:3
  卡片版本：`1662384d82611055ab59ca99bd3cfeb376a25f2adde9b71ee552f5c40c0b9479`
- [case-9d7fa754a567e2ecec7e](../../../store/cases/case-9d7fa754a567e2ecec7e/17b48402dc66628013ae831d283ea2a1b55a581ba050090c9db3b358775864a4.json) · 结论：diagnosis, recommendation:2
  卡片版本：`17b48402dc66628013ae831d283ea2a1b55a581ba050090c9db3b358775864a4`
- [case-abb1f63235ed950c4841](../../../store/cases/case-abb1f63235ed950c4841/70c298bdf33baf1e58ff74b2a7b89c6aa9886abe5cdb6911facbd13d0f399df1.json) · 结论：recommendation:1, recommendation:2
  卡片版本：`70c298bdf33baf1e58ff74b2a7b89c6aa9886abe5cdb6911facbd13d0f399df1`
- [case-bcc79fa7d3d15ef4a8b2](../../../store/cases/case-bcc79fa7d3d15ef4a8b2/25caf83ec81a26c65c7a887c08bbc5b45e2c95cee17e41fc44c9f755637bd196.json) · 结论：recommendation:6
  卡片版本：`25caf83ec81a26c65c7a887c08bbc5b45e2c95cee17e41fc44c9f755637bd196`
- [case-d8867d30fe76e4d44ceb](../../../store/cases/case-d8867d30fe76e4d44ceb/3a306ec2ee628d053b35d774821363a0aa95c6026226453920c4527b4df04e52.json) · 结论：diagnosis, recommendation:3
  卡片版本：`3a306ec2ee628d053b35d774821363a0aa95c6026226453920c4527b4df04e52`
- [case-ef3f002672e7158de02c](../../../store/cases/case-ef3f002672e7158de02c/ea401aa44e90bd13ccf081ab4ef1b77835d723c1516013938794bd0d9fcbeaee.json) · 结论：recommendation:4
  卡片版本：`ea401aa44e90bd13ccf081ab4ef1b77835d723c1516013938794bd0d9fcbeaee`
