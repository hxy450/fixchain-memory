# 跨模块出现同名布局时，按页面实际装载的资源身份生成规格和快照

ID：`lesson-3b0b54ddd11a9d2f9e9c` · 版本：2

[本主题](index.md)

## 何时使用

多个模块或源码集有同名布局或同名页面类，meta 的 layout_sources 与页面实际导入的 Binding、R 或装载调用指向不同资源。也包括规格写一个所属模块，源码布局却来自另一个同名候选。

## 适用情境

用于产出和消费页面布局清单。定位锚点是实际 inflate、setContentView 或 Binding 生成类及其装载点，记录模块、资源名和当前变体。

## 例外与边界

- 页面明确装载库布局、公共模块资源或另一变体的覆盖布局时沿真实引用记载，页面类和 XML 可以属于不同模块。DataBinding 变量可以是处理器或模型类型，只有实际变量装配与 XML 类型冲突才作为分歧。

## 原因

简单文件名无法区分资源所有者与生效变体。错选一份会把别的页面区块和交互一起带到目标。

## 做法

1. 先从页面全限定类和实际装载调用找生成类全名、inflate 或已解析的 R 引用，再按构建模块命名空间及生效变体落到 XML，纠正 layout_sources 的同名错配。DataBinding 自定义类名时根据 XML 的 data class 及调用实际传入的变量类型确定绑定关系。
2. 选定后同步改 layout_sources、从这份 XML 重新合成 view.xml，并让分页规格同时写明页面模块和实际布局路径。一次错配暴露于批量解析时，自己写脚本枚举本批跨模块同名候选和装载锚冲突，只处理报出的页面。
3. 接手规格写页面时，遇到路径冲突先提交带装载锚的修正并沿已确认布局实现。源装载点仍缺时登记资源身份待定，等有锚后再用该布局的内容。

## 可选检查

- 对本次有同名候选的页面核 meta、合成快照和分页规格落在同一实际资源上，并检查没有引入错误候选特有的区块或点击。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-04bf2dcacf8602ede15e](../../../store/cases/case-04bf2dcacf8602ede15e/95388b5ab0f358b54e3e053c35b894dc84c7381770953fd5dbb5bf134d06c234.json) · 结论：diagnosis, recommendation:3
  卡片版本：`95388b5ab0f358b54e3e053c35b894dc84c7381770953fd5dbb5bf134d06c234`
- [case-356f707ace6e648548be](../../../store/cases/case-356f707ace6e648548be/c4c0e0e3fcf9bc2ed30570f839c47fb3ee15ecd05d7433d84550aade9e272c8d.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`c4c0e0e3fcf9bc2ed30570f839c47fb3ee15ecd05d7433d84550aade9e272c8d`
