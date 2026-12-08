<!-- lesson-1c5ea21b7b8c1c2615bd · 由 lesson-a2f6a4ae9a72be740de6 那组卡重新归并 · 改写库里的 lesson-1c5ea21b7b8c1c2615bd -->

# 源端会话建表后即确定录像档时，目标同批选当前档并挂齐输入输出再提交

## 何时使用

把 Camera2 会话输出集合与初始化选档迁入 CameraKit，或排查质量表非空但录制拿到空档时

## 适用情境

源端一次给定全部 Surface。打开或重配相机时按当前设备、模式建表并初始化已选档。目标可能提前提交只含输入的会话、以拍照模式的档位录制、仅设置 supportsVideo，或只有写当前索引的方法却没有调用者。

## 例外与边界

- 没有可用或兼容录像档时关闭录像能力。录像态无法挂并发 PhotoOutput 时，只关闭录像中拍照能力，保留已验证可用的录像输出。

## 原因

档位表存在不能替代当前选择。配置和录制分用两次推导会抢占、错配或拿到空 profile。运行中补挂输出也跨过了会话的配置期。

## 做法

1. 发现源打开时一次传齐输出且选当前档，而目标在空档走 dummy 或提交不完整会话时，先按相机与 NORMAL_VIDEO 场景取预览和录像能力，并按源配置匹配尺寸与帧率。每次相机 setup、切换设备或录像模式重建当前质量表。
2. 按源端优先级选择并写当前索引。源端是已保存且仍有效的档、首选默认、最高可用档时按此序，例如源默认是 Full HD 就取 1920 × 1080，无该档再选最高。按源写回偏好，supportsVideo 从当前档有效性派生。录像入口重建能力时走同一选择器并把所选 VideoProfile 和帧率传给输出封装。
3. 在一次 beginConfig 中加 CameraInput，再加预览与拍照所需输出，录像态挂 VideoOutput。全齐后 commitConfig、session.start。开流前探测用带输出的探测会话或 CameraManager.getSupportedOutputCapability。录像时设匹配帧率，再 await videoOutput.start()，随后 AVRecorder.start()。
4. 录像中拍照只在 NORMAL_VIDEO 的 photoProfiles 可用且 canAddOutput 接受时挂并发 PhotoOutput。加不上释放该输出。对外暴露的能力位和按钮读取实际已挂的输出状态。

来源支持：2 张卡 · 迁移数未记录 · 应用数未记录

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Android SDK 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 3 步〕Android CameraCaptureSession 可用的输出集合在创建时由调用方提供，后续请求的目标 Surface 需要属于已配置的集合。
- 〔做法第 1、3 步〕CameraManager.getSupportedOutputCapability 的带 mode 重载按相机设备与场景模式提供输出能力。VideoProfile 的 frameRateRange 以 fps 给出档位帧率范围。
- 〔做法第 3、4 步〕Session.canAddOutput 与 addOutput 处在加完输入、commitConfig 前的配置区间。VideoOutput.start 在会话缺配置时抛 7400103。
- 〔做法第 3 步〕VideoOutput.start 启动录像输出流，AVRecorder.start 开始录制。使用 CameraKit 视频输入时，推荐调用顺序为先启动录像输出，再启动 AVRecorder。
