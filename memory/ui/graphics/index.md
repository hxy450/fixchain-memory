# ui/graphics

图标与图形资源：动画矢量的状态帧、Lottie 动画层的接入、被注释的自定义绘制绑定、系统符号替代、资源迁移中的静态化标注，图标固有尺寸与 scaleType（含 vector 转来的 SVG），整屏背景图的缩放方式，自定义图片组件的形状与裁剪（含被父级自定义 Layout 放置时），自绘图表的坐标原点，按使用场景区分的资源变体映射，自绘视图自适应尺寸公式的参照基数，按产品 flavor 覆盖的 layer-list 根背景逐层落地与位图暂缺时的引用保留，以及多个指标共用的绘制分支按源端通用参数（线宽、描边）统一实现，缺失原图时从 Android 复制且不以近名图标或着色替代，文字字符按钮的字形；自绘 View 移植到 Canvas 的单位、帧循环、位图缓存语义与文字度量见子主题 canvas；自绘角标与圆点按调用分支推导尺寸（半径与直径）；动画矢量（AVD）两态之间的形变过渡；Coil 全局 ImageLoader 的默认占位、错误图与解码器（动图是否播放）写进图片契约；Bitmap.recycle 迁成 PixelMap.release 的唯一所有者，降采样与 EXIF 方向迁到 ImageSource；手写带旋转与镜像的最近邻重采样的坐标映射

[上一级](../index.md)

## 子主题

- [canvas](canvas/index.md) — 自绘 View（onDraw、Paint）移植到 ArkUI Canvas：上下文单位域与跨域换算，invalidate 与帧循环，每帧起始画面（清屏），预烘焙位图改每帧绘制时的取值时机与缩放语义，字体串格式与字体就绪，文字基线度量与段落方向，SurfaceView 自建线程渲染循环的实例结构、vsync 驱动与 surface 失效，位图按密度解码与预缩放采样，Paint 状态读回改为组件自记（上下文属性只写不读）

## 本级经验

- [AnimatedImageVector/animated-vector 按 atEnd 在起止帧之间实现形变过渡；同名静态 SVG 只是起始帧，两态静态帧或符号切换只在已批准降级时使用](lesson-e6b1f9094ec3b905cab5.lesson.md)
  - 时机：规格提取与界面实现阶段，为 AnimatedImageVector/animated-vector 图标确定实现方案、各状态显示的帧与状态切换时的过渡时；以及资源迁移阶段遇到 animated-vector 时
  - 情境：源码用 AnimatedImageVector.animatedVectorResource 与 rememberAnimatedVectorPainter(icon, atEnd)，atEnd 由完成、运行等状态决定，animated-vector 的 objectAnimator 以 pathData 的 valueFrom/valueTo、duration 与 interpolator 描述两态形变；目标没有直接等价组件，资源目录里的同名媒体是资源迁移从起始帧导出的静态 SVG；规格可能允许资源动画或等价符号，或写“图标态切换即可满足”。
  - 例外：决策记录以编号批准省略形变过渡、差异验收与之一致时，按批准的两态静态帧或等价符号实现，仍按状态分别给出起止帧
- [Bitmap.recycle 迁成 PixelMap.release 前先定唯一所有者：成品只释放一次，多方持有时各自 cloneSync](lesson-df776e3d7e58109f25cc.lesson.md)
  - 时机：图像处理与保存实现阶段，把 Android Bitmap 的后处理、缩略图生成与 recycle 迁成 PixelMap 调用，或把同一张图同时交给多个消费方（画廊图标、Canvas 覆盖层）时
  - 情境：源端后处理函数返回新位图并释放输入，调用处把返回值赋回同一变量，缩略图与末尾 recycle 都针对成品；调用方另外再 recycle（Java 的 recycle 可重复调用，冗余调用无害）。目标 PixelMap.release 后对象不再可用，同一张图还可能经回调分发给多个组件。
  - 例外：PixelMap 的 cloneSync 与 clone 都从 API 18 起提供，对 YUV、ASTC 格式的 PixelMap 会抛错（62980103）；工程最低 API 低于 18，或要分发的图是这些格式时，改用“一方持有并负责释放、其余只借用不释放”的方式，不要硬写 cloneSync
