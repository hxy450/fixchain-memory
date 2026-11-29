# 源端经 JNI 调用可移植的 C/C++ 库时先评估同版本库经 N-API 移植，平台 Kit 少字段或只出位图不等于平台无对等

## 何时使用

规格提取与平台映射阶段，为源应用依赖的 JNI 包装 C/C++ 库（识码、条码编码、编解码等）选择鸿蒙实现，并判定能力差异记为 HARD 还是 HARD-DIV 时

## 适用情境

build.gradle 依赖一个 JNI 包装的开源 C/C++ 库（坐标与版本写在构建脚本里，如 zxing-cpp），源端结果模型或导出由它产出：识码的原始字节、码制、纠错级别、版本、掩码、序列与 GTIN，编码的位图之外还有按码元矩阵生成的 SVG 与文本；候选鸿蒙平台 Kit（如 ScanKit 的 detectBarcode、generateBarcode.createBarcode）只返回文本、码制、位置或 PixelMap，而 SDK 带 native 工具链（CMake、N-API 头文件）。

## 例外与边界

- 决策台账里有经用户批准、写明受影响字段与页面的范围裁剪

## 原因

平台 Kit 的输出少于源库，不说明平台缺少对等能力：同一 C/C++ 库可以经 N-API 在目标端编译调用，行为与源端一致。把“Kit 字段不全”登记成 HARD-DIV 后，下游按差异把元数据和原始字节写成恒为空，或把码元级导出改成按预览像素逐格转写，结果页、历史与导出文件随之缺数据或尺寸错误。

## 做法

