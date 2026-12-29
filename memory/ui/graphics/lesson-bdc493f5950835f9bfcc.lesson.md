# 图标按固有 dp 显示、触摸盒放外层：centerInside、wrap_content、未设尺寸及无 scaleType 的 ImageButton 不设成盒尺寸，后写宽高覆盖图标尺寸

ID：`lesson-bdc493f5950835f9bfcc` · 版本：14

[本主题](index.md)

## 何时使用

界面实现阶段，把 ImageButton/ImageView 的固定触摸盒与 scaleType、或 wrap_content/drawableLeft 图标翻译成 ArkUI Image 尺寸时；复用已完成页面的控件行时；为不设尺寸的 Compose Image(painterResource) 确定目标尺寸时；把工具栏的文字或系统符号按钮替换为位图 Image，确定图标显示尺寸与点击热区时；把 GridView/ListView 适配器条目或 LinearLayout 权重行里的 wrap_content 位图确定盒尺寸时；为公共组件里由调用方代码设置尺寸的图标确定尺寸与参数面时

## 适用情境

源图标按钮是固定 dp 盒加 scaleType=centerInside，或图标以 wrap_content、TextView drawableLeft/Start 显示，渲染尺寸取决于资源像素与密度目录；映射参考把 centerInside 对到 ImageFit.Contain。也包括 Compose Image(painterResource(vector drawable)) 不设尺寸、按 drawable 声明的 dp 固有尺寸与 ContentScale.Fit 显示，目标 SVG 由 vector drawable 转来。 也包括工具栏按钮原本在组件上链式设置点击区宽高（如 .width(40).height(48)），替换成位图后又在同一 Image 前面写图标宽高；源图标在 drawable-xxhdpi，目标资源放在不分密度的 base/media。 也包括多个列表页共用的推广卡片里，角标 ImageView 为 wrap_content 加 centerInside，位图在 drawable-xxhdpi，媒体留给后续批次拷贝。也包括 ImageView 用 padding 缩小可见图形（如圆形垫底），目标准备换成纯色形状。也包括轮播标题图一类 wrap_content ImageView，位图只在 drawable-xhdpi，目标 Image 只设 objectFit、未设宽高，映射参考写“wrap_content → 无需设置，自动适应”。 也包括 GridView/ListView 适配器条目里 wrap_content 的 ImageView，或纵向 LinearLayout 里 wrap_content 加 layout_weight 的 ImageView：未设 adjustViewBounds，位图只在低密度目录（如 drawable-ldpi），按设备密度放大后宽于列宽或父宽。 也包括公共视图布局只声明 TextView 与 drawablePadding、图标尺寸由各页面代码指定，目标由共享组件内的 Image 承载。

## 例外与边界

- 图片位于权重行或定尺寸父格中、固有尺寸大于父级可给的空间时：只在父级给出上限的那一轴夹紧图片盒，位图在盒内等比缩小（FIT_CENTER/Contain），不按固有尺寸溢出，也不填经验值；写后与源端截图核对盒位置。ImageView 未设 adjustViewBounds（默认 false）时 onMeasure 对宽、高分别 resolveSize，未超限的轴仍是密度缩放后的固有尺寸，盒子不等比收缩，这个尺寸也是 LinearLayout 量子项、分余量所用的自然尺寸；GridView/ListView 只把条目宽定为列宽，条目高按 UNSPECIFIED 测得（固有高加条目 padding），不为套用本例外给格子补宽高比（如 aspectRatio(1)）。只有 adjustViewBounds=true 时盒子才按位图比例收缩。固有像素按 Bitmap.scaleFromDensity 取整：(px×设备dpi+目录dpi/2)/目录dpi（本机 android-36.1 源码 Bitmap.java）
- 源 ImageView 在定尺寸的盒子里用 fitCenter（ImageView 在布局与样式都没写 scaleType 时的默认；ImageButton 没写时默认样式给的是 center，不属于本项）、fitXY 或 centerCrop 时，图片本来就按盒子缩放（小图也放大）：目标 Image 设成盒子尺寸并对应写 Contain、Fill、Cover 是对的，不按本条改成固有尺寸；本条只管 centerInside、center、wrap_content 与未设尺寸的情形

