# 普通 TextView 未设字色或相邻行各有覆盖时，按各自有效字阶落浅深文字资源

ID：`lesson-a81ede8dc0655d166dd8` · 版本：9

[本主题](index.md)

## 何时使用

源普通 TextView 或 AppCompatTextView 未写 textColor、textAppearance 和自定义 style，而目标 Text 留系统字色或从旁边显式黑字、EditText 抄色时适用。 源 `android:Theme.Holo*` 的 TextView 只给 textAppearance 或靠默认 style，EditText 没有覆盖 hint；目标把主题主次提示色写成白或半透明白、从旧组件注释复制近似值，或把显式白绑到主题主色时适用。 源 Text 传命名排版或语义色，目标按标题或正文名字复用异值资源。Material Text 或 Icon 未传颜色却套系统色、品牌色，BasicTextField 未传 textStyle 却用了 Material 字号，或只用 enabled 表示源显式文字 alpha。Android TextView/EditText 的 XML 省略 textSize 或 textColor，而目标沿用邻控件字号、把目标现有硬编码当源值，或把一组输入框写成统一灰色时也适用。 复用列表行只看 XML 节点本身、忽略其 style 的 maxLines 或将显式 lines 转成仅 maxLines 后，也按当前控件的有效覆盖链补全。 单独指定 ?android:attr/textAppearanceMedium 等而目标只迁字号、沿用主文字色时，按实际 TextAppearance 同时展开色阶。 常见的具体错样是 AppCompat 或框架 Material 的普通 TextView 沿未覆写 Small 字阶，目标却给它绑了跟 EditText 相同的主文字色。

## 适用情境

用于规格解析和 ArkUI 实现。先从当前调用及其宿主确定各状态和深浅配置的有效值，再落实文字与图标属性。

## 例外与边界

- 项目包装、应用内主题、调用实参和 Material3 TextField 等有装饰组件按各自实际覆盖链。显式 `Color.Unspecified` 的 Icon 保留源图而不强制着色。已有效果等价的资源绑定时沿用。
- 控件 XML 省略属性而代码、style、局部主题或父主题另设时，按该实例的有效覆盖值，已等效绑定者沿用。

## 原因

同名色阶和标题语义只标识用途，当前组合、排版样式和状态表达式才决定实际颜色、字号与透明度。错绑会让层级、品牌色和禁用态显示偏离。XML 缺项仍可能由控件默认 style 的 textAppearance 或主题属性补齐。猜定字色会丢失深浅和状态切换。 普通 TextView 默认外观和 EditText 默认字色走不同链，Small 解析到次文字色时误用主色会使正文整体偏重。

## 做法

