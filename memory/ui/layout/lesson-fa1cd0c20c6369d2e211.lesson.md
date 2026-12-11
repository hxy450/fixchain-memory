# 源容器背景遇到 SurfaceView 打洞或变体 drawable 时，按最终可见图层、边界和缩放迁移

ID：`lesson-fa1cd0c20c6369d2e211` · 版本：5

[本主题](index.md)

## 何时使用

Android 根没有 android:background，或 SurfaceView 为 @null 且其实际绘制透明，规格却按未引用颜色、语义色或 Holo 暗底填纯色。根直接引用填满 bounds 的位图或 layer-list，目标漏图层或用 Cover 裁边，也从同一有效根背景分支处理。 还包括源布局或 addView 中有覆盖根容器的 SurfaceView 子类，目标却把容器底图铺在 clearRect 后透明的 Canvas 下面。

## 适用情境

用于由窗口、布局根及选定构建变体决定的背景。把实际背景、透明前景、绘制宿主和边界一起写进规格和 ArkUI。

## 例外与边界

- 源根确有不透明有效背景、SurfaceView 实际绘制了不透明帧、或上层另用透明窗口时，按实际叠层决定可见背景。显式其他 gravity、tileMode、NinePatch、scaleType、主题或代码覆盖按其有效规则，相同显示时沿用。
- 普通 View 或透明前景没有打洞时按真实透底绘制。置顶、非全幅、透明像素格式或变化的 Z 序按有效合成限定范围，抓到的黑底才使用黑值。

## 原因

透明前景露出实际下层，主题 windowBackground 可以是按状态选图的 drawable。同名 color 的语义及 layer-list 各层都有自己的值和边界，替换为孤立色值或默认缩放会改背景画面。 位于窗口下方的 SurfaceView 会在对应区域打洞，窗口自己画的底图在那里被擦掉。目标 clearRect 删除的是画布像素，会透出 ArkUI 自己的背景层。

## 做法

1. 先沿有效构建变体、根布局和运行时 addView 确定图层；源有铺满或部分覆盖的 SurfaceView（含 GLSurfaceView／VideoView）时，按其有效 Z 序、SurfaceHolder 格式、首帧清屏和源可见合成划定底图可见范围，打洞路径走第 8 步。无底图覆盖且源确实透出窗口时，解析有效 windowBackground 的 selector 和状态，取最终 drawable 并用实际引用纠正规格。
2. 加速绘制且 Holo 默认窗口背景未覆写时，在实际内容根用共享 `linearGradient` 和 `GradientDirection.Bottom` 画整高。暗色从 #FF000000 到 #FF272D33，Light（含 DarkActionBar 内容区）从 #FFE8E8E8 到 #FFFFFFFF；停点为 0、1，浅深用主题资源。软件未加速时取对应实色 #FF000000／#FFFFFFFF。实际透到窗口的透明 Surface 或 Canvas 保持透明，窗体内容区背景与系统栏各按有效源边界着色。
3. 先从选定构建变体的合并结果读取有效背景与每层引用；有 layer-list 时保留 XML 中自底向上的绘制顺序，在有界 Stack 落底色、全盒图、定位覆盖图和前景内容；纯位图则按整个宿主显示盒承载。
4. 可见背景中使用默认填充的 BitmapDrawable、显式 fill 或 fitXY 用同尺寸外盒加 .objectFit(ImageFit.Fill)，分层时把此 Image 放在内容背后。有确定的两轴边界且只需容器背景时，可用 .backgroundImageSize({ width: "100%", height: "100%" }) 铺满；固定底图的位置仍取实际宿主。
5. 定位覆盖图按生效 drawable 解析出的宽高、重力和 inset 在同一宿主设置独立边界；顶部水平居中图用顶部居中和源 top 偏移，实际尺寸、主题或深浅配置沿用对应资源。源 ImageView 的 CENTER_CROP 在扣内距盒内用 Cover，FIT_CENTER 在同盒用 Contain。
6. 资产已经提供时接入正确目标资源引用。若工程约定收尾补媒体后才编译，先把每个 Image 写到最终位置并用约定的目标资源名，在交接列源文件及目标引用；若中途要编译，先补可用资源或使用已约定的可编译替代资源保留组件槽位，并交给可改资源与引用的写者闭合。
7. 收尾需补的媒体和其有效 Image 引用一同核定；用脚本批量对照本次图层清单、目标资源定义和实际引用，处理只有媒体文件、注释或错误变体的项。
8. 处在窗口下方且实际打洞时，容器底图只画未打洞部分，Canvas 区域渲染参照画面的有效底色或底图。源按默认不透明格式清屏并实测为黑时，在对应根或同域 Stack 用浅深同值 #FF000000，省去打洞区的底图，按帧保留 clearRect，再画内容。

## 可选检查

- 对源图与宿主比例不同的布局核四边是否按源可见，并核顶部对齐图的位置、层级与尺寸。
- Android 和 ArkUI 取同一帧、相同可见区域核 Canvas 底色和边缘。未覆盖区域仍核底图可见范围。

来源支持：5 张卡 · 5 次迁移 · 5 个应用

## 来源（按需复核）

- [case-0dd25455d592a77ed652](../../../store/cases/case-0dd25455d592a77ed652/19d02d00861a1bd7de2ec6438327de64840673553c49ad924dd1632801b8a9d2.json) · 结论：diagnosis, recommendation:3
  卡片版本：`19d02d00861a1bd7de2ec6438327de64840673553c49ad924dd1632801b8a9d2`
- [case-25f05bb6ccf6238a63a1](../../../store/cases/case-25f05bb6ccf6238a63a1/12bb60e9468ba072bb8a9a389a250d67fa65854706daf99099d3acfbbc56dc5e.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`12bb60e9468ba072bb8a9a389a250d67fa65854706daf99099d3acfbbc56dc5e`
- [case-2a82c31c11fb4f1c7fa5](../../../store/cases/case-2a82c31c11fb4f1c7fa5/132c2ab24a4579de3f2784072ef4a1e78dfaf66e77c59db9011a995d5a1893c3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`132c2ab24a4579de3f2784072ef4a1e78dfaf66e77c59db9011a995d5a1893c3`
- [case-31a0a063e8315d356c6c](../../../store/cases/case-31a0a063e8315d356c6c/6ff9e5e48f00fcf6772f0fcb5bc04bb13510eea7a63a47041a3c2755b16eaad6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`6ff9e5e48f00fcf6772f0fcb5bc04bb13510eea7a63a47041a3c2755b16eaad6`
- [case-bcb4b234c7b3327e2100](../../../store/cases/case-bcb4b234c7b3327e2100/48e25a7d2498dc3fb69ab265d6940adf5a422adf40cd38f8f7a8ffade949a244.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`48e25a7d2498dc3fb69ab265d6940adf5a422adf40cd38f8f7a8ffade949a244`
