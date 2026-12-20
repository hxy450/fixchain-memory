# 派工的必读清单、阅读顺序与对接清单要覆盖任务依赖的语义来源（含已识别的框架约束与移交的验收条款），附加提速要求时也保留

ID：`lesson-8598e0af342dd5c8ba28` · 版本：7

[本主题](index.md)

## 何时使用

执行编排阶段，给页面转换、公共组件或收敛替换任务写派工，附加“效率纪律”、规定逐项“读源→立即写”的顺序，或列出要换成共享原语的对接点时；派发“对比源端还原某功能或页面”的实现、修复任务时；维护共享踩坑参考、在切片之间移交职责，或安排多个并行任务可能写同一共享组件时

## 适用情境

派工为提速限制阅读范围，或按组件清单规定阅读顺序；被写的组件依赖同目录的 Modifier 扩展、交互映射参考中的 API 语义表等外部定义；收敛任务要把页面私有写法替换成映射文档里的共享原语（阴影、排版、颜色映射函数等），并允许整文件重写。 也包括并行派发对比与实现子代理，派工没写源工程路径与对应 Screen/ViewModel/Service，实现者未读源界面就写页面。也包括某些框架约束只出现在某页注释、某个 skill 或移出方笔记里（一个组件只挂一个半模态、列表键须随实例变化、百分比宽度叠加外边距溢出、深色模式专项 skill、聚合器状态映射条款），接收方的写前输入里没有；以及多个并行转换任务都会创建同一共享组件。也包括为共享组件或基础网络层生成自包含任务包：事实包与读取白名单只列共享规格摘要和计划，组件或网络条目只写用途、源码路径或“以某专项规格为准”，含具体值的分页规格、专项规格和源文件都不在可读范围内。

## 原因

被限制阅读的实现者会跳过 API 语义参考、凭记忆定稿；被依赖的源排在消费组件之后读，写组件时拿不到默认参数（如描边宽度），读到后也未必回头修正。对接清单只点名部分共享原语时，未点名的私有写法会在整文件重写中原样保留，即使执行者读到了映射文档的对应小节。已识别的约束不在接收方写前输入中时，接收方会按逐属性映射或惯例合理地写错，同一偏差在多页重现；职责移交只记在移出方笔记里，承接方拿不到验收条款；并行任务各自整文件写同一共享组件会互相覆盖。自包含任务包的条目只有用途和源码路径时，实现者读不到字号、尺寸、权重、间距、按状态的颜色、字体、动画播放方式或超时这些值，会用页面草稿、依赖库缺省值或自拟值顶上。

## 做法

1. 附加效率要求时，仍把与本任务交互、布局相关的语义参考（如命中测试控制表）列为必读；生成自包含任务包时，把组件或基础层条目依赖的源端显式值（字号与单位、尺寸、权重与留白、间距、按状态分支的颜色、字体族、动画资源与播放方式、超时与缓存介质）抄进事实包，或把含这些值的分页规格、专项规格、源文件列进读取白名单；条目只写“以某规格为准”时，派发前确认实现者在白名单里读得到那份规格的具体值。
2. 把被依赖的 Modifier 扩展等源文件排在消费它的组件之前，或要求随组件一起读取；允许后读时，要求读到后回查已写组件。
3. 派发收敛替换任务时，逐条列出映射文档里的全部共享原语及其对接点，要求执行者对读到的映射小节逐项对账、替换完成后再整文件重写。
4. 派发对比源端还原类任务时，派工写明源工程路径和该功能的 Screen/ViewModel/Service 文件，要求实现者写前自行读取；需要并行时先完成页面级行为对比（列表层级、模式状态、按钮可用条件），或把对比结论列为实现者的必读输入。
5. 已识别的框架约束写进页面转换共享的踩坑参考或派工模板，不只留在某页注释里；负责事件处理、数据接线的切片同样拿到相关的列表刷新、弹层、安全区条目，续跑或重试的 agent 重新加载完整参考，不只 grep 个别条目。返修与重写任务同样适用：派工只写“某 skill 可用”不算交付，把该 skill 中与本任务相关的硬规则内联进派工，或要求执行者读到对应小节并在回报中确认。
6. 转换器所用参考只有逐属性映射时，把布局组合规则（如 match_parent 加水平外边距不得直译）一并交付；涉及主题切换、系统栏、Canvas/Web 取色的切片把深色模式专项 skill 列入派工。
7. 源端某角色的职责移交给另一切片时，把对应验收条款写进承接切片的规格引用或派工，不只记在移出方笔记。
8. 多个并行任务会创建同一共享组件时指定唯一作者，或要求后来者先读已有文件再增量修改，不整文件覆盖。

## 可选检查

