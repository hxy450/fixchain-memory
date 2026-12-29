# 读取或拷贝用户所选文件时先 fileIo.openSync(uri) 取 fd，不把 URI 当路径

ID：`lesson-b9c90e56f3a1ebad6f3b` · 版本：1

[本主题](index.md)

## 何时使用

数据层实现阶段，把源端对用户所选 URI 的 openInputStream（读全文或拷贝到应用私有文件）翻成 fileIo 调用时

## 适用情境

源端用 GetContent/OpenDocument 取得内容 URI 后读出文本，或拷贝覆盖到数据库、应用目录；目标改用 DocumentViewPicker.select 拿到授权 URI 字符串，手边有 readTextSync、copyFileSync 这类一步到位的接口。

## 原因

readTextSync 的参数是应用沙箱路径，copyFileSync 的 src 只收路径或 fd；选择器交回的是授权 URI，两处形参都是 string，编译不拦，运行时读不到，整类导入失败。

## 做法

1. 先 fileIo.openSync(uri, fileIo.OpenMode.READ_ONLY) 取 fd：整读用 statSync(file.fd).size 加 readSync(file.fd) 读满，再用 util.TextDecoder 解码；拷贝用 fileIo.copyFileSync(file.fd, 沙箱目标路径)；finally 里 closeSync。
2. 来自选择器或外部 Want 的实参只经 openSync 进入，之后一律传 fd；不把 URI 传给 readTextSync，也不作 copyFileSync 的路径型 src。

## 可选检查

- 每种导入格式在设备上经选择器实际选一次文件后再收口；构建通过不能证明读得到。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-35ffb09160c359b09ffd](../../../store/cases/case-35ffb09160c359b09ffd/edc6fb5c3bd4052cfc1dbbe5dfd8be61bcfc67a9bd1063a7b23c691041b3a72f.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`edc6fb5c3bd4052cfc1dbbe5dfd8be61bcfc67a9bd1063a7b23c691041b3a72f`