## 原因

centerInside 只缩不放，小于盒子的图标按固有尺寸居中；Contain 会等比放大到盒子，图标被放大成触摸盒尺寸。wrap_content 图标没有写尺寸时，写者常凭经验值或相邻控件猜值。来源中播放页生成者照映射表写成满盒 Contain，另一页以它为范式照抄；弹层写者只确认资源存在就写了经验值。另一应用把 wrap_content 加 10dp padding 的切换图片写成 34×34 固定框再叠 padding(10)，可视图形只剩约 14vp，修复按 180×81px 资源改为 60×30vp、Contain。由 vector drawable 转来的 SVG，其 width/height 已是 dp，再按密度目录相除会把图缩小数倍。另一应用中写者复刻绑定手机号弹窗时，同轮已按 hdpi 换算了两张插图，输入行的 drawableLeft 图标却照抄仓内同族页面的 24×24，源图标实为 20×29px、24×28px@hdpi（约 13×19、16×19vp）。 ArkUI 同一组件后设的 width/height 覆盖前值，图片盒于是等于点击槽，Contain 把 72px 的 xxhdpi 图标放大到约 40vp。另一应用的漫画阅读顶栏如此，写者已读到原图 72×72px 与 xxhdpi 来源，仍按未换算的 32vp 加槽位宽高写出。 父格往往只在一个轴上定尺寸：ImageView 未设 adjustViewBounds 时只有超限的轴被夹紧，centerInside/FIT_CENTER 只让位图在盒内缩小绘制，盒子本身不等比收缩；把盒子按宽高比缩小，或给列表格子补方形比例，会改变行高、行距与一屏可见行数。

## 做法

1. 先定参照设备选中哪一份资源：同名资源分在多个限定词目录时按限定词优先级逐个淘汰，最小宽度排在屏幕方向、密度之前；sw<N>dp 只在 N ≤ 设备最小宽度时匹配，多份匹配取 N 最大的（如最小宽度 411dp 的设备在 sw360dp、sw600dp 两份里选 sw360dp），land/port 等其余限定词同样先定；不拿已拷进目标工程的那份代替。再按选中目录的密度限定换算固有 dp：xhdpi 为 px/2；没有密度限定（drawable/、drawable-sw<N>dp/ 等）按 mdpi（160），即 px 数就是 dp 数；drawable-nodpi 不随密度缩放，按物理像素显示，目标写 'Npx' 或 this.getUIContext().px2vp(N)，不写成 N vp；外层保留源触摸盒并居中，内层 Image 设固有 dp，不要把 Image 设成盒子尺寸再用 Contain。
2. 映射表写 centerInside → Contain 时，先判断图标是否小于盒子：小于就按固有尺寸显示，只有大于盒子才缩小。 ImageButton（含 AppCompatImageButton）在布局和应用自己的样式里都没写 scaleType 时按 center 处理，不按 ImageView 的 fitCenter：默认样式 Widget.ImageButton 设了 scaleType=center（AppCompat、Material 的 imageButtonStyle 继承它），图标按固有 dp 居中；固定盒带 padding、内容区小于或大于图标时也不把图标改成“盒减两侧 padding”。
3. wrap_content 或 drawableLeft 图标同样取资源固有 dp；输入里没有资源尺寸时先读取图片尺寸，不用经验值占位；源端图片另带 padding 时，按固有比例定宽高后再加 padding，不用固定正方形框再叠 padding 压缩可视图形。仓内同族页面已有的图标尺寸本身也是迁移产物，不能代替对源资源的换算。尺寸由代码指定时（drawable.setBounds 后 setCompoundDrawables、带尺寸参数的封装、LayoutParams 赋值）以调用实参为准，不取资源固有值；公共视图里的图标尺寸由各页面代码设置、目标由共享组件承载时，先 grep 全部调用点读出实参：各处一致按该值写并注明出处，不一致开尺寸参数；只统计到调用次数、或按字号行高估值不算读过实参。
4. 资源是 vector drawable 转来的 SVG 时，固有尺寸取源 drawable 的 android:width/height（dp），不再除密度；源端按 Fit 显示、可能随父宽缩小时写 width('100%') + constraintSize({ maxWidth: 固有宽 }) + aspectRatio(固有宽/固有高)。
5. 把文字或符号按钮换成位图时，点击槽宽高放在外层 Stack/Row，Image 只设图标尺寸，不在同一 Image 修饰链里先写图标尺寸、再保留原槽位宽高。xxhdpi 资源按 px/3 换算（72×72px → 24×24vp，74×72px → 约 25×24vp），换资源后重新核对；槽宽取源布局的承载区宽度，与图标绘制尺寸分开核对。
6. 媒体留给后续批次拷贝时，尺寸仍在本页按源资源像素写定，或登记成可机械校验的交接，不只记“待资源 sweep”。
7. 带 padding 的 ImageView 背景图换成纯色形状时，可见尺寸取布局尺寸减 padding，padding 并入外边距，与同位的热区或进度环保持同心。
8. 多张位图像素不同时逐项换算，或取统一外框配合 Contain；自检已测得位图像素时回到对应 Image 核对宽高是否写入，不只检查 objectFit。

