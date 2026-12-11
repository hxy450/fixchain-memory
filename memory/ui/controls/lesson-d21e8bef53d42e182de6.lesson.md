# 源 M3 进度重载省略 progress 时，用同形逐帧指示器保留不定进度与叠放

ID：`lesson-d21e8bef53d42e182de6` · 版本：1

[本主题](index.md)

## 何时使用

源 LinearProgressIndicator() 或 CircularProgressIndicator() 没有 progress 参数，或封装把它画在正文上。目标为常量 Progress、扫光半条、固定圆点 LoadingProgress，或把叠放条放到 Column 里推挤内容。

## 适用情境

用于与源外观及动作等价的共享进度件，按真实重载、外盒、着色与同页现有内容选择绘制。

## 例外与边界

- 源有实际 progress 时继续用定值路径，使用目标内置件的外观和取值等效时可保留。源原本占布局高度、显式色或尺寸时分别照源保留。

## 原因

不定模式由时间推进多段或弧线的几何。固定数值或不同的系统动效会给出错误的进度信息，叠放迁成普通列还能使正文跳位。

## 做法

1. 查看实际调用及封装，区分传 progress 的定值、未传的线性不定和未传的环形不定。目标常量、扫光或圆点外观与源不符时，改接同形共享件。
2. 用 Canvas 绘制源有效线性双段或环形扫弧，按源版本的时基和相位、实际线宽、段间距、帽端与 track/indicator 颜色取样。M3 1.4.0 未覆盖的线性和环形时间参数见参考，颜色读取源主题对应浅深色角色，环形不定的默认轨道为透明。
3. 源为 overlay 或 zIndex 高于正文时，将共享件按源锚点叠在 Stack 正文上方且保持正文布局，行内加载按源的实际内容盒和调用处的描边与直径。
4. API 11 起可从 @kit.ArkGraphics2D 导入 displaySync 并调用 create()，附着并可见且在加载时订阅 frame 并启动，用帧时间求同一相位。隐藏、结束和卸载时停止并移除同一订阅。

## 可选检查

- 自己写脚本找本次不定进度槽里的常量 Progress、LoadingProgress 与还在正文布局内的旧重载，只查不等效的命中。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-f0512caa793e1ad8016c](../../../store/cases/case-f0512caa793e1ad8016c/79d02279686f94bcea5a9985313b86d9688fe54b12a0ac5d08a82d3464ddb832.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:5
  卡片版本：`79d02279686f94bcea5a9985313b86d9688fe54b12a0ac5d08a82d3464ddb832`
