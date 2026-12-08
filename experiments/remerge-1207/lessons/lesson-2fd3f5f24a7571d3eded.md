<!-- lesson-2fd3f5f24a7571d3eded · 由 lesson-a2f6a4ae9a72be740de6 那组卡重新归并 · 改写库里的 lesson-2fd3f5f24a7571d3eded -->

# 源预览读捕获结果或录音振幅时，按会话接入事件或受控采样，让界面读取内存

## 何时使用

实现相机能力与实时读面，或为页面、子组件模型接入 ISO、曝光或录音振幅时

## 适用情境

源能力来自打开时的 CameraCharacteristics 缓存，实时值来自 capture result 或录音器采样。目标 getter 为空、同仓没有读面而误记平台缺口，或把同步接口挂在高频 UI getter/draw 上。

## 例外与边界

- 版本或当前会话没有同来源事件且字段明确要求逐帧结果时，返回源端未就绪值。只有业务允许当前值快照的路径才用独立受控采样，获取失败保持未就绪。

## 原因

声明存在、当前会话可调用、应用已经暴露读面是三件事。把实时数据留在父和子模型之间的空洞会导致读数缺失，把同步服务调用挂进界面 getter 又会在绘制频率上产生跨进程调用。

## 做法

1. 辨认原字段的写入点和消费频率。打开期能力在会话提交后一次取得快照，未就绪按源端信号处理。逐帧回调值优先订阅对应场景的 ISO/曝光事件，停止、暂停、替换会话时解绑并清缓存。
2. API 22 起录像会话可订阅 onIsoInfoChange。拍照会话 ISO、曝光事件文档标 API 24 起，按项目可用 SDK 与设备 API 决定接入。拍照仅需当前值且 API 24 及对应声明齐备时，由控制器采样 getIso/getExposureDuration，曝光转成源端字段单位并更新缓存。
3. 录制器实际录音期间用 API 11 起的 getAudioCapturerMaxAmplitude 做单飞采样。完成时仅提交仍属当前录制实例的结果。停止、禁用音频或采样失败时按源未就绪分支更新读面。
4. 预览公开 getter 只读内存。子组件自行创建模型时，通过就绪回调或既有注入通道把对应相机和录音数据源绑到该实例。写脚本批量核对公开读面、宿主注入及停止解绑，只看未连通项。

来源支持：2 张卡 · 迁移数未记录 · 应用数未记录

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Android SDK 源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕CameraCaptureSession.CaptureCallback.onCaptureCompleted 在一次捕获的全部结果元数据可用时回调。
- 〔做法第 1 步〕已提交前的会话能力访问可报 7400103，CameraKit 手动曝光与 ISO 的当前值查询文档也列了此错误。
- 〔例外与边界 / 做法第 2 步〕VideoSession.onIsoInfoChange 与 offIsoInfoChange 自 API 22 起可订阅和取消 ISO 值变化，IsoInfo.iso 可缺省。PhotoSession 的同名 ISO 事件与 onExposureInfoChange 自 API 24 起，超出本机 SDK 的 API 23，曝光回调的 exposureTime 单位是微秒。
- 〔做法第 2 步〕ManualIso.getIso 和 ManualExposure.getExposureDuration 是返回当前值的同步方法，文档标 API 24 起，超出本机 SDK 的 API 23。曝光时长返回微秒，Android CaptureResult.SENSOR_EXPOSURE_TIME 以纳秒表示。
- 〔做法第 3 步〕AVRecorder.getAudioCapturerMaxAmplitude 自 API 11 起可用，以回调或 Promise 返回当前音频最大振幅。操作不允许时错误码为 5400102。