- [Canvas 加 PorterDuff 的位图裁形用 drawing.Canvas 改写，搬字节时写明源像素格式](lesson-3f873dcbdabd18040124.lesson.md)
  - 时机：界面与通知实现阶段，把 Android 对 Bitmap 做圆形等形状裁剪的代码改写成 PixelMap 处理时
  - 情境：源端对解码出的 Bitmap 做形状裁剪（drawOval 后以 PorterDuff SRC_IN 画回原图，颜色不变）供通知大图标等使用；目标打算用 readPixelsToBuffer 读出字节、改像素后 image.createPixelMap 重建。
- [Coil 全局 ImageLoader 的占位、错误图、解码器与网络拦截写进图片契约：没装 GIF 解码器时只显示动图首帧](lesson-544f9fa8eff09aca5f52.lesson.md)
  - 时机：规格提取阶段整理图片加载管线与设置位归属时；界面实现阶段把经应用自定义全局 ImageLoader 加载的 Coil AsyncImage 映射为 ArkUI Image 时
  - 情境：Android 图片组件经应用的 ImageLoaderFactory 或 Coil.setImageLoader 加载，默认 loader 设 placeholder、error、crossfade 并只装部分解码器，autoPlayGifs 一类设置位切换到带 GIF 解码器的 loader；默认 loader 还可能装网络拦截器，按偏好与网络状态改写请求（如「仅 WiFi 加载图片」开启且当前网络计费时只读缓存）。目标用 ArkUI Image（默认播放动图）与 alt 实现。
  - 例外：只对动图源取首帧，静态图照常用 Image；设置位打开、或界面本来就用带 GIF 解码器的 loader 时，直接用 Image 播放，Image 会在节点不可见时自行停止动画，不需要另写暂停逻辑；用 ImageSource 取首帧时 DecodingOptions.index 不写就是第 0 帧，不需要另设
- [ShapeableImageView 带 android:padding 时，裁剪形状和描边画在扣掉内距的矩形上](lesson-fa6353dd8744eaa10f81.lesson.md)
  - 时机：界面实现阶段，把带内距和描边的圆形或圆角 ShapeableImageView 落成 ArkUI 节点尺寸时
  - 情境：源 ShapeableImageView 同时设 android:padding 与 strokeWidth 或 shapeAppearance，目标准备在视图边长的节点上设 borderRadius、border。
- [android:background 的整屏背景位图按拉伸铺满映射，不默认用 ImageFit.Cover 裁切；被铺满且未置顶的 SurfaceView 盖住时不建背景层](lesson-7708f650eb4b55dce045.lesson.md)
  - 时机：界面实现阶段，把源根布局的 android:background 背景图转换为 ArkUI 背景 Image 或背景图属性时；规格提取阶段为承载自绘游戏视图的页面确定背景层与画布叠放关系时
  - 情境：源根容器以 android:background=@drawable/xxx 铺设整屏背景位图，背景上画有需要完整显示的图文；目标用 Stack 底层 Image 或背景图属性重建。 也包括根容器内 addView 或布局了铺满的 SurfaceView/GLSurfaceView 子类（未调用 setZOrderOnTop(true)，绘制时 drawColor(Color.TRANSPARENT, PorterDuff.Mode.CLEAR) 清屏或不画底色），目标准备用 Stack 叠放背景 Image 与透明 Canvas。
  - 例外：源端是 ImageView 且显式 scaleType=centerCrop 一类裁切语义，按该 scaleType 映射；背景 drawable 不是普通位图时不一律拉伸：带 gravity 或 tileMode 的 &lt;bitmap&gt; 按其对齐或平铺方式映射，.9.png 按九宫格拉伸映射，layer-list 逐层按各自的 drawable 映射；源容器内铺满的 SurfaceView/GLSurfaceView/VideoView 未 setZOrderOnTop(true)：该区域的父容器背景在源端不可见，不建背景层，按做法第 1 步取可见底色
