# 读取或拷贝用户所选文件时先 fileIo.openSync(uri) 取 fd，不把 URI 当路径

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 不涉及。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因〕fileIo.readTextSync(filePath: string, options?): string 的 filePath 是文件的应用沙箱路径（不是 URI），encoding 只支持 utf-8
- 〔原因〕fileIo.copyFileSync(src: string | number, dest: string | number, mode?: number): void 的 src、dest 只收文件路径或已打开的 fd；mode 只支持默认的 0（完全覆盖目标文件，多余部分裁掉）
- 〔原因〕对 DocumentViewPicker 选择返回的 URI 直接调 fileIo.readTextSync(uri)：编译通过，设备上导入读取失败
- 〔做法第 1 步〕fileIo.openSync(path: string, mode?: number): File 的 path 可以是应用沙箱路径或 URI，mode 默认 OpenMode.READ_ONLY；fileIo 从 @kit.CoreFileKit 导入
- 〔做法第 1 步〕选择器返回的 URI 经 openSync 取 fd 后读文本，以及 fileIo.copyFileSync(fd, 沙箱路径) 把所选文件拷进应用目录，在设备上可行
- 〔做法第 1 步〕fileIo.readSync(fd, buffer: ArrayBuffer, options?): number 返回实际读到的字节数，缓冲区长度只是上限；不传 offset 时从文件当前读写位置读
- 〔做法第 1 步〕fileIo.statSync(file) 接受沙箱路径或已打开的 fd，返回的 Stat.size 是文件大小；直接传 URI 从 API 22 起才支持
- 〔做法第 1 步〕util.TextDecoder.create('utf-8', { ignoreBOM }).decodeToString(Uint8Array)（decodeToString 自 API 12 起）：ignoreBOM 默认 false，此时解码结果保留开头的 BOM 字符；设为 true 才去掉
- 〔适用情境〕DocumentViewPicker.select 返回的 URI 只带临时授权（文档写明退出应用后台后失效）；之后还要访问的须另做持久化授权
