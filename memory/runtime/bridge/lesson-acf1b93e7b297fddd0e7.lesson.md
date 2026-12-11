# Camera2 用 ns、补偿档位、ISO 范围或屈光度时，在 CameraKit 边界按会话值域双向换算

ID：`lesson-acf1b93e7b297fddd0e7` · 版本：1

[本主题](index.md)

## 何时使用

源字段来自 Camera2 的曝光时长、补偿档位＋步长、灵敏度范围或对焦屈光度。规格只列源值，目标把 CameraKit 返回值直接写回源字段、用整数档位下发 EV、按前两项取 ISO 上下限，或把无限远写成 0。

## 适用情境

用于写规格中的单位与范围契约，实现或复核相机会话的能力、手动下发和可用读回接口。

## 例外与边界

- 已有同样单位、值域、模式和往返的实现沿用。
- 绝对曝光补偿已用 EV 的消费方直接传有效 EV。固定焦距或不支持手动对焦时沿具体能力处理。

## 原因

同一业务数值经过会话时单位、值域和允许的曝光模式可能改变，单向换算会让快门范围偏三位数量级、曝光级数错档、ISO 不生效或无限远对到近处。

## 做法

1. 见到 ns、整数档位、范围或屈光度就给能力、下发及当前值读回分别写单位和会话条件，把换算集中在接口边界。目标 SDK 缺相应手动接口，或会话查询失败、结果无效时，把该手动能力标为不可用并保留实际自动路径。
2. API 24 起且已配好的拍照会话支持手动曝光时，getSupportedExposureDurationRange 和 getExposureDuration 的 µs 回到 ns 字段乘 1000。下发时把合法 ns 除以 1000，进入支持的 EXPOSURE_MODE_MANUAL 后用 setExposureDuration。
3. getExposureBiasRange 和 setExposureBias 使用 EV。业务保留整数档位且已取得正的目标 EV 步长时，把档位界限取 ceil(minEV / step) 和 floor(maxEV / step)，下发 index × step。API 24 起可用 getExposureBiasStep，低版本没有可靠步长时只保留已明确约定的 EV 输入与实际范围。
4. API 24 起用 getSupportedIsoRange 的正值构造可选 ISO 集，过滤、排序后才取首尾给需要上下限的消费方，并仅下发列表支持值。消费当前 ISO 时用 getIso，源明确需要某帧结果时按该帧的读回契约。当前公开接口在 EXPOSURE_MODE_LOCKED 下不接受 setIso，按活动会话支持的未锁定模式设置。源要求从手动回到连续自动且该模式受支持时切回 EXPOSURE_MODE_CONTINUOUS_AUTO。
5. API 24 起支持手动对焦的拍照会话里，setFocusDistance 的归一化 0 是最近端，1 是最远端。源 0 屈光度代表无限远时对应 1，其他点按两端实际契约映射。

## 可选检查

- 模拟一个非单位步长的 EV 范围和多值 ISO 列表，核返回档位范围与下发 EV，以及 ISO 候选的首尾和完整集合。

来源支持：1 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-aa27ff1b39767c02b1ec](../../../store/cases/case-aa27ff1b39767c02b1ec/906e11a6d4db8499a201fa89399af8ef69da0775c2f68d23df299780adb7c59b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`906e11a6d4db8499a201fa89399af8ef69da0775c2f68d23df299780adb7c59b`
