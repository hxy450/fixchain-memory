# Camera2 配置拍照或录像输出时，按当前能力配齐流并使用实际可处理的照片档

ID：`lesson-fbe1cd48224828a9ea7a` · 版本：2

[本主题](index.md)

## 何时使用

源会话一次给预览、照片或录像 surface，目标只提交输入、懒挂 PhotoOutput、录像用错模式或流未启动。相机探测或重建因读取 JPEG 字节而先过滤掉设备仅有的非 JPEG photoProfiles 时也适用。

## 适用情境

用于实现 CameraKit 普通拍照与录像会话配置及会话内快照能力，包括把上游档位和按钮接到有效输出。

## 例外与边界

- 源从未承诺录像中拍照时沿普通录像，只在源支持且当前模式确有有效快照输出时挂按钮。已有等效一次配置、输出启动和门控时沿用。
- 无 JPEG 只影响依赖该字节格式的通道。设备只报其他档时启用已验证的等效通道，已有等效流集合和消费保持。

## 原因

相机打开、可配置的流与字节交付格式是三个条件。只提交输入、选择不兼容的组合或把 JPEG 解码假设变成启动前置，都可能卡住预览。漏启录像流或照片通道则会让按钮失效。

## 做法

1. 从源的输出组合列出当前模式所需的流，一次 beginConfig 加已打开的输入和兼容输出，await commitConfig 再启会话。API 11 起用 createSession(NORMAL_PHOTO) 建普通拍照，预取用 CameraManager 按设备与模式查档，确需会话查询时用有效流配置探测会话。预览是否可开由实际可用的流决定。
2. API 11 起用 createSession(NORMAL_VIDEO) 建普通录像会话，从当前相机该模式能力选择同模式兼容的预览、视频档，尺寸、宽高比及请求帧率范围匹配。将上游录像尺寸、帧率和有独立语义的捕获率传到配置端，组合无匹配走失败分支。
3. 先 prepare AVRecorder，取 getInputSurface 给 VideoOutput。配齐并提交后，若需设置帧率且当前输出支持这组范围，API 12 起用 setFrameRate。启动会话，等待 VideoOutput.start 完成，再启动 AVRecorder。
4. 源允许边录边拍时，从同一 NORMAL_VIDEO 的 photoProfiles 取与实际交付通道相容的档，JPEG 字节通道用 JPEG 候选。输入和必须的视频输出加入后、提交前用 canAddOutput 判断。提交有效 PhotoOutput 后开放按钮并让处理器调用该输出，加入失败则释放候选并沿纯录像配置。
5. 按当前 photoProfiles 的格式和尺寸挑选照片档并按尺寸去重，已接通 JPEG 时优先选。设备只报 CAMERA_FORMAT_RGBA_8888 时，若该档已接通并验证 photoAssetAvailable 资产通路（API 12 起），用它作为回退。只有 JPEG 组件读取而无该通道时，将受影响的拍摄模式标为不可用，预览按当前模式支持的组合打开。没有实际可交付的源 RAW 通道时，不因看到 DNG 枚举打开 RAW。

## 可选检查

- 本次分别走拍照、视频档不匹配和可／不可并发快照，核最后实际提交的输出集合和录制流启动顺序。
- 用仅 JPEG 与仅 RGBA_8888 的能力分别走探测、预览启动和实际照片交付，并核尺寸去重、快照按钮与不支持模式。

来源支持：3 张卡 · 迁移数未记录 · 应用数未记录

## 来源（按需复核）

- [case-168300edfa3644b0f14a](../../../store/cases/case-168300edfa3644b0f14a/79e3a447504de5357a4bc6ac0687a348e9214a503b0e3ef26e892f4d596ce8b3.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`79e3a447504de5357a4bc6ac0687a348e9214a503b0e3ef26e892f4d596ce8b3`
- [case-7ef1335447ade047f4c7](../../../store/cases/case-7ef1335447ade047f4c7/bb939270ce2f079636aa71c783c679489d384671641fd220baadb04d041adae7.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`bb939270ce2f079636aa71c783c679489d384671641fd220baadb04d041adae7`
- [case-9284c0c57d1d9b75b702](../../../store/cases/case-9284c0c57d1d9b75b702/d6b77b5d9b22e4a3275477c938a537518211a577b165c7880850d1f42393acd6.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`d6b77b5d9b22e4a3275477c938a537518211a577b165c7880850d1f42393acd6`
