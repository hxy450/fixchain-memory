# 源端通知走闹钟渠道、承诺静音仍出声时，静音或振动下由应用按 STREAM_USAGE_ALARM 播提示音

ID：`lesson-65fe8e927e04f0d0b2f6` · 版本：2

[本主题](index.md)

## 何时使用

实现通知发布层，把源端 USAGE_ALARM 渠道、isAlarm、“用闹钟”开关映射到鸿蒙时

## 适用情境

源端按偏好把到点通知切到闹钟渠道，界面开关说明承诺媒体和通知静音时仍出声；NotificationRequest 没有可指定闹钟音频流的字段，应用自己可用 AudioRenderer 出声。

## 例外与边界

- 源端该渠道本身不带声音

## 原因

系统通知提示音跟随铃声设置，静音或振动时完全无声；发布封装收下 isAlarm 却不读取时，调用方照常传参以为生效。

## 做法

1. 应用进程自己发布成功后，若铃声模式非正常或铃声音量为 0，用 AudioRenderer 按 StreamUsage.STREAM_USAGE_ALARM 播提示音；响铃模式不重复播，开关关闭时静音下保持无声。应用在后台或熄屏时这样播放，须持有 AUDIO_PLAYBACK 长时任务，没申请时系统会把后台播放静音；申请前要声明 ohos.permission.KEEP_BACKGROUND_RUNNING 权限并在 module.json5 的 UIAbility backgroundModes 里写 audioPlayback，闹钟类声音不必接 AVSession，这时从 API 20 起通知栏会出现一条长时任务通知（用户删掉它长时任务即停），API 19 及以前不显示。
2. 进程结束后只靠代理提醒弹出的部分单独核对并登记；封装收下却不起作用的选项要么实现，要么在代码处和接口说明里写明无效。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-6de477169043045cf65f](../../../store/cases/case-6de477169043045cf65f/79bee1a310b756febbf8f313de783766245e1ad7ec30c8c1c7a891fdd047a351.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`79bee1a310b756febbf8f313de783766245e1ad7ec30c8c1c7a891fdd047a351`
