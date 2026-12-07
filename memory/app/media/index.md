# app/media

媒体与文件的用户可见性：SaveButton 安全控件的样式与授权时序、picker 导入导出、沙箱产物的导出、本地文件的播放 URI，以及按序浏览媒体时后续项的图片预取，以及长内容保存为图片时的快照尺寸限制与分段渲染；保存到相册或文件的权限、URI 取 fd 与下载任务生命周期；本应用最近媒体以自身保存的 URI 为准（整库查询的读权限）、带系统确认框接口的用户取消与失败区分、查看或分享媒体的 Want 类型与读授权；系统选择器与外部打开交来的授权 URI 取 fd，源端目录树授权在手机端的替代

[上一级](../index.md)

## 本级经验

- [SaveButton 授权后的回调里只做快速写入：下载等耗时准备放在点击之前](lesson-089bb378b1ec034a3e84.lesson.md)
  - 时机：实现或改造 SaveButton 保存链（如把多步流程改成主按钮直接保存）时
  - 情境：页面用 SaveButton 临时授权经 photoAccessHelper 写系统相册；保存前需要下载或缓存网络文件；原链路先准备好文件再显示或启用 SaveButton。
  - 例外：把准备工作移出回调时，回调里非 SUCCESS 的分支要保留：首次点击会先弹系统授权弹窗，用户取消或授权失败时回调结果为 TEMPORARY_AUTHORIZATION_FAILED（开启 userCancelEvent 后取消为 CANCELED_BY_USER），这时不写相册，并保留原有的失败或取消提示，不当作已保存
- [SaveButton 的底色与圆角设在控件自身，不设透明底再靠外层容器画外观](lesson-e1211056a34f58403e3a.lesson.md)
  - 时机：界面实现阶段，用 SaveButton 等安全控件替代源端自绘样式按钮（渐变、半透明胶囊、圆角描边）时
  - 情境：源端主操作按钮带渐变或半透明底、圆角或描边；迁移要求改成 SaveButton 安全控件（文案只能用系统预设，样式能力受限，如不支持渐变），实现者打算让外层容器画外观、控件自身设 Color.Transparent。
  - 例外：源端是半透明底时不必改成纯色：背景色高八位的 α 不低于 0x1a 的半透明色直接设在 SaveButton 上就会保留；只有 α 低于 0x1a（含 Color.Transparent）时才会被系统改成不透明
- [从图库选图用系统 PhotoViewPicker 并复制进应用目录：一次性处理放缓存，要写进持久配置的复制到 filesDir 并校验非空；不以申请 READ_IMAGEVIDEO 读媒体库或经权限未接通的自建相册页实现](lesson-ad1db0aa0434c2e766fd.lesson.md)
  - 时机：平台能力映射与实现阶段，为“从相册选择图片导入”选择 HarmonyOS 读取方式与权限声明时，包括在 Flutter 本地兼容插件中实现选图时；为背景等持久配置接入“从相册选一张图”并保存结果时
  - 情境：源端经媒体库查询（MediaStore，或 photo_manager 一类插件）列出并读取相册图片，依赖媒体库读写权限；目标应用为普通应用，功能只需用户主动选择的图片。 也包括选出的图片要作为背景等持久配置反复读取，而工程里另有依赖 getAlbums 全量查询、带未完成权限或相册绑定 TODO 的自建选择页。
  - 例外：应用已确认具备申请 READ_IMAGEVIDEO 所需的签名等级与权限审批，且功能确需浏览整个媒体库；改用 PhotoViewPicker 时照源端设选择范围：源端只选图片就设 MIMEType 为图片类型，单选就设 maxSelectNumber 为 1（不设时图片和视频都可选、最多 50 张）
- [保存媒体到相册或文件：缺写入权限时用 showAssetsCreationDialog，picker 返回的 URI 先 openSync 取 fd](lesson-0ce9fe04eb82e77d219f.lesson.md)
  - 时机：系统能力与媒体功能实现阶段，编写下载到缓存、保存到相册或文件、复制到剪贴板的调用代码时；保存由 SaveButton 安全控件触发、已获临时授权的不在此列
  - 情境：源端用 OkHttp 下载、MediaStore 入库、SAF CreateDocument 存 Downloads、FileProvider URI 复制；目标改用 request.agent、photoAccessHelper、DocumentViewPicker 与 pasteboard，实现者依据参考模板片段或规格映射落码。
  - 例外：保存的是相机会话刚拍摄的照片或录像：走相机系统资产路线（photoAssetAvailable + saveCameraPhoto、AVRecorder AUTO_CREATE_CAMERA_SCENE），不逐张弹授权框，也不用 createAsset 系列；保存由安全控件 SaveButton 的点击触发、在其回调里调 createImageAssetRequest / applyChanges 的：平台已按这次点击临时授权，不需要 WRITE_IMAGEVIDEO，这条写法照留，不改成 showAssetsCreationDialog；工程签名配置里已有受限权限授权、createAsset 能写入的，同样不必换
