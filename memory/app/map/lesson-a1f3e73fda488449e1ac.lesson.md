# 把应用 Locale 传给系统逆地理编码的 locale 时，不传带书写系统子标签的完整语言标签

ID：`lesson-a1f3e73fda488449e1ac` · 版本：1

[本主题](index.md)

## 何时使用

实现阶段，把安卓 Geocoder(context, 应用 Locale) 换成 geoLocationManager.getAddressesFromLocation、填写 ReverseGeoCodeRequest.locale 字符串时

## 适用情境

源端按应用语言构造系统地理编码器，目标接口只收语言字符串；应用语言标签可能带书写系统子标签（如 zh-Hans-CN），由 language、script、region 拼成。

## 原因

SDK 声明只给 locale?: string，不写可接受的格式。三段式标签不被识别时按当地语言返回国家与城市名；当地语言就是应用语言的地点看不出来，返回的地名还会随位置存进库。

## 做法

1. 按书写系统子标签改写后再传，不直接传 toLanguageTag() 的结果：没有书写系统子标签的照传；Hans 只传语言（zh-Hans-CN → zh）；繁体传 zh-Hant。鸿蒙模拟器实测 zh-Hans-CN 与无法识别的值一样退回当地语言，zh、zh-CN、zh_CN 返回简体，zh-TW、zh-Hant 返回繁体；其他 language-script 组合未实测，用到时在回报里列出。

## 可选检查

- 能运行时用当地语言与应用语言不同的坐标（如应用为中文时查柏林）核对返回地名是应用语言。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-12ba65540fb85d016b6b](../../../store/cases/case-12ba65540fb85d016b6b/8570a3122ca4746fb2194172e0b1ef9d4bcb827182fb167bd8d7b7264a854305.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`8570a3122ca4746fb2194172e0b1ef9d4bcb827182fb167bd8d7b7264a854305`
