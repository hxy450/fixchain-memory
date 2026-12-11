# Kotlin object 或 Java 静态工具迁成 ArkTS 顶层函数时，按目标模块真实导出调用

ID：`lesson-d48c046328dc7ea190fa` · 版本：1

[本主题](index.md)

## 何时使用

源调用是 Tool.method，目标文件改成多个 export function，调用处仍写 import { Tool } 或按旧限定名访问；模块导入报 has no exported member 时也适用。

## 适用情境

用于 ArkTS 跨文件接线，特别是源工具更换了导出形态、通过中转模块导出或同一补丁同时改工具和调用点。

## 例外与边界

- 文法和目标工程版本允许，且模块已经真实导出调用所需的 class、对象或命名空间并提供相同成员时，沿用已有调用。

## 原因

具名导入按模块的导出名解析，文件名与旧 Kotlin object 名不会生成绑定；编译会报找不到成员，调用链也无法交付。

## 做法

1. 打开调用的真实模块及中转导出，先把目标导出分清。看见顶层 export function foo 而调用仍写 import { Tool } 与 Tool.foo 时，改为 import { foo } 并直接调用 foo，对同用的其他函数做对应替换。
2. 确需保留来源前缀且是已导出的顶层函数时，用 import * as Tool 再调用 Tool.foo；目标已显式导出 class 或对象时按其实际的具名或默认导出导入。模块中转须显式转发需要的绑定；默认导出从 import Tool 取。
3. 对本次变更的入口与调用写脚本批量比对 import 和实际导出，只看缺名的项。合入时由负责构建的任务用正常编译入口确认。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-104a365629bd48069967](../../../store/cases/case-104a365629bd48069967/a1627b0c872858a162cd2b9e32351195aee56ffb8e1323502a880ad30919b798.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`a1627b0c872858a162cd2b9e32351195aee56ffb8e1323502a880ad30919b798`
