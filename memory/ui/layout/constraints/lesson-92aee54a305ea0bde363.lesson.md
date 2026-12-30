# Stack 中内容尺寸的子项按 alignContent 定位：子项自身的 .align() 不改变它在父容器中的位置，需要的对齐用满尺寸容器或显式 position

ID：`lesson-92aee54a305ea0bde363` · 版本：13

[本主题](index.md)

## 何时使用

界面转换与巡检修复阶段，把 Compose 自定义 Layout 或 Box 中的文字改写为 ArkUI Stack 子节点并确定纵向位置时；修复或编译清理删除 height('100%')、.align() 等居中手段时；把 FrameLayout 中按 layout_gravity 叠放的角标、重叠头像翻译成 Stack 时；把 Compose Box 中以 Modifier.align(BottomCenter 等) 定位的子项翻成 Stack 子节点时；把 FrameLayout/CoordinatorLayout 的 layout_gravity、RelativeLayout 的 alignParent*/centerInParent 翻译为 Stack 中 FAB、多选浮层、工具栏、装饰条的定位并确定叠层次序时；把 ConstraintLayout 标题栏（左返回、居中标题、右侧操作）转换为 ArkUI 或抽取公共标题栏组件时

## 适用情境

源端自定义 Layout 用 placeRelative(x, (maxHeight - height) / 2) 把定宽文字纵向居中，或 Box 中文字按居中对齐放置；目标用 Stack({ alignContent: Alignment.TopStart }) 同时容纳文字与图片等对齐需求不同的子项。也包括源端固定尺寸 FrameLayout 中的小角标以 layout_gravity=end|bottom 贴右下，目标写成 Stack({ alignContent: Alignment.TopStart }) 并只给角标加 .align(Alignment.BottomEnd)。也包括源 Box 中部分子项用 Modifier.align 放到非默认位置（如贴底的购买栏），目标 Stack 设了统一的 alignContent(TopStart)，规格写着“底部对齐”。也包括映射参考或兄弟页把 layout_gravity 写成 .align(Alignment.X)，工具栏、浮层、FAB 于是落在父 Stack 中部。也包括标题栏：返回图标约束到父 start、右侧入口约束到 end、标题 0dp 加左右 margin 居中，目标写成 Stack({ alignContent: Alignment.Center }) 并只给返回图标加 .align(Alignment.Start)，后写的页面与公共标题栏组件以它为模板复制。也包括编译修复：自定义组件调用上直接链的 layoutGravity 被编译器拒绝（10905204），修复者改成 .align()，按钮回到 alignContent 的位置与兄弟控件重叠。下面两种写法位置本身是对的，不在本条改动范围：子项已用 layoutGravity（API 20 起，父组件为 Stack 时生效）单独对齐；子项撑满父 Stack（宽高 100%），.align() 只用来摆放它自己的内容。

## 原因

Stack 按 alignContent（或 Stack 自身的 align，二者后设置的生效）放置未撑满的子节点，子项设了 layoutGravity（API 20 起，只对 Stack 的直接子组件生效）时才按子项自己的对齐；Text 的 .align() 只对齐文字在自身框内的位置，内容高的 Text 在 TopStart 的 Stack 里仍落在左上角，ArkUI Alignment 也没有 Compose 的 CenterStart。来源中巡检修复者为裁剪图片把 Row 改成 TopStart 的 Stack，删去 Text 的满高后改写 .align(Alignment.CenterStart) 并自称已居中；编译修复把它改成 Alignment.Start，随后又被删除，分类卡文字一直贴左上。另一应用的成员头像角标照此写成子项 .align(BottomEnd)，角标仍在左上；该片段后来被抽进共享组件继续沿用，直到改成 position 才贴到右下。

## 做法

1. 同一 Stack 中各子项对齐需求不同时，给文字包一个满高容器：Column().width(源端比例).height('100%').justifyContent(FlexAlign.Center).alignItems(HorizontalAlign.Start)，或给子项按源公式单独 position/offset。
2. 删除 height('100%')、.align() 等手段前，确认替代约束仍实现原来的纵向位置；枚举名以 ArkUI SDK 为准，不照搬 Compose 的 Alignment 名称。编译修复把 Compose 专有名（CenterEnd、CenterStart 等）换成 ArkUI 现有名（End、Start）时，若它挂在 Stack 子项的 .align() 上，换名后位置仍不变，同时改为 position 或父 Stack 的 alignContent。
3. 按 layout_gravity 单独对齐某个子项（如 end|bottom 的角标）时，在已知 W×H 的容器里写 position({ x: W - 子宽, y: H - 子高 })，或给该子项单独套一个 alignContent 为对应方向的 Stack。
4. 逐个核对源 Box 子项的 Modifier.align：非默认位置写成 position({ left: 0, bottom: 0 })、markAnchor 等实际属性；规格或报告里的“底部对齐”要落到代码属性上。
5. 子项单向贴边时可改父 Stack({ alignContent })；同一 Stack 内混合对齐用 .position({ left/right/top/bottom })、markAnchor 或满幅透明容器配 justifyContent/alignItems，并保留源 margin。
6. 叠层按源布局声明顺序复核 z 序（后声明者在上），无法按序排列时补 zIndex。
7. 标题栏按约束建互斥的水平槽位：Row 内左侧固定宽槽（宽取标题的 marginStart）放返回入口，layoutWeight(1) 的标题居中，右侧固定槽放操作入口；也可用 RelativeContainer + alignRules 对应 start/end 约束。
8. 自定义组件调用上的 layoutGravity 被编译器以 10905204 拒绝时，把该组件包进 Row/Column 等系统容器、在容器上设 layoutGravity，不换成 .align()；编译修复替换布局属性前查 SDK 声明确认新旧属性语义一致，会改变位置时交回页面负责方。