- [从源端自绘角标、圆点控件推导目标固定尺寸时，按调用实际进入的分支取尺寸函数，drawCircle 的半径换成直径，密度分支写明所取档](lesson-99fe69fc59afa886750d.lesson.md)
  - 时机：界面实现阶段（含补齐遗漏元素的返修），把 Android 自定义 BadgeView、红点 View 等按计数与屏幕密度分支计算尺寸的控件改写为固定 vp 的 Circle 或 Text 时
  - 情境：源端以 setBadgeCount(0) 一类调用显示无数字红点，尺寸由 dp 半径基数、计数分支（无数字、个位数、更多）和密度分支共同决定，绘制用 drawCircle(半径)；目标用固定 vp 的 Circle 复刻，常叠在高度很小的入口 chip 或图标上；协调者可能转述或改写尺寸。
- [修共享绘制分支里某一指标的显示差异时，按源端通用规则统一实现，不写单 key 特判；先列出落入该分支的全部指标](lesson-17d6e4c04764983be25a.lesson.md)
  - 时机：界面绘制修复阶段，按用户对某一指标的视觉反馈，调整多个指标共用的 Canvas 绘制分支（线宽、描边、填充样式）、且源端该参数不按指标区分时
  - 情境：源端同类图形由通用 helper 按统一规则绘制（如 drawBars 中 STROKE/FILL_AND_STROKE 与 strokeWidth ?: 3f 像素），不区分指标 key；目标多个指标经分派落到同一绘制分支，用户只报告其中一个与源端粗细不一致。
  - 例外：源端对个别指标显式传了不同的线宽或样式（如构造绘制配置时单独给出 strokeWidth、isStroke）的，那份按指标的差异照源端保留，只把走默认值的指标统一到默认规则；源端线宽为 0（hairline，最细线）时，目标 lineWidth 不能写 0（0、负数按默认值处理），写成 1 个物理像素对应的值（vp 上下文用 px2vp(1)）
- [图标按源端原始资源落实：缺失时从 Android 密度目录、SDK 平台或依赖库 AAR 复制原图，不用字形、近名图标、系统符号或二次着色替代](lesson-943544ce27bf04f9faf8.lesson.md)
  - 时机：页面转换与截图对齐修复阶段，把源布局中的 @drawable 引用（头像、图标、装饰图、带透明边缘的头图、行尾箭头）落成 $r('app.media.X') 并确认资源是否已迁移时；为工具栏、菜单行、操作栏与悬浮入口选定图标资源，或在已有页面上把占位符号换成源端图标时；规格提取阶段为源端图标与界面字符写转换决策时
  - 情境：资源迁移把 drawable-xhdpi 等位图直接复制到 resources/xldpi/media 一类限定词目录，不在 base/media；构建日志对这些图只报“does not have a base resource”警告；工程里还有外观相近的通用图标（如生活指数图标）。 也包括规格或布局已给出原始 drawable 名，目标 media 却只有其他模块的同类近名图标（如带 1/2 后缀的阅读器图标），现有代码用 SymbolGlyph 或 Unicode 字形占位，或工程 skill 要求图标优先用已验证的系统 symbol；以及源端用粗体文字字符（“-”“+”）充当按钮图形。也包括源端 Text 直接显示 emoji 字符（如 ⭐、☕️），规格或写者按“不把 emoji 塞进 Text 当图标”一类 symbol 规则改成 SymbolGlyph。 也包括图标由平台主题或框架控件提供（ActionBar 的 Up 与溢出按钮、CheckBox 勾选图），应用 res 里没有同名资源，写者以“平台 chrome、应用无源图”为由用 Polyline、Circle 或字形自绘。 也包括 AppCompat Activity 调 setDisplayHomeAsUpEnabled(true)，返回箭头由 appcompat 库主题提供，已迁移的 media 目录里找不到，目标准备改用系统符号。
  - 例外：源端在布局或代码里给图标设了着色（ImageView 的 android:tint / app:tint、setColorFilter，Compose Icon 的 tint，或矢量自带的 android:tint 主题属性）时，目标按同一颜色给 SVG 设 fillColor、给位图设 colorFilter，这是还原源端着色，不属于第 5 步的二次着色；把占位符号或近似图标换成原图时只换图源：原有的按钮或可点击容器、点击回调、无障碍文字保留，图标显示尺寸、点击区与间距按源布局取，不随换图改动
