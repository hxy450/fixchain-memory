# ZIP 条目名要带目录前缀时，不把该目录直接作为 zlib compressFiles 的输入：实测只写入目录内容

## 何时使用

实现阶段用 @ohos.zlib compressFiles 打包、决定传哪些目录或文件作为输入时；复核导出 ZIP 条目名时

## 适用情境

源端 ZIP 条目带固定目录前缀（ZipUtils.zip 传入目录，或 ZipOutputStream 写“目录/文件名”条目），读取方按前缀识别（备份恢复校验、两端互导、按文件夹查看的导出包）；目标先在暂存区摆好同样目录，准备把这些子目录直接打包。

## 原因

compressFiles 对目录输入默认只写其内容、不写目录名（模拟器实测；OpenHarmony 文档的 zlib.Options.keepTopLevelFolder 默认 false，设为 true 才保留顶层文件夹；该字段起始版本是 26.0.0，API 23 的 SDK 声明里没有它，编译用的 SDK 没有该字段时按下面的做法摆暂存区）；包能生成、界面提示成功，两端恢复时却判为无效备份。

## 做法

1. 暂存区按“输入根/要保留的目录/文件”摆放，把输入根传进去；本应位于包根的单个文件放在某个输入根下或单独传入。
2. 从源端的校验正则和 ZipEntry 字面量列出读取方要匹配的条目名；写出后读回 ZIP 中央目录按与恢复端相同的检查核对，通不过向用户报失败、不交出文件。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕OpenHarmony 文档的 zlib.Options 有 keepTopLevelFolder?: boolean：压缩文件夹时是否在压缩包中保留顶层文件夹，默认 false（不保留）；起始版本 26.0.0、仅 Stage 模型，超出 API 23 的 SDK（其 Options 声明里没有这个字段）。
- 〔做法第 1 步〕compressFiles(inFiles: Array<string>, outFile: string, options: zlib.Options): Promise<void> 自 API 12 起，从 '@kit.BasicServicesKit' 导入 zlib；inFiles 的元素可以是文件夹路径或文件路径，路径须为沙箱路径；错误码 401（参数错）、900001（输入无效）、900002（输出无效）；并发的多个压缩任务不能用同一个 outFile。
- 〔做法第 1 步〕传给 compressFiles 的文件夹不可为空，否则之后用 decompressFile 解压该包会报错。
- 〔原因 / 做法第 1 步〕compressFiles 的输入是目录且没有保留顶层文件夹时（模拟器实测），ZIP 条目名从该目录的下一层起算：目录里的文件直接成为根条目，子目录名作为条目前缀保留，输入目录自身的名字不出现在条目名里。
- 〔做法第 1、2 步〕API 23 的 @ohos.zlib 声明里，Options 只有 level、memLevel、strategy、parallel（API 18 起）、pathSeparatorStrategy（API 21 起，文档说明用于解压时处理分隔符）五个字段，没有指定条目名的参数；模块里也没有列举 ZIP 条目名的函数。
- 〔做法第 2 步〕decompressFile(inFile: string, outFile: string, options?: zlib.Options): Promise<void> 整包解压：inFile 后缀须为 .zip，outFile 须是已存在的文件夹，同名文件直接覆盖；包内条目名含 "../" 时返回 900003。
- 〔做法第 2 步〕fileIo.listFileSync(path: string, options?: ListFileOptions): string[]（从 '@kit.CoreFileKit' 导入 fileIo）默认只返回当前目录下的文件名和目录名；options.recursion 为 true（自 API 11 起）时返回目录下所有文件的相对路径，相对路径以 "/" 开头。
- 〔做法第 2 步〕ZIP 中央目录的布局（java.util.zip 用的常量）：结尾记录签名 0x06054b50、定长 22 字节（后面可跟注释），其偏移 10 处是条目总数（2 字节）、偏移 16 处是中央目录起始偏移（4 字节）；每条中央目录项签名 0x02014b50、定长 46 字节，偏移 28、30、32 处依次是文件名、扩展段、注释的长度（各 2 字节），文件名紧跟在定长部分之后；多字节整数为小端序。条目数达到 65535，或中央目录的长度、起始偏移达到 0xFFFFFFFF 时还写 ZIP64 结尾记录与定位记录，上述定长结尾记录里超限的字段是占位值 0xFFFF 或 0xFFFFFFFF，真值在 ZIP64 结尾记录里。
