# Theme.Material3 默认 FAB 没有显式样式时，按有效容器形状和配色重建浮动按钮

ID：`lesson-f7fcd7b7d77a7c6c10bf` · 版本：1

[本主题](index.md)

## 何时使用

源为 FloatingActionButton 并由 Material3 主题提供 floatingActionButtonStyle，目标基于通用圆形模板、品牌底加白图或固定深色投影。

## 适用情境

用于普通主色 FAB 及其显式小型、扩展、次色和表面分支。只把真实形状和着色绑定给按钮本体，父锚按实际布局保留。

## 例外与边界

- 源覆写 XML、style、ThemeOverlay 或运行时形状、tint、elevation 时以真正生效的配置为准。
- M2、mini、extended 或其他角色用对应变体的有效形状、尺寸和颜色，现有目标等效时沿用。

## 原因

没有 XML style 的 FAB 仍由 Material 的默认属性与局部主题覆盖层决定容器和图标。用 ArkUI 或 M2 的缺省外观会把圆角矩形画成圆形，并改变浅深对比。

## 做法

1. 从实际 FloatingActionButton 的主题默认指向和有效 style 识别普通主色分支。发现圆形或固定品牌底白图时，在实际 ArkUI 按钮使用 ButtonType.Normal，给容器和图标分别绑定生效形状、尺寸及颜色。
2. 源为参考中的标准普通主色 FAB 时，目标为 56vp 的按钮盒和 16vp 圆角，按浅深资源分别绑定 colorPrimaryContainer、colorOnPrimaryContainer 的有效值。应用覆盖主题时使用覆盖后的双模式值，源是早期比例圆角时按其实际外盒解析。
3. 按源有效 elevation 画外投影。有 6dp 可见阴影且项目以系统中级样式对齐时，Stage API 10 起用 shadow(ShadowStyle.OUTER_DEFAULT_MD)；源无阴影或已有等效的显式配置时沿用其形态和实际可见性。

## 可选检查

- 核普通态按钮盒、图标颜色、底色及锚点。若有深浅两套资源或应用覆盖，对照各自最终值。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-85baa9234cc4f4798784](../../../store/cases/case-85baa9234cc4f4798784/1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a.json) · 结论：diagnosis, recommendation:4
  卡片版本：`1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a`