- [图标按资源固有 dp 显示、触摸盒放在外层：centerInside、wrap_content 或未设尺寸的图片不设成盒子尺寸再 Contain，同一 Image 上后写的槽位宽高会覆盖图标尺寸](lesson-bdc493f5950835f9bfcc.lesson.md)
  - 时机：界面实现阶段，把 ImageButton/ImageView 的固定触摸盒与 scaleType、或 wrap_content/drawableLeft 图标翻译成 ArkUI Image 尺寸时；复用已完成页面的控件行时；为不设尺寸的 Compose Image(painterResource) 确定目标尺寸时；把工具栏的文字或系统符号按钮替换为位图 Image，确定图标显示尺寸与点击热区时；把 GridView/ListView 适配器条目或 LinearLayout 权重行里的 wrap_content 位图确定盒尺寸时
  - 情境：源图标按钮是固定 dp 盒加 scaleType=centerInside，或图标以 wrap_content、TextView drawableLeft/Start 显示，渲染尺寸取决于资源像素与密度目录；映射参考把 centerInside 对到 ImageFit.Contain。也包括 Compose Image(painterResource(vector drawable)) 不设尺寸、按 drawable 声明的 dp 固有尺寸与 ContentScale.Fit 显示，目标 SVG 由 vector drawable 转来。 也包括工具栏按钮原本在组件上链式设置点击区宽高（如 .width(40).height(48)），替换成位图后又在同一 Image 前面写图标宽高；源图标在 drawable-xxhdpi，目标资源放在不分密度的 base/media。 也包括多个列表页共用的推广卡片里，角标 ImageView 为 wrap_content 加 centerInside，位图在 drawable-xxhdpi，媒体留给后续批次拷贝。也包括 ImageView 用 padding 缩小可见图形（如圆形垫底），目标准备换成纯色形状。也包括轮播标题图一类 wrap_content ImageView，位图只在 drawable-xhdpi，目标 Image 只设 objectFit、未设宽高，映射参考写“wrap_content → 无需设置，自动适应”。 也包括 GridView/ListView 适配器条目里 wrap_content 的 ImageView，或纵向 LinearLayout 里 wrap_content 加 layout_weight 的 ImageView：未设 adjustViewBounds，位图只在低密度目录（如 drawable-ldpi），按设备密度放大后宽于列宽或父宽。
  - 例外：图片位于权重行或定尺寸父格中、固有尺寸大于父级可给的空间时：只在父级给出上限的那一轴夹紧图片盒，位图在盒内等比缩小（FIT_CENTER/Contain），不按固有尺寸溢出，也不填经验值；写后与源端截图核对盒位置。ImageView 未设 adjustViewBounds（默认 false）时 onMeasure 对宽、高分别 resolveSize，未超限的轴仍是密度缩放后的固有尺寸，盒子不等比收缩，这个尺寸也是 LinearLayout 量子项、分余量所用的自然尺寸；GridView/ListView 只把条目宽定为列宽，条目高按 UNSPECIFIED 测得（固有高加条目 padding），不为套用本例外给格子补宽高比（如 aspectRatio(1)）。只有 adjustViewBounds=true 时盒子才按位图比例收缩。固有像素按 Bitmap.scaleFromDensity 取整：(px×设备dpi+目录dpi/2)/目录dpi（本机 android-36.1 源码 Bitmap.java） - 源 ImageView 在定尺寸的盒子里用 fitCenter（布局与样式都没写 scaleType 时的默认）、fitXY 或 centerCrop 时，图片本来就按盒子缩放（小图也放大）：目标 Image 设成盒子尺寸并对应写 Contain、Fill、Cover 是对的，不按本条改成固有尺寸；本条只管 centerInside、center、wrap_content 与未设尺寸的情形