- [媒体 URI 交给外部查看或分享的 Want：type 取该条媒体的精确 MIME，并附 FLAG_AUTH_READ_URI_PERMISSION](lesson-c78d27d0ebcb9885f3a0.lesson.md)
  - 时机：系统集成实现阶段，把 Android 打开或分享媒体的 Intent（ACTION_VIEW、REVIEW、ACTION_SEND）翻译为 startAbility 的 Want，确定 uri、type、flags 与无媒体分支时
  - 情境：源端用 MediaStore URI 打开最近的照片或视频，不设 MIME、由 URI 决定查看器，无媒体时回落到图库；分享依赖 ACTION_SEND 启动时把 EXTRA_STREAM 迁入 ClipData 并附读授权，源码里看不到显式授权标志。目标的媒体查询结果已能区分照片与视频（photoType、文件名）。
- [带系统确认框的媒体接口（如 deleteAssets）被拒时单列用户取消：按设备实测判别，不把 201 一律报成权限不足](lesson-c2f15aa3af3945ddfa8e.lesson.md)
  - 时机：实现或返修带系统确认框的媒体删除、写入接口的失败提示与测试替身时
  - 情境：目标接口先校验权限再弹系统确认框，Promise 拒绝既可能是权限不足，也可能是用户点了取消；d.ts 只把 201 记为 Permission denied，未记载取消码。源端失败只记日志、不提示；已有测试可能把“拒绝或取消”定为不提示。
- [把任意长度内容保存为图片时不靠单次离屏快照：先查快照尺寸限制，内容可能超过一屏就按视口分段渲染再拼接，并校验输出高度](lesson-e0f3b5b744e6b0518814.lesson.md)
  - 时机：界面实现阶段，为“保存完整长内容为图片”或分享长图选择截图、离屏渲染方案时
  - 情境：源端按内容总高度创建 Bitmap 后整体绘制（如 getBitmapFromView、Canvas.draw），高度随文本无上限增长；目标拟用 componentSnapshot.createFromBuilder 等单次快照，Builder 根组件只定宽、高度随内容撑开。
  - 例外：内容高度有明确上限且不超过一屏时，可以单次快照
- [显示本应用最近拍摄的媒体以自身保存成功的 URI 为准：整库 getAssets 需受限的 READ_IMAGEVIDEO，失败不清空缩略图](lesson-bb7ca42bb395b84d0a77.lesson.md)
  - 时机：规格提取与实现阶段，把 Android MediaStore 最近媒体查询（画廊按钮缩略图、打开最新照片或视频）映射到 photoAccessHelper 时
  - 情境：源端在 scoped storage 下查询 MediaStore 最近媒体，应用天然可见自己写入的媒体；目标为没有 READ_IMAGEVIDEO 授权的普通应用（该权限受限开放），实现者计划用 photoAccessHelper.getAssets 整库查最新项，失败分支清空缩略图。
  - 例外：应用已具备 READ_IMAGEVIDEO 的申请资格并获授权，且功能确需展示其他应用写入的媒体
