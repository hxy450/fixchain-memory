# ZIP 条目名要带目录前缀时，不把该目录直接作为 zlib compressFiles 的输入：实测只写入目录内容

ID：`lesson-050ecfa8cb1de5e66863` · 版本：2

[本主题](index.md)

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

## 来源（按需复核）

- [case-4eec58381f0e46759dc7](../../../store/cases/case-4eec58381f0e46759dc7/8463453d7c983d88ae6009be0293bb4d3f78e0c4878671453d7bf9063c1d5bc2.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`8463453d7c983d88ae6009be0293bb4d3f78e0c4878671453d7bf9063c1d5bc2`
