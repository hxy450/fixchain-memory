# 运行会改写源码的自愈脚本后先审阅其改动；异常尺寸、与已有显式尺寸重复或按错误密度换算的追加要回滚

ID：`lesson-bdb97da6a6eb8d68435f` · 版本：2

[本主题](index.md)

## 何时使用

结构收口阶段运行含图标尺寸自愈等会改写 .ets 的检测管线、决定是否接受其结果时；构建或验证阶段读到同一组件出现两组尺寸修饰时

## 适用情境

迁移管线在收口时自动运行图标尺寸自愈（icon-sizing 一类），会直接给 .ets 中的 Image 追加 .width/.height；页面 Image 已在同一行链式写好尺寸（如 '18vp'、'100%'），资源可能是 jpg 启动图标。也包括图标尺寸自愈按“媒体像素 ÷ 源密度”换算由 vector drawable 转来的 SVG，源 drawable 在无密度限定目录时回退到默认密度（如 3x），把图片写成约三分之一大小。

## 原因

自愈脚本读错图片像素时（本例追加值恰为 65535÷3 等异常值的折算，具体解析缺陷未核实），会在已定尺寸后追加上万的宽高；ArkUI 后写生效，组件铺满屏幕，编译与检测计数都不报错。来源中收口者只看 findings 计数和结果文件路径，没打开 icon 结果或 diff 就继续推进；之后构建代理读到这两行也只改了相邻属性。vector 转来的 SVG 尺寸已是 dp，没有密度桶可依；脚本按回退密度相除后直接写回代码，改动不易被察觉。

## 做法

1. 跑完会改写源码的自愈脚本后，先读其改动记录（结果 JSON）或 git diff，再看检测收敛结果；新增尺寸远超屏幕（上万 vp）或与同组件已有显式 width/height 重复时，回滚该处并上报。
2. 图标尺寸自愈只处理缺少尺寸的 Image；同一组件已有显式尺寸的跳过，读不出合法像素尺寸时不写入。
3. 构建或验证中读到同一组件出现两组 width/height 时，按后写生效核对最终尺寸，异常值当场删除或上报。
4. 图标尺寸自愈遇到 vector drawable 转来的 SVG 时不做 ÷density；源 drawable 不在密度限定目录时只报告、不写回。看到自愈结果时，用源 drawable 的 android:width/height 对照一次。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-500cf2e63e19988f0420](../../../store/cases/case-500cf2e63e19988f0420/9293612801894c3521f1d83428ce2acc7939ffafcb36fd85c0f37016074cf1c2.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`9293612801894c3521f1d83428ce2acc7939ffafcb36fd85c0f37016074cf1c2`
- [case-d54a9506e30031090325](../../../store/cases/case-d54a9506e30031090325/07e6a73cb2be0605b6edac7d2dfbffd3c348fe9eafd011acea75e0789ab9c50d.json) · 结论：diagnosis, recommendation:7
  卡片版本：`07e6a73cb2be0605b6edac7d2dfbffd3c348fe9eafd011acea75e0789ab9c50d`
