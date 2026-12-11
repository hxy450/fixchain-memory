# 源 Brush、渐变 shape 或滚动两端 FadeClip 迁为线性渐变时，定向量、停点和透明端色

ID：`lesson-07e0d1b528ca51acb37c` · 版本：4

[本主题](index.md)

## 何时使用

源背景、描边或叠层用 Brush 渐变，或目标把已正确的渐变裸值改为资源。目标压成纯色、以近名键代换停点，或把由端点决定的斜线、周期和位移误写为固定方向、完整宽度或旋转。 源 ImageView 对线性 shape 用 app:tint（默认 SRC_IN）按主题着色，目标 SVG 用 url(#…) 渐变又用 Image.fillColor 当 tint、深色留下浅带时也适用。 源滚动内容在边缘淡出并露出底色，而目标用叠在内容上的 linearGradient，出现横竖轴互换或末端使用透明黑形成灰带时也适用。

## 适用情境

用于 Compose 线性刷映射到 ArkUI `linearGradient`。整宽、整高的渐变可直接用方向，另设端点或平铺时按实际绘制区域计算。 源为线性 shape 时同时解出 drawable 的 alpha 与有效 tint mode。 FadeClip 的叠层分支适用于底下为当前主题的均匀不透明色并且遮罩从外边向内容内侧变透明。

## 例外与边界

- 源确为实色时保留实色。源已指定固定角度或每帧确实改变端点向量方向时按实际值更新。已有等效轴、色序、透明底、周期和相位时沿用。
- 源用其他混合模式、描边或复杂分层时按原合成规则。本 tint 分支限于线性 shape 上的单色 SRC_IN。
- 底色为图案、不均匀色或半透明层时，单色叠层无法等效露出底下实际像素，保留真实内容 alpha 遮罩。源显式带色渐隐时保持源覆盖色及其停点。

## 原因

刷子的颜色、停点和端点是独立输入。按资源名猜值会变色，纯色会丢失色带，错配向量、周期或位移会改变矩形的渐变和滚动视差。 叠层起点应在外边，终点向内容内侧变透明。该 ArkUI 渐变插值有 RGB 渐变过渡，透明黑与有色底插值时会产生灰带。

## 做法

1. 先区分给源对象着色的 Brush、有效 tint 的线性 shape 与只让内容在边缘淡出的 FadeClip。纯边缘叠层让首色在外边、同色零 alpha 的终点在内边，按第 8 步设定。Brush 展开各模式的有序颜色和显式停点，至少两色且未设停点时从 0 到 1 等分。整宽左到右的 horizontalGradient 用 `GradientDirection.Right`，整高上到下的 verticalGradient 用 `GradientDirection.Bottom`，用 direction 时省略 angle。
2. 逐个按实际 ARGB 匹配 `color.json` 的 `$r('app.color.…')`，各模式存对应同名值，源同值可共用，缺同值项则补齐或按工程约定报告。源 Surface 为透明时让目标底色也透明，渐变画在其上。
3. Brush.linearGradient 省略端点时，若目标用固定对角方向，按实测宽 w、高 h 写 `angle = 90 + atan2(h, w) × 180/π` 并以 onAreaChange 更新，正方形取 135°。显式端点按实际向量和长度换算。
4. 源给起终点时，先把像素端点换为逻辑长度，取差向量的轴长 `d = hypot(dx, dy)`，角度为 `90 + atan2(dy, dx) × 180/π`。把渐变段放在源起点对应的位置。
5. Mirror 先在 t = 0、1 补全端色，再沿末端倒序接回首色，面板轴线长 L 时用 `dt/L` 和 `d(2−t)/L`，两段共末色，周期 `P = 2d`。Repeated 用 `P = d`、停点乘 `d/L`，两种平铺均设 `repeating: true` 并让 L 大于 P，Clamp 或无平铺则按端点放置渐变段并延展边色。
6. 源平移两端同一向量时，让比显示区在平移方向多覆盖一个周期的渐变面板按源方向、速度和往复节奏平移，相位按 P 取非负余数。由外层裁切到显示区，角度保持原值。
7. 源单色主题 tint 以 SRC_IN 覆盖线性 shape 时，在同实绘盒用容器 linearGradient，沿原方向与停点，把 tint 的 RGB 和源停点 alpha 乘 tint alpha 得的颜色逐点写入同名深浅资源。原端点全透明时给同色 RGB 的零 alpha 变体，目标直接绘制这一渐变。
8. FadeClip 用均匀不透明底色叠层时，在当前深浅主题取实际底色，外边停点用该 ARGB 色、内边停点用同 RGB 的 `#00RRGGBB`，换主题一起重算。左、右、上、下的条带按外到内分别用 `GradientDirection.Right`、`Left`、`Bottom`、`Top`，或分别写 angle 90°、270°、180°、0°；四条的首色均落在外边。 沿用源随滚动量控制每一边可见度的规则。

## 可选检查

- 本次若替换资源，用自写脚本按顺序核新增引用解析后的 ARGB 和源停点，只看差异。涉及平铺时再核最后一站位置乘 L 等于 P，并和位移取模周期一致。
- 源有主题 tint 时分别量浅深两档和透明端。
- 在滚离两端的位置核本次可达的横向和纵向条带。记录各条的外边、首色轴向及同色透明终点，深浅模式分别核无额外色带。

来源支持：5 张卡 · 4 次迁移 · 3 个应用

## 来源（按需复核）

- [case-40c445e1fb0a99ce0a72](../../../store/cases/case-40c445e1fb0a99ce0a72/2243b17f2f740e65ee1727d642a6aca74ef48f8bc924a7f9ccdcf12c9198d74b.json) · 结论：diagnosis, recommendation:3
  卡片版本：`2243b17f2f740e65ee1727d642a6aca74ef48f8bc924a7f9ccdcf12c9198d74b`
- [case-4a0392021e915d5b60d1](../../../store/cases/case-4a0392021e915d5b60d1/378f0a8a42ee9a8396cd872dd333f44c057886acbe7053987099bc83f3af1790.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`378f0a8a42ee9a8396cd872dd333f44c057886acbe7053987099bc83f3af1790`
- [case-5b7b00a1deb25ed0b8d3](../../../store/cases/case-5b7b00a1deb25ed0b8d3/919bf87f71df8c5347bde16fb06fa3396a51d284ab648ce5d123265dfbf05b5e.json) · 结论：diagnosis, recommendation:3
  卡片版本：`919bf87f71df8c5347bde16fb06fa3396a51d284ab648ce5d123265dfbf05b5e`
- [case-9190f97a15e03668b874](../../../store/cases/case-9190f97a15e03668b874/db9056c5bb23244d6f71a8746bb23d341f491960adbf442d2838297fad076b1e.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`db9056c5bb23244d6f71a8746bb23d341f491960adbf442d2838297fad076b1e`
- [case-f4f67940ef03672d639c](../../../store/cases/case-f4f67940ef03672d639c/0c84d1476bf96ef042d71bcce5b94c7ae01ad2cf21e2004e85cd794b9ed5ca63.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`0c84d1476bf96ef042d71bcce5b94c7ae01ad2cf21e2004e85cd794b9ed5ca63`
