# 工具栏的 actionBarSize 或默认标题来自主题时，按同名资源的横竖和最小宽档分别写栏高与字号

ID：`lesson-a1d839ea50d3d72ea52d` · 版本：3

[本主题](index.md)

## 何时使用

源 AppCompat Toolbar、窗口 ActionBar 或 MaterialToolbar 高度引用 ?attr/actionBarSize，或标题继承库默认外观。共享栏、横屏页面和自绘栏只留 56vp 或 20fp 常量时适用。BottomNavigationView 沿用 bottomNavigationStyle 而目标只改颜色或把徽标锚在整槽时也适用。 框架 Material 栏高已切横屏分支而标题仍写死 20fp，或只核了栏高的限定目录时也适用。

## 适用情境

用于 Android View 工具栏和底部导航的主题缺省值，以及界面规格需要给自绘 ArkUI 栏确定度量时。

## 例外与边界

- 显式布局尺寸、theme overlay、组件 style 或运行时 setter 生效时，取其有效值。已有栏的实际度量、选中态和锚点均等效时沿用。
- 图标和徽标另设大小、重力、偏移或布局方向时，按源有效图标盒和偏移放置。

## 原因

主题属性和组件样式各自解析。混用两代默认值会改变栏高、标题层级和导航项选中态，宽于图标的宿主会把徽标推离图标。 应用资源目录没有横屏覆盖时，主题父链仍可从库或平台的方向及最小宽变体取值。只保存竖屏常量会让横屏栏和标题超高。

## 做法

1. 沿当前 Toolbar 的 Context、窗口 ActionBar 的实际主题或底栏的主题，定位 actionBarSize、toolbarStyle、titleTextAppearance 或 bottomNavigationStyle，再应用布局与代码覆写。高度或标题引用沿父链落到库或平台同名尺寸时，取合并资源中的各限定值；应用资源没定义时从已选依赖版本及实际平台父主题补齐。 栏高和标题逐键按同名资源选择，发现只为其中一项加方向分支时，把另一项的 land/sw 同时接到实际配置。
2. 命中参考中的框架 Material、AppCompat 或 MaterialComponents 分支时，使用共享的同名尺寸资源承载 base、horizontal 和主题覆写，单独在运行时选择 sw 档并让它优先于方向档；源码字号为 dp 时目标用 vp，为 sp 时用 fp。Material3 浅、深或动态主题命中库的小型栏且无覆写时，用 64vp，标准小型 Toolbar 标题用 TitleLarge 的 22fp、常规字重和有效浅深文字色，样式覆写逐栏取实际值。
3. 未另设内距的 Material3 Toolbar 给内容保留 16vp 逻辑起始 inset。挂导航图标时，以导航按钮外盒结束位置和有效 inset 中较靠末端的一处为基准，再应用源标题边距，单独保留图标在按钮外盒内的实得 inset。自定义导航盒或标题居中时按源有效布局。
4. 底栏沿有效 itemTextAppearance 和选中可见规则还原标签。源 itemTextAppearanceActiveBoldEnabled 为 true 时只给可见的选中标签加粗，关掉则按源有效样式与库的非加粗分支。源使用默认图标尺寸的 Material3 底栏时以 24vp 图标盒锚徽标，默认上末端按逻辑方向对齐，保留源指示器和实际偏移。

## 可选检查

- 自己写脚本核本次各页栏高和标题字号字重引用，只看差异。分别量带与不带导航图标的标题起点，并切换底栏选中项核标签与徽标相对图标的位置。
- 自己写脚本列出各栏实际引用的尺寸键和所需的方向覆盖，核手机横屏与 sw 达到阈值两支各自的标题字号和栏高。

来源支持：3 张卡 · 3 次迁移 · 3 个应用

## 来源（按需复核）

- [case-6d63b644ee5d30db83f4](../../../store/cases/case-6d63b644ee5d30db83f4/ddcd8864bda1e51dc2c723173453a36369b2f6aa0e3e59ad80302717e5926fae.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`ddcd8864bda1e51dc2c723173453a36369b2f6aa0e3e59ad80302717e5926fae`
- [case-a3dc4d0187d7ddc456e8](../../../store/cases/case-a3dc4d0187d7ddc456e8/f859e7871c0c6c7b9d5e869a46ae4f3510862fa498179e0840d4b2f955a32599.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`f859e7871c0c6c7b9d5e869a46ae4f3510862fa498179e0840d4b2f955a32599`
- [case-db3da49c14f06085f3b8](../../../store/cases/case-db3da49c14f06085f3b8/c679bb6c86541e5f34f87ce8cdf2a5916c70d1427e62bba1d5228300a4ad8967.json) · 结论：diagnosis, recommendation:3, recommendation:6
  卡片版本：`c679bb6c86541e5f34f87ce8cdf2a5916c70d1427e62bba1d5228300a4ad8967`
