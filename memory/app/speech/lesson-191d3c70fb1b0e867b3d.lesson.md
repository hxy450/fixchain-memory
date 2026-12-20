# CoreSpeechKit 合成音频流写文件时，onComplete 只按 type 0（合成完成）结算，onData 按 sequence 排序再写

ID：`lesson-191d3c70fb1b0e867b3d` · 版本：2

[本主题](index.md)

## 何时使用

功能实现阶段，把安卓 synthesizeToFile 一类分段合成与逐块音频回调迁到 CoreSpeechKit 的 setListener（onData、onComplete），决定何时结算一段合成、按什么顺序把 PCM 写进文件时；升级到新监听接口、改写回调签名时

## 适用情境

源端按 utterance ID 等待 onDone（只表示合成完成）后封存这段 WAV，音频字节按到达追加；目标 SpeakListener.onComplete 同时报告合成完成与播放完成（CompleteResponse.type 为 0 是合成完成、1 是播放完成），onData 的第三个参数 SynthesisResponse 带块序号 sequence；应用自己把 PCM 写进 WAV 再播放。

## 原因

只按 requestId 结算时，同一请求的播放完成通知也能兑现尚待结算的合成 Promise，提前封存文件、停止收块；onData 的块可能不按 sequence 顺序到达（SDK 26.0.0 的声明写明调用方要按 sequence 排序，API 23 的声明没有这句），按到达顺序追加会把乱序的块原样写进 WAV，播放时片段错乱。只适配签名、把 response 记作未用参数，编译不报错。

## 做法

1. onComplete 同时校验 requestId 与 response.type === 0 才结算这段合成，结算前先把缓冲里剩下的块按 sequence 升序写出；type 为 1 的播放完成不用来结算合成。
2. onData 按 response.sequence 恢复顺序：每次合成记下期望序号，起点取 SDK 对 sequence 的定义（API 23 的声明为从 1 开始、每次加 1）；到达的块等于期望序号就写出，并接着写出缓冲里随后连续的块，提前到达的块先暂存。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-9b1d0b6d362c42500647](../../../store/cases/case-9b1d0b6d362c42500647/c771d622bea48b15dc3c95fb906a67153535279db4c3b0a5fd698179fad88ef3.json) · 结论：diagnosis, recommendation:1
  卡片版本：`c771d622bea48b15dc3c95fb906a67153535279db4c3b0a5fd698179fad88ef3`
- [case-e45e2de3c025e76746bb](../../../store/cases/case-e45e2de3c025e76746bb/196134792384277d12f701d471d5ebc0d4a09a2c304e2fb8770c8c199b5b322e.json) · 结论：diagnosis, recommendation:2
  卡片版本：`196134792384277d12f701d471d5ebc0d4a09a2c304e2fb8770c8c199b5b322e`