- 收敛后有疑问时，检索原生属性（如 .shadow(）确认只剩共享函数调用。

来源支持：26 张卡 · 已知 7 次迁移（部分未记录） · 已知 6 个应用（部分未记录）

## 来源（按需复核）

- [case-02008ba6db4e6a0ddfa2](../../../store/cases/case-02008ba6db4e6a0ddfa2/7375ed1092b025b0bb9a8e73d803f3ade11a12da70b2974db52345817763e69a.json) · 结论：recommendation:4
  卡片版本：`7375ed1092b025b0bb9a8e73d803f3ade11a12da70b2974db52345817763e69a`
- [case-0410594a04659dcac40a](../../../store/cases/case-0410594a04659dcac40a/2fb19eb8be6462e9068337aa3638752b45645e5fb9308ce28d2fb6a28e55e643.json) · 结论：diagnosis, recommendation:2
  卡片版本：`2fb19eb8be6462e9068337aa3638752b45645e5fb9308ce28d2fb6a28e55e643`
- [case-2974b52ef0b415dbf4bc](../../../store/cases/case-2974b52ef0b415dbf4bc/c7cbcacb979e65119f7caab06c85f7023af9285cd889b0613a24889558f21aa3.json) · 结论：recommendation:1
  卡片版本：`c7cbcacb979e65119f7caab06c85f7023af9285cd889b0613a24889558f21aa3`
- [case-2b6a719f3b7834b8c8f0](../../../store/cases/case-2b6a719f3b7834b8c8f0/f7c8d419f47c60bbb10c84479a2b65f107060c6c80baf640769c0620abe4d032.json) · 结论：diagnosis, recommendation:1
  卡片版本：`f7c8d419f47c60bbb10c84479a2b65f107060c6c80baf640769c0620abe4d032`
- [case-2f7266880e1702fcb7a2](../../../store/cases/case-2f7266880e1702fcb7a2/1e9e8bf95d45c849918b949a20c8bee90e11e1b7bbb73bb686bf91be4882b087.json) · 结论：diagnosis, recommendation:1
  卡片版本：`1e9e8bf95d45c849918b949a20c8bee90e11e1b7bbb73bb686bf91be4882b087`
- [case-30d42aa2ba7c8354db17](../../../store/cases/case-30d42aa2ba7c8354db17/74af10d05370d6fcf9cd7e7f9645fb93e5f711e1f8032b729dc451c50bef8468.json) · 结论：recommendation:4
  卡片版本：`74af10d05370d6fcf9cd7e7f9645fb93e5f711e1f8032b729dc451c50bef8468`
- [case-38718a95ad1839df7084](../../../store/cases/case-38718a95ad1839df7084/02458281e39ae37ef639ba6bf9f9c47bde66f2bda35830625e185cd1f57d3f5a.json) · 结论：recommendation:2
  卡片版本：`02458281e39ae37ef639ba6bf9f9c47bde66f2bda35830625e185cd1f57d3f5a`
- [case-40c445e1fb0a99ce0a72](../../../store/cases/case-40c445e1fb0a99ce0a72/4b1d02dd0cc81b124537dc8ee10f88ec1b079ea3b176fad0ac684ec2906d9e11.json) · 结论：recommendation:5
  卡片版本：`4b1d02dd0cc81b124537dc8ee10f88ec1b079ea3b176fad0ac684ec2906d9e11`
- [case-47b9e1107e4e4ecd40bd](../../../store/cases/case-47b9e1107e4e4ecd40bd/8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b.json) · 结论：recommendation:7
  卡片版本：`8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b`
- [case-5e9ef08ae325d802230f](../../../store/cases/case-5e9ef08ae325d802230f/48aa690dd4b6d8e5ce9cafb579d11edd2c3279ffb1dc1643f6d91f0f1272b185.json) · 结论：recommendation:1
  卡片版本：`48aa690dd4b6d8e5ce9cafb579d11edd2c3279ffb1dc1643f6d91f0f1272b185`
- [case-6290f6d64fc073fcde98](../../../store/cases/case-6290f6d64fc073fcde98/61829fe7fb52414583aa0ed7da9981cbe22cd9f30aa65c17b4ebdcbfbf7094e3.json) · 结论：diagnosis, recommendation:1
  卡片版本：`61829fe7fb52414583aa0ed7da9981cbe22cd9f30aa65c17b4ebdcbfbf7094e3`
- [case-68d40378c472f14060b6](../../../store/cases/case-68d40378c472f14060b6/744f9ee3d7adf8957f09245ab7719666045105ed2ce2181dfb8ce0ec15f8322f.json) · 结论：diagnosis, recommendation:1
  卡片版本：`744f9ee3d7adf8957f09245ab7719666045105ed2ce2181dfb8ce0ec15f8322f`
- [case-6b972e52f6814608b69d](../../../store/cases/case-6b972e52f6814608b69d/91b284dc01a43ce4d3075fc5b1992d46bb8267b42dc101d125d6e7fd4c6e62cb.json) · 结论：diagnosis, recommendation:1
  卡片版本：`91b284dc01a43ce4d3075fc5b1992d46bb8267b42dc101d125d6e7fd4c6e62cb`
- [case-75329cae60986f74dc43](../../../store/cases/case-75329cae60986f74dc43/1b488870ae76d230c51524715a401b5f2b69501dcaa6b4a2881a455d2baafede.json) · 结论：recommendation:3
  卡片版本：`1b488870ae76d230c51524715a401b5f2b69501dcaa6b4a2881a455d2baafede`
- [case-91ee914954b555b657b5](../../../store/cases/case-91ee914954b555b657b5/e100de3772fbc5d271925fa9c3071a7f42bc9a469506f6cb4b62e0bb4ac9fd4c.json) · 结论：diagnosis, recommendation:1
  卡片版本：`e100de3772fbc5d271925fa9c3071a7f42bc9a469506f6cb4b62e0bb4ac9fd4c`
- [case-91ff105d7ac1fdfeb274](../../../store/cases/case-91ff105d7ac1fdfeb274/74dc85210f93d10f38cd11c43d982db8e690a00d2821af22f37cb16ede7b5895.json) · 结论：diagnosis, recommendation:1
  卡片版本：`74dc85210f93d10f38cd11c43d982db8e690a00d2821af22f37cb16ede7b5895`
- [case-9a8103f994c806dd7718](../../../store/cases/case-9a8103f994c806dd7718/e8f64d0398191d655f54c7530215f13d365bf5dc7739039cc43d57672da2d35c.json) · 结论：diagnosis, recommendation:1
  卡片版本：`e8f64d0398191d655f54c7530215f13d365bf5dc7739039cc43d57672da2d35c`
- [case-a3a664046b01f4c68e58](../../../store/cases/case-a3a664046b01f4c68e58/5a0e171063dbfee37d8411363124ab51ba350ac3e642e51a8825e96f3adabd51.json) · 结论：recommendation:3
  卡片版本：`5a0e171063dbfee37d8411363124ab51ba350ac3e642e51a8825e96f3adabd51`
- [case-be590c45de6e4195a7aa](../../../store/cases/case-be590c45de6e4195a7aa/3552309a04389cb625600e442683db91884dc7f184c800fe4a72e5987f231f5a.json) · 结论：recommendation:4
  卡片版本：`3552309a04389cb625600e442683db91884dc7f184c800fe4a72e5987f231f5a`
- [case-c1c7d598a9076a276e6a](../../../store/cases/case-c1c7d598a9076a276e6a/4c06692967d5857f34aed40d4832377ac1b401fc6009b9a306a1bcdcddc13dfd.json) · 结论：recommendation:3
  卡片版本：`4c06692967d5857f34aed40d4832377ac1b401fc6009b9a306a1bcdcddc13dfd`
- [case-c42ad6674b3abc0daece](../../../store/cases/case-c42ad6674b3abc0daece/1bb3b4917e988bf5fdd6ad1d52153e105b5c7717c8bf7bbec1ef1ed1d411f1fd.json) · 结论：recommendation:3
  卡片版本：`1bb3b4917e988bf5fdd6ad1d52153e105b5c7717c8bf7bbec1ef1ed1d411f1fd`
- [case-c4e5b6ca6da92a568d18](../../../store/cases/case-c4e5b6ca6da92a568d18/7ffc9ed8885b7f081081756ba6526f50c45f75c62a96f565f4fd0491c3c01167.json) · 结论：recommendation:5
  卡片版本：`7ffc9ed8885b7f081081756ba6526f50c45f75c62a96f565f4fd0491c3c01167`
- [case-c9559ed21540c28d4b53](../../../store/cases/case-c9559ed21540c28d4b53/1a4e994b25c8b57a891956c2b2742014bf15e898eade2841faa6d7bf0e6795c2.json) · 结论：recommendation:3
  卡片版本：`1a4e994b25c8b57a891956c2b2742014bf15e898eade2841faa6d7bf0e6795c2`
- [case-d5bb2ff28c42c2302bf3](../../../store/cases/case-d5bb2ff28c42c2302bf3/ea7d4e27ac76e76e9c943dd9603881aae890cc72f32989f4aac9fc434dd4f1dc.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ea7d4e27ac76e76e9c943dd9603881aae890cc72f32989f4aac9fc434dd4f1dc`
- [case-e1b1f9786e31a8d527cc](../../../store/cases/case-e1b1f9786e31a8d527cc/fe8345944a69b5f835e47fc9d0c6a732e56b40c5e4aa011b0de161eeefffa921.json) · 结论：recommendation:6
  卡片版本：`fe8345944a69b5f835e47fc9d0c6a732e56b40c5e4aa011b0de161eeefffa921`
- [case-e47c73d5ca5c493d76a5](../../../store/cases/case-e47c73d5ca5c493d76a5/c10b3ef0098e52bef2c4c715afa23052856095bf7eb03ce73fb860de230040af.json) · 结论：diagnosis, recommendation:1
  卡片版本：`c10b3ef0098e52bef2c4c715afa23052856095bf7eb03ce73fb860de230040af`
