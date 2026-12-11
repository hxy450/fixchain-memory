# 亮度拖动从当前值起算时，先读主窗口覆写值，再回读系统亮度

ID：`lesson-ccd801cc94005532b0bb` · 版本：1

[本主题](index.md)

## 何时使用

Android 手势在按下时读取 WindowManager.LayoutParams.screenBrightness，遇到 BRIGHTNESS_OVERRIDE_NONE 才读系统设置。目标首拖从常量起算、只迁 setWindowBrightness 或在窗口属性仍有效时总取系统值。

## 适用情境

用于 Stage 应用前台获焦的内置屏主窗口亮度手势。窗口覆写和系统亮度使用不同数值域，手势增量以本次起手的有效值为基线。

## 例外与边界

- 电视、外接屏、虚拟屏以及要求仅改变窗口亮度的 2in1 设备路径按实际产品支持范围处理。
- 已有实现按有效窗口亮度或跟随系统状态取得本次基线时沿用。

## 原因

窗口可以覆写系统亮度，跟随系统时属性返回哨兵值。基线写死或错用设置原值，会让首拖的亮度突然跳到另一档。

## 做法

1. 源端按下读窗口亮度并在未覆写时读设置，而目标只写亮度或从常量起拖时，在页面就绪后用 @kit.ArkUI 的 window.WindowStage.getMainWindow() 取得此页主窗口，读取 getWindowProperties().brightness。
2. 取有限的 0 到 1 为窗口覆写值，0 也有效。亮度为 -1、读取失败或值越界时，Stage API 10 起从 @kit.BasicServicesKit 的 settings.getValue(context, settings.display.SCREEN_BRIGHTNESS_STATUS) 读取系统设置，按 0 到 255 校验非空数值并除以 255。
3. 设置读取走异步接口时，在页面就绪时预读，回前台刷新。起手先同步回读窗口属性，跟随系统时用最近成功的设置值。必须在起手时取得新值的界面可在 Stage API 10 起用 settings.getValueSync(context, settings.display.SCREEN_BRIGHTNESS_STATUS, '') 取值，等两路读取结束仍无有效值时才取项目定义的兜底。
4. 将同一次手势的基线加上原位移增量并限幅至 0 到 1，合并快速更新并在主窗口前台获焦时用 setWindowBrightness 写回。后续手势仍从当前有效值起算。

## 可选检查

- 覆盖窗口值 0、窗口跟随系统且设置可读、两路失败，以及同页连续两次起手。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-ddbf301e2e83a466c644](../../../store/cases/case-ddbf301e2e83a466c644/dab3bcf4ca202ab2876fe7261e1bd211d29a2f32dae0da3a88e1ed005df5fda9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`dab3bcf4ca202ab2876fe7261e1bd211d29a2f32dae0da3a88e1ed005df5fda9`