## 可选检查

- dumpLayout 读取图标 bounds 除以屏幕密度，与 Android 固有 dp 逐项对比。

来源支持：20 张卡 · 12 次迁移 · 12 个应用

## 来源（按需复核）

- [case-0e986e77a866e9c59013](../../../store/cases/case-0e986e77a866e9c59013/9c26d498dcd6b344ee4d997f26b79b4f8147347f4e1efc9bbe45cff5f037f334.json) · 结论：diagnosis, recommendation:1
  卡片版本：`9c26d498dcd6b344ee4d997f26b79b4f8147347f4e1efc9bbe45cff5f037f334`
- [case-32570cff5b745932af47](../../../store/cases/case-32570cff5b745932af47/7e9be4581b3c7159372a290635dc3cbfed18d80c8db849c35efeb54ab8590097.json) · 结论：diagnosis, recommendation:1
  卡片版本：`7e9be4581b3c7159372a290635dc3cbfed18d80c8db849c35efeb54ab8590097`
- [case-47b9e1107e4e4ecd40bd](../../../store/cases/case-47b9e1107e4e4ecd40bd/8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b.json) · 结论：recommendation:4
  卡片版本：`8c87baac2b6558513aae019b191512148c28675f4712bac9df05bdc1bfbeb44b`
- [case-4e7e0e12d7b6b08c08b0](../../../store/cases/case-4e7e0e12d7b6b08c08b0/5f374306c9ef6630992ef7e43a6adc014bb944f3f52865385eb545569328fc17.json) · 结论：recommendation:2
  卡片版本：`5f374306c9ef6630992ef7e43a6adc014bb944f3f52865385eb545569328fc17`
