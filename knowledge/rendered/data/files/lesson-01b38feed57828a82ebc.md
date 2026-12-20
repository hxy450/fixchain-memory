# 源端 RandomAccessFile("rw") 写入再回写时，fileIo 用 READ_WRITE 打开：CREATE、TRUNC 不给写权限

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1（java.io.RandomAccessFile、java.io.FileOutputStream），另比对 AOSP libcore 的 android-4.4.4_r2 至 android-17.0.0_r2 各版最后发布标签；不涉及平台资源与依赖库。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔原因 / 做法第 1 步〕fileIo.OpenMode（从 '@kit.CoreFileKit' 导入 fileIo，即 @ohos.file.fs 模块，OpenMode 自 API 9 起）的访问方式必须三选一：READ_ONLY = 0o0（只读）、WRITE_ONLY = 0o1（只写）、READ_WRITE = 0o2（读写）；功能选项按位或追加、不写就不加：CREATE = 0o100（文件不存在时创建）、TRUNC = 0o1000（文件存在且以只写或读写方式打开时把长度裁剪为零）、APPEND = 0o2000（后续写追加到文件末尾）、SYNC = 0o4010000（同步 IO 打开）
- 〔原因〕fileIo 的 TRUNC 只在文件存在且以只写或读写方式打开时把长度裁剪为零（openSync 的参数说明写作「文件具有写权限」时）；以 READ_ONLY 打开时再加 TRUNC 会怎样，文档没有说明
- 〔原因 / 做法第 1、2 步〕fileIo.openSync(path: string, mode?: number): File（自 API 9 起）：mode 不传时以只读方式打开（默认 OpenMode.READ_ONLY）；mode 的类型是 number，访问方式与功能选项的任何按位或组合都能通过编译；返回的 File 的 fd 是后续 writeSync、readSync 和交给播放器用的描述符；异步的 fileIo.open(path, mode?) 的 mode 取值和默认值相同
- 〔原因〕fileIo.writeSync(fd: number, buffer: ArrayBuffer | string, options?: WriteOptions): number（自 API 9 起）声明会抛的错误码含 13900008；文档里 13900008 是「异常的文件描述符」，错误信息为 Bad file descriptor，可能原因列了「此文件描述符已关闭」和「读写权限不匹配」两种
- 〔原因〕用 READ_ONLY | CREATE | TRUNC 打开文件得到的描述符写入时失败，设备上报出的错误信息是 Bad file descriptor；类型检查和编译都不报错
- 〔何时使用 / 做法第 1 步〕fileIo.writeSync 的 options（WriteOptions，自 API 11 起）：offset 是期望写入文件的位置、单位字节，不传时从当前位置写；length 是写入长度，默认整个缓冲区；返回实际写入的字节数；要移动描述符的偏移指针可用 fileIo.lseek(fd: number, offset: number, whence?: WhenceType): number（自 API 11 起，whence 不传时从文件开头算）
- 〔适用情境 / 做法第 1 步〕fileIo.createRandomAccessFileSync(file: string | File, mode?: number, options?: RandomAccessFileOptions): RandomAccessFile（自 API 10 起，options 自 API 12 起）的 mode 同样取 OpenMode，只在传沙箱路径时生效，不传时以只读方式创建；RandomAccessFile 的 writeSync(buffer, options?) 里 offset 是相对当前 filePointer 的位置（不传时从 filePointer 写），setFilePointer(filePointer: number) 设置后续读写的起点
- 〔做法第 1 步〕Android 的 RandomAccessFile(file, mode)："r" 按 O_RDONLY 打开；"rw"、"rws"、"rwd" 都按 O_RDWR | O_CREAT 打开、不带 O_TRUNC，已有内容不截断（至少 Android 4.4 起到 17 各版一致）；"rws" 不加 O_SYNC，而是在打开后、每次写和 setLength 后 fsync（同上各版一致）；"rwd" 自 Android 9 起不加 O_DSYNC，而是在打开后、每次写和 setLength 后 fdatasync，Android 8.1 及以前则在打开标志里加 O_SYNC；其他 mode 抛 IllegalArgumentException；setLength(newLength) 用 ftruncate 截断或扩展文件，文件指针大于 newLength 时移到 newLength
- 〔做法第 1 步〕Android 的 FileOutputStream(file) 与 FileOutputStream(file, false) 按 O_WRONLY | O_CREAT | O_TRUNC 打开，FileOutputStream(file, true) 按 O_WRONLY | O_CREAT | O_APPEND 打开；传路径字符串的构造器相同（至少 Android 4.4 起到 17 各版一致）；FileOutputStream(FileDescriptor) 不打开文件，直接用传入的描述符，打开方式取决于这个描述符原来怎么打开
- 〔适用情境 / 做法第 2 步〕AVPlayer（从 '@kit.MediaKit' 导入 media）播放一个独立的本地文件时，url 设为 'fd://' 加描述符，描述符可由 fileIo.open、openSync 得到；媒体连续存在同一文件里时用 fdSrc: AVFileDescriptor { fd, offset?, length? }（offset 默认 0，length 默认从 offset 起的剩余字节）；url、fdSrc 都自 API 9 起、只允许在 idle 状态设置，支持的音频格式含 wav；文档要求描述符交给 AVPlayer 之后不再经这个描述符做其他读写，同一时间经同一描述符读写会让播放器取数据异常