1. 先按实际 import、XML、代码、style 和 textAppearance 分出显式值、命名字阶与由默认样式补齐的项。父链止于 android:Theme.* 时，余项回 Android SDK `platforms/android-<api>/data/res` 读有状态的实际资源，再写规格和资源键。Compose 从调用及最近的内容提供者取有效 Typography、字号、明确覆盖的行高和字距，绑定 `float.json` 的同值 fp 项，缺项补齐或按约定报缺项。 Android 普通 TextView 缺字色而目标要套主色时，先展开 textViewStyle 及其 textAppearanceSmall，EditText 从 editTextStyle 单独解析。框架 Material 与 AppCompat 未覆写的常规手机分支分别按第 6、7 步。 同一行模板、同一适配器或相邻实例有的显式写色、有的省略时，分别展开每个实例的覆盖链，省略项命中默认 TextView 外观时也给目标 Text 绑定对应主题色。
2. Material3 Text 先取显式 color，再取有效 style.color，二者未指定才取最近的 LocalContentColor。图标有显式 tint 时取其有效主题值，省略 tint 时 M2 Icon 取宿主 LocalContentColor 并使用该处 LocalContentAlpha，M3 Icon 取宿主 LocalContentColor。
3. 文字用 `Text.fontColor`，需统一填色的 SVG 图标用 `Image.fillColor`，两者按实际颜色匹配深浅及状态资源，缺同值项时补齐或按约定报缺项。SVG 有路径需保留不填色且当前填色 API 会覆盖时，用保留这些路径的着色资产。
4. 源文字显式 `copy(alpha = …)` 时按可用和禁用各自取值，基色完全不透明且无额外叠乘时，可给文字 `fontColor` 并设状态 `opacity`，基色已有 alpha 时用按状态替换 alpha 的色值。交互的 `enabled` 单独按原回调契约绑定。
5. Foundation BasicTextField 没传 textStyle 时，TextInput 编辑文字用 `fontSize('14fp')`、`fontColor(Color.Black)` 和系统默认字体，浅深均为黑色。源给了 textStyle 或包装覆写时，依其实际字号、色与字体映射。
6. Holo 无应用覆盖时，大和中字阶用 textColorPrimary，小字阶和普通 Widget.TextView 缺省用 textColorSecondary；只在 hint 未直接声明且有效样式沿主题时用提示色。主题浅深与状态按参考绑定 Text.fontColor 或 TextInput.placeholderColor，显式白色仍用 #FFFFFFFF 独立资源或 Color.White。框架 Material 和 AppCompat 的常规、无覆写手持基线则 Large 22fp/主色、Medium 18fp/次色、Material.Small 或对应库 Small 为 14fp/textColorTertiary；手表或实例有覆盖时取实际值，保留 Span 对基色的覆盖。 框架 Material 和 AppCompat（含 DayNight.DarkActionBar 的内容区）常规手持主题的普通 TextView 若沿框架 Widget.TextView 的 Small，且 textColorTertiary 仍指向 Material 次文字色资源，浅绑定 #8A000000、深绑定 #B3FFFFFF；字号未另设时取 14fp，显式字号仍保留。应用改字阶、主题三级色或直接写色时按有效资源取色。对半透明文字保留原 ARGB 和覆盖状态。
7. 源 EditText 没有直接字色且命中 AppCompat 的 Material 编辑样式时，逐字段解析 editTextColor 到有效文本色。该编辑样式未被应用覆盖时，基线 AppCompat Light 的启用态默认值为 #DE000000，Dark 为 #FFFFFFFF，DayNight 白天用 Light、夜间用 Dark。实际主题或状态有覆盖时用覆盖色，在目标 TextInput.fontColor 绑定对应基础、深色及状态资源，保留半透明值。
8. Android TextView 的 style 或实例有 maxLines 时，绑定有效上限和源适用的字体、行高、字距。源 lines=N 且高度由行数决定时，API 22 起同时设 Text.minLines(N) 和 maxLines(N)；低版本用按有效字体与行高计算的行盒保留最小高度，并用 maxLines(N) 保留截断上限。源仅有 maxLines 时不给单行标题补空行。

## 可选检查

- 本次多个槽用了主题键时，自己写脚本对比源样式→配置及状态的有效值→实际资源值，只核差异。未显式 tint 的图标复核其宿主，禁用文字单核点击和亮度。
- 与源浅深截图核同屏未声明文字外观的普通文本和编辑文本，分别验证有效色阶与字号。

来源支持：14 张卡 · 7 次迁移 · 6 个应用

## 来源（按需复核）