## 可选检查

- 沿用了映射参考或先例中的定位写法时，检索 .align(Alignment.，逐个确认它要的是内容对齐还是在父容器中的位置
- 标题栏同时打开返回与右侧入口并用较长标题预览，确认三者不重叠、标题在两侧槽位之间居中

来源支持：13 张卡 · 10 次迁移 · 9 个应用

## 来源（按需复核）

- [case-17a1b7a8f9035398523a](../../../../store/cases/case-17a1b7a8f9035398523a/7271b56c9f98e3e58f7bd74d366d3850c88f3305fc31cfa6e36b7b887a18a75e.json) · 结论：recommendation:2
  卡片版本：`7271b56c9f98e3e58f7bd74d366d3850c88f3305fc31cfa6e36b7b887a18a75e`
- [case-4f627840679361f165a3](../../../../store/cases/case-4f627840679361f165a3/6c8926e5a5739b69cdb1effacb862e15d8a0389ff418cc23782db7fa1e62bea2.json) · 结论：recommendation:2
  卡片版本：`6c8926e5a5739b69cdb1effacb862e15d8a0389ff418cc23782db7fa1e62bea2`
- [case-5e35bb283520acf3bd35](../../../../store/cases/case-5e35bb283520acf3bd35/597d98972bc65fb13bf096064ca6f7a140796a62e574a20937b021c11bf3704d.json) · 结论：recommendation:3
  卡片版本：`597d98972bc65fb13bf096064ca6f7a140796a62e574a20937b021c11bf3704d`
- [case-826442970a9a1e20592e](../../../../store/cases/case-826442970a9a1e20592e/2a983218efe0da28e45987342d9b492f199105574f771afa2be488ad7f953036.json) · 结论：diagnosis, recommendation:1, recommendation:4
  卡片版本：`2a983218efe0da28e45987342d9b492f199105574f771afa2be488ad7f953036`
- [case-83dafcc0eaba740bd9c0](../../../../store/cases/case-83dafcc0eaba740bd9c0/ce57c7675bde47782ff41ed93d657ad7f5a743c680eb9bd140b1581ebe9899e2.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ce57c7675bde47782ff41ed93d657ad7f5a743c680eb9bd140b1581ebe9899e2`
- [case-9058ac868b6feb3a04e0](../../../../store/cases/case-9058ac868b6feb3a04e0/e52f93ae97e01ff42a696fa303c481a2296eeed9c0d7cdd2eff1441fcdd31c05.json) · 结论：recommendation:4
  卡片版本：`e52f93ae97e01ff42a696fa303c481a2296eeed9c0d7cdd2eff1441fcdd31c05`
- [case-9b8bac5680e58daada3a](../../../../store/cases/case-9b8bac5680e58daada3a/b1fd319410c9953699a7f35a6bbc0b30a92141ba94f86edd638a9c1effe20d9f.json) · 结论：diagnosis, recommendation:3
  卡片版本：`b1fd319410c9953699a7f35a6bbc0b30a92141ba94f86edd638a9c1effe20d9f`
- [case-c6be08b1a56bd0fc8e88](../../../../store/cases/case-c6be08b1a56bd0fc8e88/b498acca87c4118c2811bf606806cc72cf52fdd4826b0c14cf61902288f54883.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`b498acca87c4118c2811bf606806cc72cf52fdd4826b0c14cf61902288f54883`
- [case-c9cc6663456a2ef02f89](../../../../store/cases/case-c9cc6663456a2ef02f89/6dcb9f38f75ab3c846188bd7f2a1fbea7123636b8cdb51b0275506217d73f7d7.json) · 结论：diagnosis, recommendation:1
  卡片版本：`6dcb9f38f75ab3c846188bd7f2a1fbea7123636b8cdb51b0275506217d73f7d7`
- [case-d53f19cb359b879b340c](../../../../store/cases/case-d53f19cb359b879b340c/95a2ab2a748a85fcfc543ebc5a09bf117fc5e8fa875683a36a91768370543427.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`95a2ab2a748a85fcfc543ebc5a09bf117fc5e8fa875683a36a91768370543427`
- [case-e0adc5d4d6bbbfaae37c](../../../../store/cases/case-e0adc5d4d6bbbfaae37c/66c679dfc8efcb65fd998d77feedd24e2c82c4aeee8e6681077f3c243886705b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`66c679dfc8efcb65fd998d77feedd24e2c82c4aeee8e6681077f3c243886705b`
- [case-e4a34858e050eeef8411](../../../../store/cases/case-e4a34858e050eeef8411/11cadea095f96d7997e605b0d8a1fa424b8efe048309c66e415ae3657014ae04.json) · 结论：diagnosis, recommendation:1
  卡片版本：`11cadea095f96d7997e605b0d8a1fa424b8efe048309c66e415ae3657014ae04`
- [case-f749e3c70af1100c90d9](../../../../store/cases/case-f749e3c70af1100c90d9/5352a0a19bb13a1b8140b16239b5d325d6b2aab98cb9153a3963ee900e305b9b.json) · 结论：recommendation:3, recommendation:4
  卡片版本：`5352a0a19bb13a1b8140b16239b5d325d6b2aab98cb9153a3963ee900e305b9b`
