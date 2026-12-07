# 源端跳转前写入的共享状态（如播放队列）是跳转契约的一部分，按原顺序迁移

ID：`lesson-dfcdbb19cd93d29159b2` · 版本：3

[本主题](index.md)

## 何时使用

功能接线阶段，把列表项点击 → 启动目标页的链路迁成目标导航调用时；路由核验阶段比对跳转一致性时

## 适用情境

源端点击处理在 startActivity 之前先把当前列表（过滤后）交给共享播放器或仓库（如 setPlaylist(list, position, true)），目标页只显示共享状态；目标跳转参数只带 id 一类字段。

## 原因

跳转参数不是完整契约：目标页若从共享引擎读取当前项和队列，调用方漏掉交接时，目标页显示的是上一次残留的状态（错曲、错列表）。把这一步归给“别的功能域”或假定目标页会按参数自行加载时最容易漏。

## 做法

1. 把源端 startActivity 之前的每个副作用逐条列出，在目标端 push 之前按同一顺序落地；某步写入在目标变成异步（如先按 id 异步查询实体再写入共享状态）时，await 写入完成后再 push，等待期间防重复点击，不发起写入后立即跳转。
2. 想把某一步归给其他模块、或假定目标页按参数自行加载时，先打开目标页与共享引擎确认数据来源。
3. 路由核验比对一致性时，除目标页与参数外，还要比对跳转前的状态写入。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-4bee394dacd5496ecb42](../../../../store/cases/case-4bee394dacd5496ecb42/292fe4faf2e38b8a3787f366ac704c92ed5ee425e4556b06d259db90a6a3e5f6.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`292fe4faf2e38b8a3787f366ac704c92ed5ee425e4556b06d259db90a6a3e5f6`
- [case-4ef8f4cb307d6fce9a42](../../../../store/cases/case-4ef8f4cb307d6fce9a42/5aa7b5616cf71f94c2ada82d26530134474c54759a900e2cc9ebc6e18f5facb7.json) · 结论：diagnosis, recommendation:4
  卡片版本：`5aa7b5616cf71f94c2ada82d26530134474c54759a900e2cc9ebc6e18f5facb7`
