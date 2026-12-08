<!-- lesson-c714c1bbfe8e933e9d1f · 由 lesson-fde79829831c2269e925 那组卡重新归并 · 改写库里的 lesson-c61ac79c7db81729a544 -->

# Compose 用排版溢出控制正文折叠：实宽测两次高度，Text 自然排版，保留 Clip、行内链接和可切换按压态

## 何时使用

把 Compose onTextLayout 与 maxLines 驱动的折叠正文迁成 ArkUI Text、从页面抽取共享正文，或复核已经登记的字符数近似时。

## 适用情境

源 Text 按 didOverflowHeight 或以纵向截断为条件的 hasVisualOverflow 决定展开入口，maxLines 在限行与不限行间切换；目标使用文本长度阈值或用测得高度钉住 Text。正文可能有 URL 注解、外层 enabled toggleable、显式 tonalElevation 或 animateContentSize。

## 例外与边界

- 源用 hasVisualOverflow 且宽度也能独立溢出时，要把横向溢出计入原条件，双高度比较只回答纵向溢出。
- 源未设 overflow 且目标 Text 省略 textOverflow 时两端默认 Clip；源显式 Ellipsis 时按源配置限定行数和省略位置。
- 用于两次测量的是单一的实际排版样式；若行内 run 改变字号、字重等度量，须按相同富文本布局判定，不能把整段降成单一样式测量。

## 原因

正文是否溢出取决于真实行宽与排版约束，字符串长度不表达字体、语言和换行；重复使用近似的页面组件会一并漏掉文本加工、折叠裁切和交互。测量输出本身不是组件的显示高度。

## 做法

1. 源用 onTextLayout 溢出值驱动折叠而目标按字符数猜测、固定 Text 高度或整段纯文本时，从源排版与加工调用重建共享正文，并让页面调用它；逐项落地排版判定、overflow、链接、容器色和交互，临时近似分别登记。
2. 待实际正文内容宽确定后，使用 API 12+ 的 UIContext.getMeasureUtils().measureTextSize，按 Text 的字体、字号、字重、行高、字距、断行设置和同一宽度分别测不限行与 maxLines=N 的高度，前者大才显示展开入口。onAreaChange 读到的 vp 可直接传 constraintWidth，若取的是带内距和边框的 Text 外宽则先扣除这些尺寸；宽度、正文或排版参数变化时重算，测量没有返回有效值时先保留待核状态。
3. Text 高度交给实际排版，由 maxLines 切换限行与不限行；源未设 overflow 时用默认 Clip，显式设省略时使用对应枚举设置。若源还有尺寸过渡，把尺寸变化放在外层裁剪容器，测量值只服务溢出判定；先在该上下文验证目标过渡。
4. 源用 URL 注解时，按同一识别规则和原顺序生成 Text 内的普通 Span 与链接 Span，给链接源端的颜色和下划线，并在 Span.onClick 打开对应 URL；保持原来的展收条件。
5. 源 toggleable 仅在可展开时 enabled 的，只有该分支给可点击外层设按压层，pressed 和 normal 成对写实际静止态；源 Surface 用 surface 色与 tonalElevation 时，按已启用的主题 tonal elevation，用同一主题的 surface、surfaceTint 和累加 elevation 计算色值，其他颜色按源自身值。
6. 占位复核先用最小编译或运行验证测量候选，在新测量成立后才移除登记；抽出的共享正文需要覆盖原页面的裁切、点链接及展开路径。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 Material3 material3-android 1.2.0、1.4.0-alpha17、1.5.0-alpha08；Compose ui-text-android 1.7.0、1.8.3；animation-android 1.8.3、1.10.3、1.12.0。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔标题 / 适用情境 / 做法第 1、3 步〕Compose Material3 Text 不传 overflow 时默认 Clip，字符串与 AnnotatedString 重载均将 maxLines 和 onTextLayout 传给基础文本布局；TextLayoutResult.didOverflowHeight 检查 didExceedMaxLines 或实际多段落高度，hasVisualOverflow 还包括 didOverflowWidth。
- 〔做法第 2 步〕ArkUI Stage API 12 起可用 UIContext.getMeasureUtils(): MeasureUtils 调用 MeasureUtils.measureTextSize(options: MeasureOptions): SizeOptions，MeasureOptions 从 @kit.ArkUI 导入；返回宽、高为 px，参数异常或计算失败时文档说明可能返回 undefined。
- 〔做法第 2 步 / 例外与边界〕MeasureOptions 的 constraintWidth?: number | string | Resource 默认单位 vp，百分比字符串无效，省略宽度按单行测；maxLines?: number 未设时不限行，指定正行数时超出的行不计入高度；接口接收整段 textContent 及整段度量参数，文档示例以限行和不限行高度比较判断截断。
- 〔做法第 2 步〕通用 onAreaChange(event: (oldValue: Area, newValue: Area) => void): T 自 API 8 起报告布局区域，Area 的宽高为 vp；通用尺寸的 width、height 包含 padding 和 border，内容宽是扣除左右内距与边框后的宽度。
- 〔做法第 3 步 / 例外与边界〕TextAttribute.maxLines(value: number): TextAttribute 与 textOverflow(options: TextOverflowOptions): TextAttribute 自 API 7 起支持；Text 默认折行，未设 textOverflow 时默认 Clip，Clip、None 与 Ellipsis 需配合 maxLines，Marquee 分支不受 maxLines 限制且有独立约束。
- 〔做法第 3 步〕通用 height(value: Length): T 未设置时由组件内容及布局约束决定，固定高度时 Text 的 maxLines 改变可排版行数但固定框高仍由 height 控制。
- 〔适用情境 / 做法第 3 步〕Compose Modifier.animateContentSize 在已测内容尺寸变化时，让外层从旧尺寸动画至新尺寸并 clipToBounds，内层立即按新尺寸布局；未另设动画时默认 spring，未另设 alignment 时内容靠 TopStart。
- 〔做法第 4 步〕ArkUI Text 内的 Span 支持 onClick(event: (event: ClickEvent) => void): T 及文字 decoration，作为行内文本排版；Span 没有独立尺寸，点击事件的 target 无效。
- 〔做法第 5 步〕Material3 Surface 的当前背景色等于 colorScheme.surface 且主题启用 tonal elevation 时，按 LocalAbsoluteTonalElevation 累加的海拔算 surfaceColorAtElevation；海拔为 0 时返回 surface，其余按 ((4.5 × ln(elevation + 1)) + 2) / 100 的 alpha 将 surfaceTint 合成到 surface，其他背景色保留原色。
- 〔做法第 5 步〕ArkUI stateStyles(value: StateStyles): T 自 API 8 起有 pressed 与 normal，分别表示按下和无状态。
- 〔做法第 5 步〕鸿蒙 API 23 的通用容器在 stateStyles 仅为 pressed 写入 backgroundColor、normal 缺该属性值时，设备上松手仍显示按下底色。