- [case-50d5978491b9ba48b899](../../../store/cases/case-50d5978491b9ba48b899/95b6489ffb549cc475f5e6a53177baeb9aa15184b871b38ed146e422e6ab876b.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`95b6489ffb549cc475f5e6a53177baeb9aa15184b871b38ed146e422e6ab876b`
- [case-6f76bc015cd8c022b287](../../../store/cases/case-6f76bc015cd8c022b287/f4f00bc6fec1066c80325a9d7a9529fdf65febaf78fdb6f7d964a4a937ab52a1.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`f4f00bc6fec1066c80325a9d7a9529fdf65febaf78fdb6f7d964a4a937ab52a1`
- [case-747484a613e86334516d](../../../store/cases/case-747484a613e86334516d/e6f1492062b23caf01df2cfaba42ba9fe7d42a88874ea867b6486e7df26deb2d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:5
  卡片版本：`e6f1492062b23caf01df2cfaba42ba9fe7d42a88874ea867b6486e7df26deb2d`
- [case-84754321501fb68838ca](../../../store/cases/case-84754321501fb68838ca/6d8947b991baae4347c6ef5c48fd86089b005928f2e911d848966c8096734f4d.json) · 结论：diagnosis, recommendation:1
  卡片版本：`6d8947b991baae4347c6ef5c48fd86089b005928f2e911d848966c8096734f4d`
- [case-85db2e28957bc67387d9](../../../store/cases/case-85db2e28957bc67387d9/9f57cef13a42c99944dcd213d30fe120341518e4687d99da5e83884dd78e6c12.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`9f57cef13a42c99944dcd213d30fe120341518e4687d99da5e83884dd78e6c12`
- [case-9d7fa754a567e2ecec7e](../../../store/cases/case-9d7fa754a567e2ecec7e/17b48402dc66628013ae831d283ea2a1b55a581ba050090c9db3b358775864a4.json) · 结论：recommendation:4
  卡片版本：`17b48402dc66628013ae831d283ea2a1b55a581ba050090c9db3b358775864a4`
- [case-9f368b7b3a7c125383ce](../../../store/cases/case-9f368b7b3a7c125383ce/c249852f6ee8ba9f5def6d6f7d8b0e8574665be013590315af6cf9948df8cf0c.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`c249852f6ee8ba9f5def6d6f7d8b0e8574665be013590315af6cf9948df8cf0c`
- [case-a4e5ab23491ba9e33487](../../../store/cases/case-a4e5ab23491ba9e33487/51b767cde0987fb422e9a7054fba8fb8e1a3e829f2c1de1e6ee9c58c9a16caeb.json) · 结论：diagnosis, recommendation:1
  卡片版本：`51b767cde0987fb422e9a7054fba8fb8e1a3e829f2c1de1e6ee9c58c9a16caeb`
- [case-ae26f8358584821ce4d4](../../../store/cases/case-ae26f8358584821ce4d4/510686e49e9381d986c609f9031628e9a502a9586cc55cde3245b4847ba6c298.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`510686e49e9381d986c609f9031628e9a502a9586cc55cde3245b4847ba6c298`
- [case-b3ae5713fc8a2fa4132b](../../../store/cases/case-b3ae5713fc8a2fa4132b/e85f67accf3801c38c9fccc1de8034d753211dbb3b41fa4f262e21bef548010a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`e85f67accf3801c38c9fccc1de8034d753211dbb3b41fa4f262e21bef548010a`
- [case-b911ada02f4ec55d7d14](../../../store/cases/case-b911ada02f4ec55d7d14/4a4b4683172037e3a2000f270d847b3db35fdc9567b922e5d3d9d70f34b2873a.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`4a4b4683172037e3a2000f270d847b3db35fdc9567b922e5d3d9d70f34b2873a`
- [case-bf7423609eeb65569b09](../../../store/cases/case-bf7423609eeb65569b09/edca20513e5fd6d23492eed2ea8b6ea459723eaa7d2e0ad38ebb814960691d33.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`edca20513e5fd6d23492eed2ea8b6ea459723eaa7d2e0ad38ebb814960691d33`
- [case-c899964bc55984e0fbc6](../../../store/cases/case-c899964bc55984e0fbc6/cbce1661bf9c47414ca89bc63700169e00eb90c8abe111f4b4d2df4d1859aba6.json) · 结论：recommendation:3
  卡片版本：`cbce1661bf9c47414ca89bc63700169e00eb90c8abe111f4b4d2df4d1859aba6`
- [case-d54a9506e30031090325](../../../store/cases/case-d54a9506e30031090325/07e6a73cb2be0605b6edac7d2dfbffd3c348fe9eafd011acea75e0789ab9c50d.json) · 结论：diagnosis
  卡片版本：`07e6a73cb2be0605b6edac7d2dfbffd3c348fe9eafd011acea75e0789ab9c50d`
- [case-dc3355e53c25753d9c70](../../../store/cases/case-dc3355e53c25753d9c70/7719d5f781b4060cb398632e231e956ac3c4332ed50018fb0f37dc7320f493ea.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`7719d5f781b4060cb398632e231e956ac3c4332ed50018fb0f37dc7320f493ea`
- [case-e7f02c687378e98dc213](../../../store/cases/case-e7f02c687378e98dc213/a1500372aa839e99e99775e34bbd8d826786f0bb7ea5ea685eaf1638e1fe5141.json) · 结论：diagnosis, recommendation:1
  卡片版本：`a1500372aa839e99e99775e34bbd8d826786f0bb7ea5ea685eaf1638e1fe5141`