- [图片位的缺图兜底按源端图片请求工厂的规则与默认图实现，不沿用转换阶段的示例内容图](lesson-022f4666d12490a910ca.lesson.md)
  - 时机：页面转换阶段给图片位填展示数据，以及功能切片接入真实数据、为封面、头像等图片确定数据来源与缺图兜底时
  - 情境：源端图片经统一的请求工厂或扩展函数解析：按实体 ID 拼静态地址，子项无图时退回父项的图，本地文件与加载失败用应用自己的默认图；目标页面先由转换阶段放示例内容图占位，再由后续切片接真实数据。
- [手写带旋转的最近邻重采样时在旋转后坐标上遍历：步长与夹紧按换轴后的选区边取，映射按源端旋转方向推导，镜像先在旋转后空间翻转](lesson-2d49d0e14d91fe1ca3d6.lesson.md)
  - 时机：数据层或图像管线实现阶段，用 ArkTS 像素循环替代源端 GL 渲染器或 Matrix 的旋转、镜像与缩放，确定输出坐标到源坐标的映射时
  - 情境：源端参数把 Rotation 定义为顺时针（或写明其他方向）、90/270 交换 oriented 宽高，Mirror 作用于已旋转的图像；目标按输出像素逐点取源像素（最近邻），先按 oriented 尺寸算出输出宽高。
- [无来源、无数据的兜底预览不添加源端没有的装饰：边框、选中态等可选视觉属性在未选择时不由兜底层伪造](lesson-c8909c3cb5f925913407.lesson.md)
  - 时机：界面实现或返修阶段，为编辑页、详情页的预览补无预览源、无数据时的兜底态、且源端预览容器在没有内容时本身不带装饰时
  - 情境：源端预览容器本身是空容器，由运行时填入组件视图；可选视觉属性（如边框）默认未选择，选择后才绘制；目标要为没有预览源的状态写占位，并在其上叠加真实的选中层。
  - 例外：源端的空容器或占位布局自己就带背景色、描边或占位图的，照源端保留，不当成伪造的装饰删掉；只去掉源端没有、而且会被误认为“已选择”的装饰；目标里原有的空白兜底（如只放一个 Blank）本身符合源端，不要换成自绘占位框
- [根背景是按产品 flavor 覆盖的 layer-list 时按生效版本逐层落成组件；位图暂缺也保留 Image 引用并申报，不降成纯色底](lesson-0da8733ee0a6c52924da.lesson.md)
  - 时机：页面界面转换阶段，迁移根布局的 layer-list 背景 drawable（含产品 flavor 覆盖 main 的情形），尤其所需位图尚未进入目标 media 时
  - 情境：源页面根背景是 layer-list（纯色底、全屏位图、定位的品牌图），main 与产品 flavor 的 sourceSet 各有一份，flavor 版覆盖 main；规格要求 Stack 加全屏 Image 背景；目标工程缺失的资源由后续批次统一补源，转换期不编译。
  - 例外：逐层落成组件时保持 layer-list 的层序：layer-list 按 item 顺序绘制、后面的 item 盖在上面，Stack 也是后声明的子组件盖在前面，所以 Stack 子组件按 item 原顺序排列，不要为了把背景放在一起而调换顺序；纯色底用 Stack 自身的 backgroundColor 时它始终在所有子组件之下
