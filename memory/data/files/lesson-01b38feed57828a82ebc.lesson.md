# 源端 RandomAccessFile("rw") 写入再回写时，fileIo 用 READ_WRITE 打开：CREATE、TRUNC 不给写权限

ID：`lesson-01b38feed57828a82ebc` · 版本：2

[本主题](index.md)

## 何时使用

服务实现阶段，把 Java RandomAccessFile 或其他对同一文件既写又定位回写的句柄（写占位头、追加数据、seek 回写头字段，如流式写 WAV）翻译成 fileIo.openSync 的打开标志时

## 适用情境

源端 RandomAccessFile(file, "rw") 打开后 setLength(0) 截断，写占位头（WAV 为 44 字节），用同一句柄追加 PCM，结束时回写头字段；目标同一功能里另有读取或播放端用只读 fd 打开已落盘的文件（如交给 AVPlayer），写入端的打开模式可能照抄成 READ_ONLY | CREATE | TRUNC。

## 原因

fileIo.OpenMode 的访问方式只由 READ_ONLY（值 0o0）、WRITE_ONLY、READ_WRITE 三者之一决定，CREATE、TRUNC 只管创建和截断；READ_ONLY 与它们按位或得到的仍是只读描述符，首次 writeSync 即抛 13900008（Bad file descriptor），后续追加与回写都不会发生，编译不报错。

## 做法

1. 写入端按源端打开方式选访问位：源端 "rw"（同一句柄既写又读或 seek 回写）用 OpenMode.READ_WRITE | OpenMode.CREATE；源端显式 setLength(0) 截断时再加 OpenMode.TRUNC（安卓 RandomAccessFile 的 "rw" 按 O_RDWR | O_CREAT 打开，本身不截断）；源端只写不读的用 WRITE_ONLY，并照源端的打开方式补功能位：源端是按路径或 File 构造的 FileOutputStream 时，它按 O_WRONLY | O_CREAT 打开并截断已有内容（append 为 true 时改为追加到末尾），目标对应写 WRITE_ONLY | CREATE | TRUNC（追加时写 WRITE_ONLY | CREATE | APPEND）；源端是用已有 FileDescriptor 构造的 FileOutputStream 时，它不自己打开文件，功能位照这个描述符原来的打开方式定。
2. 同一文件的读取或播放端另开只读描述符，两端的打开模式分开写，不把读取端的 READ_ONLY 复制到写入端。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-6ed2aa30282d69cc543c](../../../store/cases/case-6ed2aa30282d69cc543c/831cd81ae1a936f29d5e427f515ca38a2cb0a3d04e8197bb95f6b2a9af0a103a.json) · 结论：diagnosis, recommendation:1
  卡片版本：`831cd81ae1a936f29d5e427f515ca38a2cb0a3d04e8197bb95f6b2a9af0a103a`