- [本地文件路径接到 ArkUI Video 前规范成 file:// URI，并分清缓存接口返回的是路径还是播放地址](lesson-2b3d45c1a89dc1ead7e3.lesson.md)
  - 时机：页面转换与跨页接线阶段，把路由参数或缓存/预载接口给出的本地文件接到 Video src 时
  - 情境：源端把缓存文件路径交给第三方播放器 setUrl(path)（其内部把本地文件转成 Uri）；目标用 ArkUI Video；工程缓存单例可能同时提供返回裸沙箱路径和返回 file:// 播放地址的两个方法。
  - 例外：已经带 file:// 前缀的播放地址、网络地址和 $rawfile 资源原样传入，不再补前缀；把沙箱路径转成 URI 时优先用 fileUri.getUriFromPath，Video 文档写明的形式是 file://&lt;bundleName&gt;/&lt;沙箱路径&gt;，手工拼接的结果要和这个形式一致
- [本地音频导入用 AudioViewPicker 并复制进沙箱；photoAccessHelper 只覆盖图片和视频，不作为音频来源](lesson-62ac5e65ac4aa51128bd.lesson.md)
  - 时机：平台能力映射与实现阶段，为 Android MediaStore 本地音频扫描选择 HarmonyOS 读取方式与权限链时；编译修复遇到缺失的媒体类型枚举时
  - 情境：源端申请 READ_EXTERNAL_STORAGE/READ_MEDIA_AUDIO 后查询 MediaStore.Audio 列出本地音频；目标受“不申请图片/视频媒体权限、优先 picker”约束，候选方案涉及 photoAccessHelper(MediaLibraryKit)、READ_AUDIO 与 AudioViewPicker。
  - 例外：换成 AudioViewPicker 后要保留源端一次拿到多首音频的能力：AudioSelectOptions.maxSelectNumber 不设时只能选 1 首，要按需设大（上限 500）；select 返回的 URI 只有临时只读权限、应用退到后台就失效，复制进沙箱要在拿到结果后立即完成，不只保存 URI
- [源端写公共目录并做媒体扫描的产物，目标改落沙箱后每条链路都要写出用户可见的导出步骤](lesson-b59097ee968fe827f70d.lesson.md)
  - 时机：规格提取阶段，把源端下载或导出产物的落点及“沙箱 + picker 导出”替代方案映射到各条业务链时；实现者把公共目录换成沙箱路径时
  - 情境：源端申请 WRITE_EXTERNAL_STORAGE 写公共目录并发 ACTION_MEDIA_SCANNER_SCAN_FILE，使产物在文件管理或媒体库中可见；目标不申请媒体权限，改为下载到应用沙箱；同一功能中可能只有某一条链写了 DocumentViewPicker 导出。
  - 例外：产物是图片或视频、源端媒体扫描的目的是让它出现在相册里时，导出步骤要写进图库：用保存安全控件或授权弹窗（showAssetsCreationDialog）保存，同样不申请媒体写权限；DocumentViewPicker.save 只把文件存到用户选的目录，不能替代进相册这一可见性
- [源端推进后主动预取后续图片时，目标用图片解码真实预取并限定缓存，不以 Image 组件缓存替代或只在差异清单里注销](lesson-cde53c6eab199d1262b2.lesson.md)
  - 时机：ViewModel 或页面逻辑迁移阶段，处理源端图片预加载、缓存预热等性能行为，决定实现、平台替代还是登记缺口时
  - 情境：源端 ViewModel 在加载或每次推进后按规则挑出后续若干项（如跳过已处理、已跳过项和视频）并主动预取（如 Coil imageLoader.enqueue），规格含对应的性能验收项；目标页面只用 Image 组件按需显示当前项，没有独立的预加载服务。
  - 例外：已有批准的决策放弃该性能行为，并在迁移报告或占位登记中留有记录；第 1 步的 createImageSource(uri) 只接受应用沙箱路径：后续项是媒体库 URI 时先用 fileIo 按 URI 打开取得 fd，再用 createImageSource(fd) 解码；是网络地址时先下载进沙箱再解码，不把这类地址直接传给 uri 重载
- [源端靠 OPEN_DOCUMENT_TREE 目录授权找同目录文件时，手机端改为多选同目录文件逐个持久授权，不把单个文件 URI 当目录作用域](lesson-ff714984849efa8762e5.lesson.md)
  - 时机：规格提取与数据层实现阶段，为依赖目录树授权的同目录文件发现（外挂字幕自动匹配、下一个文件）确定鸿蒙授权方案时
  - 情境：安卓用 ACTION_OPEN_DOCUMENT_TREE 取得文件夹持久授权，再在该目录内按文件名匹配字幕、按名称排序找下一个文件；鸿蒙目标设备为手机，DocumentViewPicker 的文件夹选择模式（DocumentSelectMode.FOLDER）在 API 26 之前的手机上不开放（API 23 的 SDK 声明写 selectMode 只支持 2in1 设备；文档写从 API 26.0.0 起手机支持 FOLDER），规格却写了 selectFolder() 或保留“目录选择器打开”的验收。
- [选择器或外部打开交来的带 authority 的 file:// 授权 URI 原样交给 fileIo.openSync 取 fd，不去掉前缀当路径](lesson-90560f641a08ae0e5455.lesson.md)
  - 时机：规格提取阶段把源端媒体源 URI 的建源方式映射为鸿蒙取 fd 或 url 的规则时；实现阶段编写选择器或外部打开 URI 到 fd 的转换时
  - 情境：源端用 ACTION_OPEN_DOCUMENT 或外部 ACTION_VIEW 拿到 content:// URI，原样交给播放器或解码器；目标改用 DocumentViewPicker 或外部 Want，交回的是带 authority 的 file://docs/… 授权 URI；规格样例或参考片段只有安卓式的 file:///sdcard/…，或写着“file:// 即绝对路径”。