- [沙箱图片文件交给 Image 字符串 src 前用 fileUri.getUriFromPath 转成 file:// URI；文件读写与 fd 消费者用原路径](lesson-d0495954eccb70a8f5fb.lesson.md)
  - 时机：界面实现阶段，把图片服务下载或缓存到应用沙箱的文件交给 Image 组件显示时；编写图片服务交给界面的结果契约时
  - 情境：图片由应用自己下载、缓存在 context.cacheDir 或 filesDir 下，服务结果携带原始文件系统路径（/data/storage/… 形式，如 localPath 字段）；界面以 Image(字符串) 渲染并在 onError 回退占位图；同一文件可能另有 fileIo.open 或文件描述符消费者（如服务卡片的 formImages）。
  - 例外：src 已是 file:// URI、网络 URL、$r/$rawfile 资源或 PixelMap 时原样传入，不再转换
- [源 vector 图标转 SVG 由 Image 加载、不手绘 Path；fillColor 只换填充，带描边的另行着色](lesson-14333ce552ba39d456f2.lesson.md)
  - 时机：界面实现阶段，把 ImageButton、Toolbar 导航图标或 layer-list 图层里的 vector drawable 落到 ArkUI 按钮或自定义工具栏时
  - 情境：源图标是 vector drawable（viewport 24×24，路径常为黑色基础填充，由外层 vector 或控件的 tint 着成白色），可能作为 layer-list 上层按等量 inset 叠在 oval 圆底上，或由 AppCompat 主题提供为返回箭头；目标准备把 pathData 抄进 Path().commands，配 fill 与 scale 绘制，并在多个页面复用同一片段。也包括带 strokeColor 的 vector（如圆点背景）经 tint/backgroundTint 整枚着色，目标准备写 Image(svg).fillColor。
- [源码调用项目自定义图片组件时先读组件定义（含被父级自定义 Layout 放置时）：CircleShape + Crop 译为 Cover + borderRadius(边长/2) 并确认裁剪生效，不以裸 Image + Contain 代替](lesson-9dcd69d2824702310959.lesson.md)
  - 时机：页面转换与巡检修复阶段，把 Compose 页面里的自定义图片组件调用翻译为 ArkUI Image，确定形状、裁剪与填充方式时；把 Compose 自定义 Layout（measurables、Constraints.fixed、placeRelative）转写为 ArkUI Stack/position，为被放置的子组件落定形状时
  - 情境：Compose 页面通过项目自定义组件（ui/components 下的 XxxImage 一类）渲染图片，shape = CircleShape、contentScale = Crop 写在组件定义里，调用点只传资源与 size/modifier；页面规格只写图片尺寸；目标端的共享组件可能尚未生成，或页面选择内联 Image。也包括父级自定义 Layout 以 Constraints.fixed 给共享图片组件指定尺寸和位置、容器再裁掉溢出，形状写在子组件定义里，同页另一处也调用同一组件。
  - 例外：自定义组件把 shape、contentScale 作为参数、某个调用点显式传了别的值时，那个调用点以它传的值为准；反过来，源码调用点没有覆写的，目标也不要为保持已有页面外观加 cornerRadius: 0 一类覆写；Image 不写 objectFit 时本来就是 ImageFit.Cover，已有代码省略 objectFit 不算错，不必为此改动；要补的是圆角与裁剪
- [源端 Adapter 中被注释掉的数据绑定视为未启用行为：按 XML 的静态属性实现，不据注释代码或 ViewModel 重建动态效果](lesson-cd87ec49e06af8e6459a.lesson.md)
  - 时机：界面实现阶段，转换 item 布局中的自定义绘制 View（曲线、进度、图表）、且源 Adapter 对它的数据绑定被注释掉时，决定其数据绑定时
  - 情境：源 Adapter 对自定义 View 的数据绑定整段被注释，只剩 XML 中的静态属性（颜色、点色、尺寸）；ViewModel 仍计算着可能用于绑定的值（如 maxTop/minTop）；决策账本规定注释和死代码不迁移。
  - 例外：只在 Adapter 里被注释不等于整个 View 没有数据：同一 View 在 ViewHolder 其他方法、Fragment 或 View 自身初始化里仍有未注释的设置的，那部分照常迁移；静态外观按该 View 在没收到数据时 onDraw 实际画出的样子（各字段的初始值）实现，不只看 XML 属性名猜
- [源端按使用场景返回不同资源变体时，按取值字段分别映射，不用一个映射覆盖所有场景](lesson-c65e8e59008a5e31bcad.lesson.md)
  - 时机：界面实现与返修阶段，把源端“编码 → 资源”的映射函数（如天气编码到图标）迁移为 $r 资源映射、且源端同一编码按使用场景取不同资源变体时，为各使用处选择资源时
  - 情境：源端一个编码对应多种资源（白色图标、背景图、另一色系图标等），经 iconEx/bgEx/icon2Ex 一类字段分别取用，页面不同位置（顶部、小时卡、选中/非选中、列表）绑定不同字段。 也包括同一编辑选项在选择列表与主预览取自不同资源族：列表 Holder 用固定 drawable（setBackgroundResource），主预览按组件尺寸加载 cover/&lt;尺寸&gt;/&lt;id&gt;.webp。
  - 例外：源端各使用处实际绑定的是同一个取值字段、同一套资源的，单一映射就是对的，不要为了套用本条拆出源端没有的变体或改动已经按源端取对的资源
- [源端按目标像素尺寸缩放位图时，PixelMap.scale 传倍数而不是像素边长](lesson-a98ee07d9abfb205165b.lesson.md)
  - 时机：图像处理实现阶段，把按目标像素尺寸缩放位图的调用迁成 PixelMap.scale / scaleSync 时
  - 情境：源端用 ThumbnailUtils.extractThumbnail(bitmap, 宽px, 高px)、Bitmap.createScaledBitmap 等给出目标像素尺寸；目标准备用 PixelMap.scale / scaleSync。
- [源端用 Lottie 播放动画（View 动画层或 Compose 插画）时接入 @ohos/lottie 并迁移 JSON，按源端播放方式播放，不以静态图替代](lesson-ea55fe23fea47c1cfca3.lesson.md)
  - 时机：界面实现阶段，转换含 LottieAnimationView、setAnimation("json/...") 或 Compose LottieAnimation 的页面头图、背景、空态与错误态插画时；规格提取与共享组件派工阶段描述这类插画时
  - 情境：Android 页面在静态背景 ImageView 之上叠加 LottieAnimationView，代码按天气、昼夜等状态选择 assets/json 中的动画文件；或 Compose 共享空态、错误态组件用 rememberLottieComposition 加载 res/raw 动画，以 isPlaying = true、iterations = IterateForever 自动循环播放。目标工程可能尚无 lottie 依赖，静态兜底图或同名静态图标已迁移，动画 JSON 可能已在目标资源里。
  - 例外：接入动画时保留源端的播放方式和来源：布局里的 lottie_autoPlay、lottie_loop（以及代码里对播放、循环次数的设置）决定是否自动播放、是否循环，不要一律改成自动循环；动画文件按源端 lottie_fileName、lottie_rawRes、lottie_url 或 setAnimation 实际指向的那一份迁移；已迁移的静态背景图保留在动画层下面作为兜底，不因接入动画而删掉
- [源端用图标字体（如 FontAwesome 字形配 Typeface）画单色、随主题着色的图标时，目标保持单色并接当前主题色，不写成彩色 emoji](lesson-0ea432edac8ae0836592.lesson.md)
  - 时机：界面实现阶段，为文字旁的小图标（频率、提醒等副标题图标）选择目标承载方式与颜色时
  - 情境：源端 TextView 设置图标字体 Typeface，文本是字体里的字形码点（如日历、铃铛），颜色取当前主题的对比色属性；规格可能已写“映射为系统符号或 SVG”。目标写者在 Text 里放了 📅、🔔 一类 emoji 并设 fontColor。
- [界面里画应用自身图标时，不把 layered_image 名字交给 Image：它是分层图标描述文件，不是图片](lesson-79459b567aa0cfe5be46.lesson.md)
  - 时机：界面/主题实现阶段，为应用内界面要显示的应用自身图标（源端 applicationInfo.loadIcon 或 @mipmap/ic_launcher）选定目标资源、把资源名交给 Image 时
  - 情境：源端在应用内界面（如图标包/提供方列表、关于页）把应用启动图标当图片画出来；目标工程 resources/base/media 下同时有 app.json5 应用图标用的 layered_image.json（内容为 layered-image 前景/背景引用的 JSON 描述文件）和普通图标图片文件，界面按资源名经 $r('app.media.&lt;名&gt;') 交给 Image。
- [移植自适应尺寸公式时把参照基数（如按 6 周计算的参考格高）写成独立常量，不用当前布局的实际值替换](lesson-f395cbdf6742a7f4c761.lesson.md)
  - 时机：界面实现阶段，把源端自绘视图的自适应行高、字号等公式移植到目标 Canvas 时
  - 情境：源端在自动行高模式下用固定参考值（如 6 周月份的格高）反推每格事件区高度并保证最少可见行数；目标按当月实际周数（5 或 6 周）平分格高，同一行高在 5 周月份应多显示行。
- [自绘图表的折线点与节点标签共用同一坐标原点：点坐标已含顶部留白时，不再给图形节点加同向 position 偏移](lesson-dca31bed776aaf7cb328.lesson.md)
  - 时机：界面实现阶段，把 Android 自定义 ItemDecoration/Canvas 图表（温度折线、趋势图）转换为 ArkUI Canvas、Polyline 或 Shape、且点坐标沿用源端已含顶部留白的映射函数时
  - 情境：源端在同一画布坐标里用 valToY 一类函数（已含 paddingTop 与文字高度）画折线和节点标签；目标把折线画在 Polyline/Shape 上并用 position 定位，标签另用 Text 定位。
  - 例外：点坐标是按图形节点自身区域算的（映射里没有计入顶部留白）时，图形节点上的 position 偏移正是和标签对齐所需，不要删掉；留白只在点坐标和 position 两处中的一处计入
- [菜单或下拉行的图标要按主题色着色时，用自定义行里的 Image.fillColor，不把 SVG 直传给菜单项](lesson-531fbbbe735c34ea3e26.lesson.md)
  - 时机：界面实现阶段，为带图标的下拉或菜单行选定承载组件时
  - 情境：源端菜单或下拉行的图标（drawableStart 或 item 图标）在矢量自身或布局上引用主题色，转换后的 SVG 只有占位色；目标准备用 bindMenu 的 MenuElement 数组或 MenuItem 的 startIcon。
  - 例外：图标资源自带的颜色就是源端显示色（没有主题着色）时，可直接传给系统菜单
- [降采样与 EXIF 方向迁到 ImageSource：用 desiredSize 而非 sampleSize，ORIENTATION 的描述字符串映射成角度](lesson-108eabea8042e1daf064.lesson.md)
  - 时机：图片解码与缩略图实现阶段，把 Android inSampleSize 降采样与 ExifInterface 整数方向读取翻译为 image.ImageSource 的 createPixelMap 与 getImageProperty 时
  - 情境：源端按 inSampleSize 算法降采样解码，并以整数读取 EXIF 方向后旋转；目标准备把 sampleSize 直接填进 DecodingOptions，把 getImageProperty(ORIENTATION) 的返回值 Number() 成角度。
  - 例外：源端算出的 inSampleSize 小于等于 1 时安卓按原图解码，目标这时不填 desiredSize（不写即按原图尺寸），不要为了统一写法硬算一个尺寸；方向映射以源端实际处理的取值为准：源端只处理 1、3、6、8 四个整数、其余按不旋转的，目标对带镜像的 "Left-top" 等描述值和 "Unknown Value &lt;number&gt;" 也按 0 处理；源端还处理镜像方向的，把镜像值一并映射，不要只留四个旋转角
