# 规格把源端 assets 网页映射到 rawfile 时以源 HTML 为底稿移植，只改路由与接口绑定：不按契约字段手写新页面

ID：`lesson-3475e8de799bede4e6c4` · 版本：1

[本主题](index.md)

## 何时使用

数据层或资源实现阶段，为应用内置 HTTP 服务、WebView 或本地页面产出 rawfile 下的 HTML/JS/CSS 时；规格提取阶段列这类资产的源码锚点时

## 适用情境

源工程把浏览器观看页、帮助页等完整 HTML 放在 assets 下，由内置服务原样返回或由 WebView 加载；规格把它映射到 resources/rawfile 并要求字节原样，但 android_source_anchors 只列 Kotlin/Java 文件，页面含 viewport meta、密码输入等浏览器端属性。

## 原因

实现者只读锚点里的代码文件，就会按规格的网页契约字段自拟页面；head 里的 viewport（viewport-fit、是否禁止缩放）和表单控件属性（type=password）不在任何契约字段里，手写页会静默丢掉它们，带来密码明文回显、页面不能缩放或安全区外露出浏览器底色。

## 做法

1. 资产映射到 rawfile 时先打开源端该文件，以它为底稿复制，只改目标确需不同的路由路径或接口绑定，并在报告里逐项列出改动；规格要求字节原样时直接复制原文件。
2. 交付前把移植页与源页逐项比对 head 的 viewport meta 与表单控件属性（input 的 type、inputmode、autocomplete），每处差异都要有规格依据。
3. 规格提取时把应用对外提供或加载的网页资产文件列进源码锚点，与服务端代码一并交给实现者。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-3ac2b1bf952bd08a95b8](../../../store/cases/case-3ac2b1bf952bd08a95b8/cac00894639424aa63e3f8349fd00ea66640e196538db7b9f391ab29bd8ff010.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`cac00894639424aa63e3f8349fd00ea66640e196538db7b9f391ab29bd8ff010`
