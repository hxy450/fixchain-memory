# 追加主题颜色资源时同一次写深色限定目录的同名键，已存在的资源文件只追加不覆盖

ID：`lesson-1e972af4bc7e27b23d9c` · 版本：4

[本主题](index.md)

## 何时使用

页面转换或资源阶段，为主题色追加颜色资源键时（源端有按深浅色选用的两套调色板时）

## 适用情境

源主题有 Light/Dark 两套调色板，并按系统深浅色选用（如 Compose 用 isSystemInDarkTheme() 选调色板）；目标颜色资源分 base 与 dark 限定目录，多个任务会分别追加，部分文件由模板预置。dark 目录里的值按应用当前的颜色模式选取：应用没调 setColorMode 时跟随系统，调了则以设定为准；源端只有一套调色板或固定一种外观的，不在这条范围内，不为它补 dark 值。

## 原因

只追加 base 键时深色下回落到浅色值；用整体写入覆盖已存在的资源文件，会删掉他人或模板写入的键（如启动窗背景色）。把深色值推给“后续任务”而无人承接时，这些键一直没有深色值。

## 做法

1. 为主题色追加 base 键时，同一次按源深色调色板写 dark 同名键。
2. 写前列出目标目录，文件已存在就先读再只追加，不用整体写入覆盖。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-2c6857febfce92e5d5bc](../../../store/cases/case-2c6857febfce92e5d5bc/dde122d83b9e6c31f8934e710032439a702980bca59f13a8bbbeb33129db2f60.json) · 结论：diagnosis, recommendation:5
  卡片版本：`dde122d83b9e6c31f8934e710032439a702980bca59f13a8bbbeb33129db2f60`
- [case-d76b14d315353cca21b9](../../../store/cases/case-d76b14d315353cca21b9/da9e1534126a013adf9226961e8b6d7f5159887b9187e3209a6c8b821a155cf7.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`da9e1534126a013adf9226961e8b6d7f5159887b9187e3209a6c8b821a155cf7`
