# 源端经 JNI 调用可移植的 C/C++ 库时先评估同版本库经 N-API 移植，平台 Kit 少字段或只出位图不等于平台无对等

ID：`lesson-0177694efbba32ffe842` · 版本：4

[本主题](index.md)

## 何时使用

规格提取与平台映射阶段，为源应用依赖的 JNI 包装 C/C++ 库（识码、条码编码、编解码等）选择鸿蒙实现，并判定能力差异记为 HARD 还是 HARD-DIV 时；收尾或门禁阶段准备把这类库的占位改判为“无鸿蒙对等”、永久留桩时

## 适用情境

build.gradle 依赖一个 JNI 包装的开源 C/C++ 库（坐标与版本写在构建脚本里，如 zxing-cpp），源端结果模型或导出由它产出：识码的原始字节、码制、纠错级别、版本、掩码、序列与 GTIN，编码的位图之外还有按码元矩阵生成的 SVG 与文本；候选鸿蒙平台 Kit（如 ScanKit 的 detectBarcode、generateBarcode.createBarcode）只返回文本、码制、位置或 PixelMap，而 SDK 带 native 工具链（CMake、N-API 头文件）。 也包括文档渲染引擎（如 MuPDF）：源码树里自带该库的 C 源码与 JNI 构建目录，或库上游另发布了同版本的官方 WebAssembly 构建（如 mupdf.js），规格、台账或收尾说明却写成“无鸿蒙对等”。

## 例外与边界

- 决策台账里有经用户批准、写明受影响字段与页面的范围裁剪

## 原因

平台 Kit 的输出少于源库，不说明平台缺少对等能力：同一 C/C++ 库可以经 N-API 在目标端编译调用，行为与源端一致。把“Kit 字段不全”登记成 HARD-DIV 后，下游按差异把元数据和原始字节写成恒为空，或把码元级导出改成按预览像素逐格转写，结果页、历史与导出文件随之缺数据或尺寸错误。

## 做法

1. 列出源端调用该库得到的全部输出域及其消费者：结果模型字段（原始字节、码制、元数据）、位图、码元矩阵及由矩阵生成的 SVG/文本导出，逐项标出候选 Kit 返回什么；有结果页可见、持久化或导出要用的输出 Kit 不提供时，不以该 Kit 整体替代，只让它替代完全覆盖的那一路（如只需位图的预览）。
2. 按依赖坐标核对同版本上游源码（上游仓库对应 tag）与本机 SDK 的 native 工具链（连同库的构建脚本要求的 C++ 标准：SDK 的 C++ 标准库完全支持 C++11、C++14，C++17、C++20 只支持部分特性，用到不支持的特性会编译失败），评估经 N-API 编译同一库；可行时写成 HARD（实现难、行为等价）的映射行，不写 HARD-DIV。源码树里自带库源码或 JNI 构建目录时直接以它为移植对象。库上游发布了同版本的官方 WebAssembly 构建、且输出只需在页面中呈现时（如文档逐页渲染、取文本与搜索），随包放进 rawfile 由 ArkWeb 离线加载也是行为等价的 HARD 路线，与 N-API 一起列为候选；映射行里写明这条路线的两个前提：ArkWeb 拦截以 file 或 resource 协议打开的本地页面发出的跨域请求，页面和它要取的脚本、wasm 都用自定义的 http 或 https 域名地址加载，在 onInterceptRequest 里按地址返回 rawfile 里的对应文件并设好 MIME 类型（文件放在 resfile 或 filesDir 的子目录时，另可用 file 协议加载，并用 setPathAllowingUniversalAccess 把这些目录列进路径列表放开跨域，列了以后 file 协议只能访问列表里的路径）；用户在系统设置里开启坚盾守护模式时，ArkWeb 禁用 WebAssembly，这条路线在该模式下不可用。
3. 运行边界不允许获取依赖源码、或 N-API 移植确有阻塞时，在规格里写成输入约束造成的缺口，列出受影响的页面、字段与可行的 N-API 路线交用户决定；不写“不承诺原生桥”一类结论，也不按默认策略直接批准为平台差异。收尾或门禁阶段同样如此：不以“无鸿蒙对等”把这类库的占位改成永久留桩。
4. SVG、文本这类导出按未放大的码元矩阵生成，不从放大后的预览 PixelMap 逐像素转写；矩阵的大小、静区和一个字符对应几个码元，照源端包装层的写法和参数，矩阵码与一维码分开写（以 zxing-cpp 的 Android 包装为例）：QR Code、Data Matrix、Aztec 这类矩阵码取符号本身的码元矩阵，SVG 一个码元一格，文本把上下两行码元合成一个半块字符，addQuietZones 取 true（包装的缺省值）时四周各加 1 个码元的静区；Code 128 这类一维码由 zint 出图，横向一个码元一列，纵向按条高出多行（包装没设条高，Code 128 为 50 行），SVG 因此有条高那么多行、每行每个深色码元一格，文本每两行合成一行、每列只出 █ 或空格（Code 128 共 25 行），addQuietZones 取 true 时左右加码制规定的静区（Code 128 各 10 个码元）、上下不加。

来源支持：3 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-553196c98b85ba038953](../../../store/cases/case-553196c98b85ba038953/6eba622eafd8a9dc65e63285e9e7d079346fc11211098dbff2e136dc79841c46.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`6eba622eafd8a9dc65e63285e9e7d079346fc11211098dbff2e136dc79841c46`
- [case-7bf95a873445dec38673](../../../store/cases/case-7bf95a873445dec38673/156a4063dcd88cfdd1abc9f4d95bcbc2ff3ee7f2299341ce9a2f768d2e3386b6.json) · 结论：diagnosis, recommendation:4
  卡片版本：`156a4063dcd88cfdd1abc9f4d95bcbc2ff3ee7f2299341ce9a2f768d2e3386b6`
- [case-f636dab0ae21cd5486eb](../../../store/cases/case-f636dab0ae21cd5486eb/f5bbac4d93981f5780069879831f2cdbaeb4dd77ab9f22e9251abf551b123cef.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f5bbac4d93981f5780069879831f2cdbaeb4dd77ab9f22e9251abf551b123cef`