- [case-035a088f7930911f5cc9](../../../store/cases/case-035a088f7930911f5cc9/c27589f28c53781e7afb60eba5f006511404fe6e10bde338f17a583ace7e3fe9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c27589f28c53781e7afb60eba5f006511404fe6e10bde338f17a583ace7e3fe9`
- [case-29fdf1fe3faadb5933b9](../../../store/cases/case-29fdf1fe3faadb5933b9/7e89a2a29280e57f4b1930d3be3e5cf0ef1d7b50676e2d240862c6794865b214.json) · 结论：diagnosis, recommendation:4
  卡片版本：`7e89a2a29280e57f4b1930d3be3e5cf0ef1d7b50676e2d240862c6794865b214`
- [case-40b9281a2c93eda1c790](../../../store/cases/case-40b9281a2c93eda1c790/9cc0a2a0ff4d089d6f237b75d7db454c395cd5dce33dc97c1a03c8f4d14dfa07.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`9cc0a2a0ff4d089d6f237b75d7db454c395cd5dce33dc97c1a03c8f4d14dfa07`
- [case-47b9e1107e4e4ecd40bd](../../../store/cases/case-47b9e1107e4e4ecd40bd/87b0c345ca3fa21bf70b01c74e3a2714a0880c4a2e5531942fe4d81a24d85b98.json) · 结论：diagnosis, recommendation:2
  卡片版本：`87b0c345ca3fa21bf70b01c74e3a2714a0880c4a2e5531942fe4d81a24d85b98`
- [case-64a967d716ed18688332](../../../store/cases/case-64a967d716ed18688332/ca7bfbe7434eda2cf305ccfefcdcb5447cbdd6a9fd3090899a3b3d48d9f6ff2e.json) · 结论：diagnosis, recommendation:1, recommendation:3
  卡片版本：`ca7bfbe7434eda2cf305ccfefcdcb5447cbdd6a9fd3090899a3b3d48d9f6ff2e`
- [case-701f2e2280bcc31423bd](../../../store/cases/case-701f2e2280bcc31423bd/f3ba6e8fd8e3b02acb710d8e9c4e889fa2e3cfd632ab2397ed300b3104f1c6c7.json) · 结论：diagnosis, recommendation:4
  卡片版本：`f3ba6e8fd8e3b02acb710d8e9c4e889fa2e3cfd632ab2397ed300b3104f1c6c7`
- [case-784ba4ab52f98f7156b6](../../../store/cases/case-784ba4ab52f98f7156b6/4dadc2a29166ec34c2d95e895727d71c2b35c547fb4a45b745dabb5e89d47ed5.json) · 结论：diagnosis, recommendation:1
  卡片版本：`4dadc2a29166ec34c2d95e895727d71c2b35c547fb4a45b745dabb5e89d47ed5`
- [case-85baa9234cc4f4798784](../../../store/cases/case-85baa9234cc4f4798784/1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`1243dc28f5a4e89619d55835bc7a7b43cb63a97563ee91bef4b9ea9ed506757a`
- [case-8ec9b17b9de9183f6d89](../../../store/cases/case-8ec9b17b9de9183f6d89/d013c1695e2d6ad2b873e6f8a3b10630d8ecb7249e11b7e809a1880e7e50e264.json) · 结论：diagnosis, recommendation:2, recommendation:4
  卡片版本：`d013c1695e2d6ad2b873e6f8a3b10630d8ecb7249e11b7e809a1880e7e50e264`
- [case-9ec2a14cbd1df18e3620](../../../store/cases/case-9ec2a14cbd1df18e3620/c255ebcbedb756457733a07005af242eaf3f9e63560661c2b1ecc0acec7de0c9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`c255ebcbedb756457733a07005af242eaf3f9e63560661c2b1ecc0acec7de0c9`
- [case-d54a9506e30031090325](../../../store/cases/case-d54a9506e30031090325/86a488ddb6c31e5655996133c63edcc32569e729e74e510755e2f806ac20fae1.json) · 结论：diagnosis, recommendation:2, recommendation:3, recommendation:4
  卡片版本：`86a488ddb6c31e5655996133c63edcc32569e729e74e510755e2f806ac20fae1`
- [case-e6fd5f0c4d37710c1d97](../../../store/cases/case-e6fd5f0c4d37710c1d97/1a35da48a7e70d948e47b59d418531da3855775e938ecc8feefef7596b5e3741.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`1a35da48a7e70d948e47b59d418531da3855775e938ecc8feefef7596b5e3741`
- [case-ed8b01a83bca9f70218f](../../../store/cases/case-ed8b01a83bca9f70218f/89421e3e5a72a2c844dc265044e86267d70a2e8a32d19b7d3e344b71719f3611.json) · 结论：diagnosis, recommendation:2
  卡片版本：`89421e3e5a72a2c844dc265044e86267d70a2e8a32d19b7d3e344b71719f3611`
- [case-f103fbdcad4e6eeb7569](../../../store/cases/case-f103fbdcad4e6eeb7569/5d706aafc0da45514a48a3782137ff1793911c77a2acd5a116101a82ec0d0ba3.json) · 结论：diagnosis, recommendation:3, recommendation:5
  卡片版本：`5d706aafc0da45514a48a3782137ff1793911c77a2acd5a116101a82ec0d0ba3`
