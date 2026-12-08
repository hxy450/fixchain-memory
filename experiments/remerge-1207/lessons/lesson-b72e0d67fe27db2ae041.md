<!-- lesson-b72e0d67fe27db2ae041 · 由 lesson-ac7a2e17b8d88c3cee7b 那组卡重新归并 · 改写库里的 lesson-b72e0d67fe27db2ae041 -->

# Android 前台定位同时请求粗略与精确位置时，鸿蒙两项同申并接受模糊授权；先授权再定位的入口保留各失败出口

## 何时使用

把前台定位入口迁到 geoLocationManager，填写 module.json5、接入授权结果与定位失败反馈时。

## 适用情境

Android 同申 ACCESS_COARSE_LOCATION 和 ACCESS_FINE_LOCATION，目标只声明或申请 LOCATION，或用通用权限模板要求全部授权。采用先授权的入口还可能把位置开关检查放在授权之前，页面只消费定位成功。

## 例外与边界

- 前台业务只需要粗略位置时，声明和申请 APPROXIMATELY_LOCATION 一项。
- 按产品契约精确坐标是具体动作的硬条件时，已获模糊授权仍可执行允许降级的定位分支，要求精确的动作等待精确授权。
- 后台定位有单独的权限和长时任务约束。

## 原因

位置权限组可以只获模糊授权，通用权限模板会丢弃这种合法结果；把授权、全局位置开关和位置请求合并成一个空返回会失去用户能处理的不同失败原因。

## 做法

1. 源为 FINE + COARSE、目标仅有 LOCATION 或要求两项全通过时，把 COARSE 映射为 APPROXIMATELY_LOCATION、FINE 映射为 LOCATION；需精确位置时在 module.json5 的 requestPermissions 同时声明两项并在 requestPermissionsFromUser 同批申请，按接口的 @permission 校准能力对应项。
2. 入口先判断 APPROXIMATELY_LOCATION 的当前授权，缺授权时申请并按 permissions 与 authResults 配对；组内有一项为 0 就进入可用路径，只获模糊授权时按模糊精度继续。精确专用动作另以 LOCATION 的实际授权为门槛，两项均未授予时走失败反馈。
3. 产品流程要求先授权时，按授权 → isLocationEnabled() → getCurrentLocation() 编排；持续定位入口按同一权限门开始订阅 locationChange。位置服务关闭走服务关闭分支，位置请求报错走定位失败分支。
4. 在页面消费授权拒绝、当前不能再弹授权框、开关关闭和定位失败，显示对应消息；有手选契约时保留手动选择入口。API 12 起在未授权时结合 dialogShownResults 区分本次拒绝与本次未弹框，返回 2 时按无效请求处理。
5. 构建报接口要求的权限缺项时，把警告中的权限名与 requestPermissions、运行时申请列表对齐；权限未补齐前保留该项为未通过。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 源码 android-36.1（LocationManager）。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 例外与边界 / 做法第 1、2 步〕API 9 起前台位置权限可只申请 APPROXIMATELY_LOCATION 获得模糊位置（约 5 公里），也可与 LOCATION 同时申请以获得米级精确能力；只申请 LOCATION 得不到位置。
- 〔做法第 1 步〕声明 user_grant 权限时 module.json5 的 requestPermissions 项要求 reason 和 usedScene，usedScene.when 只取 inuse 或 always。
- 〔做法第 1、3、5 步〕geoLocationManager.getCurrentLocation 的各重载要求 APPROXIMATELY_LOCATION，权限校验失败报告 201；开启位置开关也不能替代应用授权。
- 〔做法第 1、3 步〕前台持续定位的 geoLocationManager.on('locationChange') 和 onLocationChange 都要求 APPROXIMATELY_LOCATION，用户是否授予精确权限会影响位置精度。
- 〔做法第 2、4 步〕requestPermissionsFromUser 的 permissions 与 authResults 逐项对应，0 为已授予、-1 为未授予、2 为无效请求；API 12 起返回了 dialogShownResults 时可区分本次已弹框且被拒绝与本次未弹框。
- 〔做法第 3、4 步〕geoLocationManager.isLocationEnabled() 同步返回位置开关状态；getCurrentLocation 在位置开关关闭时可报 3301100，取不到位置时可报 3301200。
- 〔做法第 5 步〕前台入口调用 getCurrentLocation 且模块只声明 LOCATION 时，ArkTS 编译报告接口需要申请 APPROXIMATELY_LOCATION 的警告。
- 〔适用情境 / 做法第 1 步〕Android LocationManager 的通用位置访问在已获 ACCESS_COARSE_LOCATION 而未获 ACCESS_FINE_LOCATION 时仍能返回位置，并对精确坐标作粗略化。
