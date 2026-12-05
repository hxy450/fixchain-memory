# 用替身自测依赖目标平台行为的代码时，替身不预设待验证的行为成立；无法真实执行就把依赖项登记为未验证

ID：`lesson-dfc05af0001caa1b0bc3` · 版本：1

[本主题](index.md)

## 何时使用

生成或验证阶段，为数据库封装、原生 XML 解析等依赖目标平台运行时行为的代码写自测或单测、选择替身与夹具时

## 适用情境

生成环境不能在设备上运行目标 API：自测用 node:sqlite 等单连接库代替 RdbStore（getRdbStore、querySql、createTransaction），或用手写 token 事件代替 XmlPullParser 并让 getNamespace 直接返回期望 URI；回执准备写成 PASS。

## 原因

替身按实现者的假设返回时，测试只证明代码与假设一致：单连接替身让连接级 PRAGMA 看似对全库生效，mock 的 getNamespace 让命名空间判定看似可靠；平台行为不同造成的缺陷要到设备上才暴露。

## 做法

1. 替身按平台已知结构建：RdbStore 的读查询、写执行与事务各用独立连接；解析器自测至少取一份真实输入（如源码订阅地址的原始 feed 字节，根元素并列多个 xmlns）交给目标原生解析器。
2. 做不到真实执行时，把依赖平台行为的字段与路径（如分类、封面 URL、时长、外键级联）逐项写成交给设备验收的待验项，不以“native not executed”一类附注后标 PASS。

来源支持：2 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-aef75f4e761b1d5cc7c0](../../../store/cases/case-aef75f4e761b1d5cc7c0/fbfb36dec75938d846e5dfbc203636f34f7ab160963570ddcec314de01333c2b.json) · 结论：recommendation:4
  卡片版本：`fbfb36dec75938d846e5dfbc203636f34f7ab160963570ddcec314de01333c2b`
- [case-b86e1ec04f09408315cf](../../../store/cases/case-b86e1ec04f09408315cf/bea9abee10406a034b4d033eb10b2e60aecf5eb8d4a5bdef52031a9b649cfd8b.json) · 结论：recommendation:2, recommendation:3
  卡片版本：`bea9abee10406a034b4d033eb10b2e60aecf5eb8d4a5bdef52031a9b649cfd8b`
