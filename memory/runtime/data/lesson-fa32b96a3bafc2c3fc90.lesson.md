# 另存建议名含本地化日期或只剩扩展名时，在写入边界保留源成品名

ID：`lesson-fa32b96a3bafc2c3fc90` · 版本：2

[本主题](index.md)

## 何时使用

源把 DateFormat 的本地化日期或时间拼进文件选择器的建议文件名，目标因为日期可能含分隔符，把日期格式换成固定模板，或把未实测的选择器行为写成降级理由。 源允许清空名称后直接补后缀，MediaStore 会归一 .json 一类 DISPLAY_NAME，而默认 DocumentViewPicker 预填该值后要求输入完整文件名时也适用。

## 适用情境

用于用户另存时的建议文件名。保留调用处的 Locale、时区、日期时间样式、前缀和后缀。 包括源只在写入层处理空基名的导出。

## 例外与边界

- 源明确指定固定机器格式，或业务可见名称和存储文件名本来分离时，分别按原命名契约处理。使用下载模式时按其实际命名通道。
- 源本来拒绝空名，或要保留真正的隐藏文件名时，按实际提供方的源命名合同。

## 原因

日期格式决定用户看到的地区顺序和字形，文件名约束仅作用于可用字符与长度。用固定模板规避分隔符会同时改变两个独立层次。 写入端在普通 MediaStore 插入时会补非隐藏基名，系统保存器按自己的完整文件名规则阻止继续。

## 做法

1. 源空名确认后把仅有后缀的名称交给 MediaStore 时，按第 2 步保留源成品名。源用 DateFormat 日期时间构造建议名时，保留其日期和时间样式、Locale 与时区，DateFormat.getDateTimeInstance(SHORT, SHORT) 未显式指定 Locale 时使用 FORMAT Locale。
2. 把原前缀、日期时间段和后缀合成一个文件名。Android FAT 兼容基线将路径分隔等禁止字符换成下划线，并按原提供方规则处理空名、特殊名和超长名。有确认的目标或提供方限制时在这一层处理。 普通非 FUSE MediaStore 插入且源用 DISPLAY_NAME 由提供方生成路径时，给以句点开头的候选增加前缀 _，例如 .json → _.json。在系统保存适配层做这一步，源允许空名确认的输入框照常确认。
3. Stage 默认另存自 API 9 用 DocumentViewPicker.save 的 DocumentSaveOptions.newFileNames 传建议名。下载模式忽略该参数。确需改用户可见格式时，以相应设备和提供方实际行为作为差异决定的依据。 规格把源媒体写入换成系统保存器时，在同一 AC 写下空基名经源归一后的建议名与落盘验收。

## 可选检查

- 用含斜杠日期、12/24 小时及不同地区数字的文件名检查格式和后缀。
- 以本次实际导出的两个后缀分别留空确认，核写入适配器的建议名有基名并保留后缀，普通有效名称仍交原输入流程。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-7e6984a7fa6d5845737b](../../../store/cases/case-7e6984a7fa6d5845737b/28061d97667de8051e1a704ca4104b16d7db6a03989478ec6a0298430dae5dba.json) · 结论：diagnosis, recommendation:3
  卡片版本：`28061d97667de8051e1a704ca4104b16d7db6a03989478ec6a0298430dae5dba`
- [case-eaf6c7c2bea69214fb5c](../../../store/cases/case-eaf6c7c2bea69214fb5c/38e70cde2e4d2f8bb9d9ef4bcd8a90d94169310e3446d702121419690ea83792.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`38e70cde2e4d2f8bb9d9ef4bcd8a90d94169310e3446d702121419690ea83792`