1. 列出源端调用该库得到的全部输出域及其消费者：结果模型字段（原始字节、码制、元数据）、位图、码元矩阵及由矩阵生成的 SVG/文本导出，逐项标出候选 Kit 返回什么；有结果页可见、持久化或导出要用的输出 Kit 不提供时，不以该 Kit 整体替代，只让它替代完全覆盖的那一路（如只需位图的预览）。
2. 按依赖坐标核对同版本上游源码（上游仓库对应 tag）与本机 SDK 的 native 工具链（连同库的构建脚本要求的 C++ 标准：SDK 的 C++ 标准库完全支持 C++11、C++14，C++17、C++20 只支持部分特性，用到不支持的特性会编译失败），评估经 N-API 编译同一库；可行时写成 HARD（实现难、行为等价）的映射行，不写 HARD-DIV。
3. 运行边界不允许获取依赖源码、或 N-API 移植确有阻塞时，在规格里写成输入约束造成的缺口，列出受影响的页面、字段与可行的 N-API 路线交用户决定；不写“不承诺原生桥”一类结论，也不按默认策略直接批准为平台差异。
4. SVG、文本这类导出按未放大的码元矩阵生成，不从放大后的预览 PixelMap 逐像素转写；矩阵的大小、静区和一个字符对应几个码元，照源端包装层的写法和参数，矩阵码与一维码分开写（以 zxing-cpp 的 Android 包装为例）：QR Code、Data Matrix、Aztec 这类矩阵码取符号本身的码元矩阵，SVG 一个码元一格，文本把上下两行码元合成一个半块字符，addQuietZones 取 true（包装的缺省值）时四周各加 1 个码元的静区；Code 128 这类一维码由 zint 出图，横向一个码元一列，纵向按条高出多行（包装没设条高，Code 128 为 50 行），SVG 因此有条高那么多行、每行每个深色码元一格，文本每两行合成一行、每列只出 █ 或空格（Code 128 共 25 行），addQuietZones 取 true 时左右加码制规定的静区（Code 128 各 10 个码元）、上下不加。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-11-28（提交 3ff2f720）；安卓 未用安卓平台资源和框架源码；依赖库 com.github.markusfisch:zxing-cpp v3.1.1.3（取该库仓库 v3.1.1.3 标签的源码：wrappers/aar 下的 ZxingCpp.kt、ZxingCpp.cpp、CMakeLists.txt 与 jitpack.yml，core/src 下的 BitMatrix.cpp、WriteBarcode.cpp、CreateBarcode.cpp、Barcode.cpp、BarcodeData.h、BarcodeFormat.h，core/CMakeLists.txt、仓库根目录的 README、wrappers/android/zxingcpp/build.gradle.kts；该标签引用的 zint 子模块 2.16.0 的 backend/output.c、library.c、pdf417.c）。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕com.github.markusfisch:zxing-cpp v3.1.1.3 的 Android 包装（de.markusfisch.android.zxingcpp.ZxingCpp）里，识码函数 readBitmap、readByteArray、readYBuffer 返回 List<Result>?：识到码时是结果列表，一个码也没识到时返回 null（不是空列表），原生层出错时抛 RuntimeException；Result 的字段是 format（BarcodeFormat）、contentType、text、position（四个角点和 orientation）、orientation、rawBytes（ByteArray）、ecLevel、symbologyIdentifier、sequenceSize、sequenceIndex、sequenceId、readerInit、dataMask、lineCount、version、symbol（码元矩阵 BitMatrix，Kotlin 里声明为可空，原生层对每个结果都填一个）、gtin（GTIN：country、addOn、price、issueNumber；查不到国家码或解析出错时为 null）、error（没有错误时为 null）
- 〔适用情境 / 做法第 1、4 步〕同一包装的编码函数都先在原生层生成矩阵：encodeAsSvg(content, format, addQuietZones = true, ecLevel = -1) 与 encodeAsText(content, format, addQuietZones = true, ecLevel = -1, inverted = false) 以 width = height = 0 调 encode。原生层按码制分两路：库里归 AllMatrix 的码制（QR Code、Data Matrix、Aztec、PDF417 等）取符号本身的码元矩阵，QR Code、Data Matrix、Aztec 一个码元一格（PDF417 的一行码元占 3 行，是包装没设行高时 zint 取的 3X），addQuietZones 为 true 时四周各加 1 个码元的静区、为 false 时不加；归 AllLinear 的一维码制由 zint 出图，横向一个码元一格、纵向按条高出多行（包装没设条高，Code 128 取 zint 的默认 50 行），addQuietZones 为 true 时加 zint 按码制规定的静区（如 Code 128 左右各 10 个码元、上下不加）；两路在 width、height 为 0 时都按出图尺寸、不放大。encodeAsBitmap(content, format, width = 0, height = 0, addQuietZones = true, ecLevel = -1, setColor, unsetColor) 只按整数倍放大、不缩小：矩阵类码制按 width、height 取能放下的最大整数倍，位图边长为（码元数 + 2 × 静区）× 倍数，可小于请求值（如 21 码元的二维码加静区共 23，请求 512 时得 506），请求值小于码元数加静区时按 1 倍出图；一维码制只在 width、height 都不小于出图尺寸时按两向商的较小者取整放大，否则按出图尺寸。内容不能按该码制编码时这几个函数抛 RuntimeException
- 〔做法第 4 步〕同一包装里 BitMatrix.toSvg() 对每个深色码元写一段 path「M x,y h1 v<moduleHeight> h-1 z」，svg 的 width、height、viewBox 等于矩阵宽和矩阵高 × moduleHeight（矩阵只有 1 行时 moduleHeight 为矩阵宽整除 2，否则为 1）；toSvg、toText 自己不加静区，静区在生成矩阵时已经加进去：经 encodeAsSvg 生成、调用方没设 addQuietZones（取 true）时，21 码元的二维码 SVG 的 viewBox 是 23 × 23，对识码结果的 Result.symbol 直接调用时按那个矩阵本身的大小。BitMatrix.toText(inverted = false) 对多行矩阵把上下两行码元合成一个字符（未反相时上浅下浅、上深下浅、上浅下深、上深下深依次取空格、▀、▄、█，反相时依次取 █、▄、▀、空格），一行文本对应两行码元，行数为码元行数的一半向上取整，每行以换行结尾；矩阵只有 1 行时一个码元一个字符（未反相时浅为空格、深为 █，反相时对调）
- 〔做法第 2、3 步〕com.github.markusfisch:zxing-cpp v3.1.1.3 的源码在该库仓库的同名标签下：core/ 是 C++ 核心，wrappers/aar 是这个坐标的 Android 包装（jitpack.yml 从 wrappers/aar 构建发布），同一标签的 wrappers/ 下另有 android、c、python、wasm、ios、rust 等包装目录，其中 wrappers/android 是上游自带的另一个 Android 包装（Gradle group 为 io.github.zxing-cpp），不是这个坐标发布的那一份；Android 包装的 CMakeLists.txt 设 CMAKE_CXX_STANDARD 20（注释写 zxing-cpp 至少要 C++20）、打开 ZXING_WRITERS，把 core/ 作为子目录编进共享库 zxingcpp_android，并链接 ZXing::ZXing 与安卓的 jnigraphics；core/ 自己的 CMakeLists.txt 在外层没设 CMAKE_CXX_STANDARD 时也取 C++20，库的 README 写核心用 C++20 编写、公共 API 兼容 C++17；JNI 胶水代码在 ZxingCpp.cpp
- 〔适用情境 / 做法第 1 步〕ScanKit 的图片识码（import { detectBarcode, scanBarcode } from '@kit.ScanKit'）：detectBarcode.decode(inputImage: InputImage, options?: scanBarcode.ScanOptions): Promise<Array<scanBarcode.ScanResult>>，另有 decode(inputImage, options, callback) 与 decode(inputImage, callback) 两个回调重载，都自 4.1.0(11)，InputImage 只有 uri: string 一个字段，按图片 URI 识码；detectBarcode.decodeImage(image: ByteImage, options?: scanBarcode.ScanOptions): Promise<DetectResult> 自 5.0.0(12)，ByteImage 为 byteBuffer: ArrayBuffer、width、height、format（ImageFormat 只有 NV21 = 0），DetectResult 为 scanResults: Array<scanBarcode.ScanResult> 与 zoomValue；两者都列错误码 401 与 1000500001（内部错误）
- 〔适用情境 / 做法第 1 步〕ScanKit 各识码入口（scanBarcode.startScanForResult、customScan.start、detectBarcode.decode / decodeImage）给出的都是 scanBarcode.ScanResult，它只有这些字段：scanType（scanCore.ScanType，码制）、originalValue（string，码值文本）、scanCodeRect?（码的矩形位置，4.1.0(11) 起）、cornerPoints?（四个角点，5.0.0(12) 起）、isGS1?（是否为 GS1 数据，6.0.2(22) 起）、source?（结果来源，6.0.2(22) 起）；没有原始字节、纠错级别、版本、掩码、结构化追加序列、GTIN 拆分字段和码元矩阵
- 〔适用情境 / 做法第 1 步〕ScanKit 码图生成 generateBarcode.createBarcode 只输出位图：createBarcode(content: string, options: CreateOptions): Promise<image.PixelMap> 与回调重载 createBarcode(content: string, options: CreateOptions, callback: AsyncCallback<image.PixelMap>): void 自 4.1.0(11)，createBarcode(content: ArrayBuffer, options: CreateOptions): Promise<image.PixelMap> 自 5.0.0(12)；CreateOptions 为 scanType、width、height、backgroundColor?、pixelMapColor?、margin?、level?（ErrorCorrectionLevel：LEVEL_L = 0、LEVEL_M = 1、LEVEL_Q = 2、LEVEL_H = 3）；声明里没有返回码元矩阵、SVG 或文本的生成接口；错误码 401 与 1000500001
- 〔适用情境 / 做法第 2 步〕鸿蒙 SDK 自带 native 开发包：build/cmake/ohos.toolchain.cmake 是 CMake 工具链文件（编译时用 CMAKE_TOOLCHAIN_FILE 指向它，它给出编译器架构、C++ 库链接方式等默认值），build-tools 下是 CMake（SDK 6.1.0.105 里是 3.28.2），llvm 下是编译器（同一 SDK 里是 clang 15.0.4），sysroot/usr/include/napi 下有 Node-API 头文件 native_api.h；文档把「需要复用已有 C 或 C++ 库」列为 NDK 的适用场景
- 〔做法第 2 步〕鸿蒙应用的 native 库用 llvm 的 libc++ 作 C++ 标准库：C++11、C++14 完全支持，C++17、C++20 只支持部分特性，把工程设成 C++17 或 C++20 而用到不支持的特性会编译失败；OpenHarmony 4.0 到 6.0 的 libc++ 是 clang/llvm 15.0.4 版本；ohos.toolchain.cmake 的 OHOS_STL 设 c++_shared 时动态链接随应用发布的 libc++_shared.so，设 c++_static 时静态链接 libc++_static.a；一个应用包里的多个动态库要用同一大版本的 clang 编译、依赖同版本的 libc++_shared；Native API 接口只能是 C 接口
- 〔原因〕OpenHarmony Node-API 基于 Node.js 18.x LTS 的 Node-API 规范扩展，提供 ArkTS/JS 与 C/C++ 模块之间的交互：ArkTS 侧 import 一个 native 模块时，引擎加载模块对应的 so 及其依赖，首次加载时注册模块、把方法和属性挂到 exports 对象上，之后 ArkTS 调这些方法就调到对应的 C/C++ 函数；文档把「需要依赖使用现有的 C/C++ 库」列为它的使用场景
- 〔原因 / 做法第 2 步〕与安卓端同版本（v3.1.1.3）的 zxing-cpp C++ 核心能用鸿蒙 SDK 的 native 工具链编译成 N-API 模块并在设备上运行：对同一张 QR 图片，设备上用它解出的码制、纠错级别、版本、掩模与安卓端相同（卡里那张图为 QR Code、纠错 L、版本 2、掩模 4），后三项 ScanKit 的识码结果里没有；同一模块的编码在设备上也能运行
