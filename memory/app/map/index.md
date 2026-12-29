# app/map

地图与定位 SDK 接入（如高德鸿蒙 SDK）：各产品单例的隐私与 Key 初始化、查询参数契约、定位权限组的声明、申请与判定、逆地理编码补行政区名、定位结果到相机与坐标系转换、原生地图组件在 Tab 页中的生命周期与触摸分工

[上一级](../index.md)

## 本级经验

- [APPROXIMATELY_LOCATION 与 LOCATION 成组声明、申请与判定：要精确定位也两项同申，任一授予就继续定位](lesson-b72e0d67fe27db2ae041.lesson.md)
  - 时机：定位能力实现阶段，编写定位权限的 module.json5 声明、运行期申请与申请结果判定时
  - 情境：目标同时申请 ohos.permission.APPROXIMATELY_LOCATION 与 ohos.permission.LOCATION；工程 skill 提供通用的权限辅助模板（遍历 authResults，任一不为 0 即返回失败）；功能规格只要求两项权限都声明、都处理。源端以 ACCESS_FINE_LOCATION 与 ACCESS_COARSE_LOCATION 一起请求；工程的通用权限表可能只列了 ohos.permission.LOCATION。
- [原生地图组件接入 Swiper/Tabs 预构建的页面：可见时初始化或恢复、隐藏时暂停、卸载才释放，并显式写出地图与覆盖层的触摸分工](lesson-0e997c4e9745728b7db6.lesson.md)
  - 时机：三方地图接入阶段，把参考工程的原生地图组件接入本工程已有页面，确定初始化、暂停、释放的挂载点与触摸分工时
  - 情境：目标页面作为 Swiper/Tabs 子页被宿主一次性预构建；页面在高德 MapViewComponent 等原生 XComponent 地图之上叠放搜索栏、按钮等 ArkUI 覆盖层；参考桥接把激活/暂停与完整释放分成不同接口。
  - 例外：宿主用 LazyForEach 承载子页、子页离开可视和预加载区域后会被框架析构时，子页的 onDisAppear 就对应真正卸载，完整释放放在这里不用改；仍要按第 1 步改的是预加载区内隐藏子页的初始化与暂停、恢复
- [安卓用 Geocoder.isPresent() 判可用时，鸿蒙还要并上 isLocationEnabled()：定位开关关闭时逆地理编码会失败](lesson-59615e536070397b84f7.lesson.md)
  - 时机：实现阶段，把安卓 Geocoder 换成 geoLocationManager 逆地理编码、编写该源能否使用（能否被选为默认地理编码源）的判定时
  - 情境：安卓源以 Geocoder.isPresent() 决定系统地理编码可否使用；按坐标添加、尚无地名的位置要先逆地理编码成功才取后续数据（如天气）；另有网络地理编码源可选。
- [把应用 Locale 传给系统逆地理编码的 locale 时，不传带书写系统子标签的完整语言标签](lesson-a1f3e73fda488449e1ac.lesson.md)
  - 时机：实现阶段，把安卓 Geocoder(context, 应用 Locale) 换成 geoLocationManager.getAddressesFromLocation、填写 ReverseGeoCodeRequest.locale 字符串时
  - 情境：源端按应用语言构造系统地理编码器，目标接口只收语言字符串；应用语言标签可能带书写系统子标签（如 zh-Hans-CN），由 language、script、region 拼成。
- [源定位 SDK 直接给行政区名而目标 LocationKit 只给坐标时，用逆地理编码取名，不以空名称占位](lesson-a317e16cd9f46aa34962.lesson.md)
  - 时机：定位能力实现与规格阶段，把源端定位结果（如高德 AMapLocation 的 district/city）映射为本地城市对象、判断“已定位”状态时
  - 情境：Android 定位 SDK 的回调直接带 district/city 等行政区名，业务再用经纬度在本地城市库粗筛匹配，粗筛为空时仍用该名称建定位城市；HarmonyOS geoLocationManager.getCurrentLocation 只返回坐标，目标服务接口只列了 locate(): GeoPoint。
  - 例外：逆地理编码服务可能不可用（isGeocoderAvailable 返回 false）或查询失败（错误码 3301300）：这时保留坐标粗筛得到的候选城市和坐标本身，“已定位”照第 3 步按坐标判定，仍不写入空名称的定位城市
- [用原生地图 SDK 替换占位地图时，把页面已有的定位出口接到相机与当前位置显示，并在系统定位与高德底图之间做坐标转换](lesson-b5e8609c6602b3828fa9.lesson.md)
  - 时机：三方地图接入阶段，用高德等原生地图组件替换占位地图、决定定位结果如何驱动地图相机与当前位置显示时；从参考桥接裁剪能力时
  - 情境：页面原先只有占位地图，定位按钮调用的地图 provider 只缓存中心坐标；定位来源是系统 geoLocationManager（WGS-84），新底图为高德（GCJ-02）；参考工程的桥接类含 recenter/moveCamera、就绪前暂存中心与坐标适配器。
  - 例外：第 2 步的转换只用于来自系统定位（WGS-84）的坐标；页面上本来就是底图坐标系（GCJ-02）的坐标，如三方地图 SDK 自己的定位或搜索结果、服务端按 GCJ-02 下发的标记点，保持原样，不再转换一次
- [自写经纬度范围的构造与宽度时，含 -180 与 180 的整圈输入须得到宽 360° 的全世界](lesson-8e841d3c899fc8cac301.lesson.md)
  - 时机：实现阶段，为经纬度范围或角度区间类型写由点集构造、宽度与相交判定时
  - 情境：目标端自写坐标范围类；调用方对构造结果有整圈特判（-180/180 时回写 east/west），或单测期望整幅地图范围等于 world 常量；准备先归一化经度再取最小包围（最大空隙的补集）。
  - 例外：已取到源端实现且它对整圈另有定义时照该实现
- [裁剪高德鸿蒙 SDK 桥接时按产品单例分别设置隐私与 Key、分别判定就绪；PoiQueryV2 的 city 不能为空](lesson-9477f662ac13df03778c.lesson.md)
  - 时机：三方 SDK 移植阶段，按参考桥接类与 SDK 声明编写高德地图、定位、搜索的初始化与查询参数时
  - 情境：HarmonyOS 工程接入高德鸿蒙 SDK（map3d/location/search/navi 分包），以另一工程的完整桥接类为参考，裁剪成本工程的精简桥接，并用 PoiQueryV2 做关键词或周边搜索。
