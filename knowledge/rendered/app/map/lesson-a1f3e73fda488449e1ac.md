# 把应用 Locale 传给系统逆地理编码的 locale 时，不传带书写系统子标签的完整语言标签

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

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 源码 android-36.1；AOSP 标签 android-9.0.0_r61、android-12.1.0_r27。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕安卓 Geocoder(context) 一参构造用 Locale.getDefault()，Geocoder(context, locale) 用传入的 Locale；系统对地名语言只承诺尽力按这个 Locale 返回，没有该语言资料时可能返回别的语言
- 〔适用情境〕安卓把逆地理编码请求交给系统地理编码服务时，Locale 只传 language、country、variant 三项，书写系统子标签（如 Hans、Hant）不传（Android 9、Android 12.1 的 GeocoderParams 与 android-36.1 的 ReverseGeocodeRequest 一致）：只带 Hant、不带地区的 Locale 到服务端只剩 zh
- 〔适用情境〕安卓 Locale.toLanguageTag() 按语言、书写系统、地区的次序拼出标签，Locale 带书写系统时结果里就带它（如 zh-Hans-CN）
- 〔原因〕鸿蒙逆地理编码从 kit 导入：import { geoLocationManager } from '@kit.LocationKit'；getAddressesFromLocation(request: geoLocationManager.ReverseGeoCodeRequest): Promise<Array<geoLocationManager.GeoAddress>>，另有 (request, callback: AsyncCallback<Array<geoLocationManager.GeoAddress>>): void 重载；自 API 9 起
- 〔原因〕ReverseGeoCodeRequest 的字段：latitude: number（-90 到 90）、longitude: number（-180 到 180），仅支持 WGS84；locale?: string；country?: string（API 12 起）；maxItems?: number（默认 1，文档推荐小于 10）
- 〔原因〕ReverseGeoCodeRequest.locale 在声明里只写是语言区域信息；文档写它指定位置描述信息的语言，举的值是 "zh"（中文）和 "en"（英文），不传时默认值从设置中的“语言和地区”获取，文档和声明都没有列出接受的标签格式
- 〔做法第 1 步〕ReverseGeoCodeRequest.country 是把查询结果限制在指定国家内（ISO 3166-1 alpha-2，如 "CN"），不是地名语言的设置项；不传时默认值从设置中的“语言和地区”获取
- 〔做法第 1 步〕鸿蒙的语言 ID 本身可带书写系统子标签：文档示例里系统语言为简体中文时 i18n.System.getSystemLanguage() 返回 'zh-Hans'，地区为中国时区域 ID 为 'zh-Hans-CN'；应用偏好语言用 i18n.System.getAppPreferredLanguage(): string 取（API 9 起），导入 import { i18n } from '@kit.LocalizationKit'
- 〔做法第 1 步〕ArkTS 里 new Intl.Locale(tag) 把语言标签拆开：language: string，书写系统 script?: string（四字母，如 Hans、Hant），地区 region?: string；标签里没有的子标签对应属性取不到值
- 〔做法第 1 步〕鸿蒙模拟器上 getAddressesFromLocation 的 locale 传 zh-Hans-CN 时，柏林返回 Deutschland、纽约返回 United States，与传无法识别的值一样退回当地语言；传 zh 返回中文
- 〔做法第 1 步〕鸿蒙模拟器上 locale 传 zh-CN、zh_CN 返回简体中文，传 zh-TW、zh-Hant 返回繁体中文（柏林返回“德國”），传 de、fr、ja、ru、en-GB 各按该语言返回国家名
- 〔做法第 1 步〕鸿蒙模拟器上中国境内坐标在 locale 传不被识别的值时返回的仍是中文，与传 zh 时分不出来
- 〔做法第 1 步〕返回的 GeoAddress 带 locale?: string（地名描述所用语言，声明注释举 zh、en）以及 countryName?、countryCode?、administrativeArea?、locality?、subLocality? 等字段
- 〔做法第 1 步〕逆地理编码要访问后端服务、设备须联网；错误码文档写 X86 模拟器不支持逆地理编码，在其上调用报 3301300
