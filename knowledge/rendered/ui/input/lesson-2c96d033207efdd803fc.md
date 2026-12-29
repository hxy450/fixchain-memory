# ArkUI Slider 复刻粗轨道配窄手柄时，blockSize 短边会压细轨道：轨道大于手柄短边就自绘外观

## 何时使用

界面实现阶段，用 ArkUI Slider 同时设置 trackThickness 与 blockSize 复刻源端滑块外观时

## 适用情境

源端是 Material Slider 一类滑块，轨道（例：8dp、16dp）比手柄窄边大（例：宽 4dp 的竖条手柄）；目标打算把 trackThickness 设大、blockSize 设成窄长方形。

## 原因

ArkUI 的 blockSize 宽高不等时按较小值作滑块尺寸，trackThickness 不独立生效；例：设备实测 4vp 宽竖条手柄下设为 16vp 的轨道仍是细线，声明文件与编译看不出两者的约束。

## 做法

1. 源端轨道厚度大于手柄短边时，不靠 trackThickness 加窄长 blockSize 拼外观：系统 Slider 设为透明只接手势，轨道与手柄按源端尺寸自绘，自绘手柄的取值位置与系统手势区对齐。
2. 目标控件的视觉尺寸由两个以上属性共同决定、声明和 OpenHarmony 组件参考都没写清它们的关系且没有设备时，在交回里列为未验证项并写明是哪两个属性相互制约，不在注释里写成已实现的数值。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 com.google.android.material:material 1.5.0、1.9.0、1.11.0、1.12.0、1.13.0、1.14.0 的包内资源；appcompat 1.8.0；平台资源 android-37.2。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境〕material 1.12.0 起，Widget.Material3.Slider（Theme.Material3 系主题的默认 sliderStyle；material 1.14.0 的 Theme.Material3Expressive 系默认换成 Widget.Material3Expressive.Slider.Xsmall，下述尺寸相同）默认轨道高 16dp、手柄为宽 4dp 高 44dp 的竖条、手柄两侧与轨道间隙 6dp、末端点 4dp；1.5.0 到 1.11.0 的同名样式是 4dp 轨道和半径 10dp 的圆形手柄。布局或应用样式另设 trackHeight、thumbWidth、thumbHeight 时以应用的为准。
- 〔适用情境〕Widget.MaterialComponents.Slider（Theme.MaterialComponents 系主题的默认）在 material 1.5.0 到 1.14.0 都是 4dp 轨道、半径 10dp 的圆形手柄；布局或应用样式另设时以应用的为准。
- 〔做法第 1 步〕Material Slider 启用态的默认颜色跟主题走。Widget.Material3.Slider：手柄和已滑过轨道取 ?attr/colorPrimary（基线主题浅色 #6750A4、深色 #D0BCFF）；未滑过轨道 material 1.12.0 起取 ?attr/colorSecondaryContainer（浅色 #E8DEF8、深色 #4A4458），1.11.0 取 ?attr/colorSurfaceContainerHighest，1.5.0 到 1.10.0 取 ?attr/colorSurfaceVariant。Widget.MaterialComponents.Slider：手柄和已滑过轨道取 colorPrimary（浅色 #6200EE、深色 #BA86FC），未滑过轨道是 colorPrimary 的 24% 透明度。应用主题另设了这些属性时以应用的为准；鸿蒙侧对应用带 resources/dark 限定目录的颜色资源（$r）承载。
- 〔原因〕Slider 的 blockSize(value: SizeOptions)（API 10 起）默认值随 style：SliderStyle.OutSet 为 18×18、InSet 为 12×12、NONE 时不生效；宽高不相等时取较小值作为尺寸（SliderBlockType.DEFAULT 即圆形滑块时取较小值作圆的半径），任一值 ≤0 时取默认值；IMAGE、SHAPE 类型下内容按 ObjectFit.Cover 缩放到滑块区域。
- 〔原因〕trackThickness(value: Length) 默认 OutSet 为 4vp、InSet 为 20vp，≤0 取默认值；文档写明为保持滑块样式，blockSize 跟随 trackThickness 同比例增减，OutSet 下 trackThickness:blockSize=1:4，InSet 下 5:3。
- 〔原因 / 做法第 2 步〕trackThickness 或 blockSize 超过 Slider 组件的宽或高时取默认值；OutSet 下即使 trackThickness 没超、只有 blockSize 超过也取默认值。水平 Slider 默认高 40vp，竖直 Slider 默认宽 40vp。
- 〔原因〕slider.d.ts 里 trackThickness、blockSize 的注释没有写两者的比例、取较小值和超限回退这几条约束。
- 〔原因〕ArkUI Slider 上 blockSize 设成宽 4vp 的窄竖条、trackThickness 设 16vp 时，设备上轨道呈细线，拖动和取值不受影响。
- 〔做法第 1 步〕系统 Slider 的轨道和滑块在视觉上设为透明后，设备上仍能点按轨道、拖动和拖到两端。
- 〔做法第 1 步〕Slider 的 trackColor、selectedColor、blockColor 接受 ResourceColor（可传 Color.Transparent）；blockColor 默认 $r('sys.color.ohos_id_color_foreground_contrary')。
- 〔做法第 1 步〕Slider 没有默认 padding，但水平时左右固定留白：OutSet 各 9vp（默认滑块宽的一半）、InSet 各 6vp，设 padding 不会覆盖；竖直时上下留白 OutSet 各 10vp、InSet 各 6vp。
- 〔做法第 1 步〕进度为最小值时，SliderStyle.OutSet（默认）的滑块中心对齐滑轨端点，InSet 的滑块中心距端点半个滑轨高度。
- 〔做法第 1 步〕new Slider 参数 value、min（默认 0）、max（默认 100）、step（默认 1，取值范围 [0.01, max−min]）；onChange(value, mode) 的 value 精度由 step 决定，mode 为 SliderChangeMode.Begin、Moving、End、Click；sliderInteractionMode（API 12 起）默认 SliderInteraction.SLIDE_AND_CLICK。
- 〔做法第 1 步〕Stack 中多个节点触摸区域重叠时默认只对最上层节点做触摸测试：盖在 Slider 上方的绘制层要让下层收到手势，需设 hitTestBehavior(HitTestMode.Transparent)（自身和子节点照常响应且不阻塞兄弟节点）或 HitTestMode.None（自身不响应、不阻塞兄弟节点）。
- 〔做法第 1 步〕Slider 的 contentModifier(ContentModifier<SliderConfiguration>)（API 12 起）可自定义整个内容区，配置里给出 value、min、max、step 和 triggerChange；设置后自定义区域内的点击和滑动都不会触发 onChange，只有代码调用 triggerChange 才触发。
- 〔做法第 1 步〕blockStyle({ type: SliderBlockType.SHAPE, shape })（API 10 起）可用 Circle、Ellipse、Path、Rect 作滑块形状，大小由 blockSize 控制；文档在 blockSize 下写宽高不等时取较小值作为尺寸，没有对 SHAPE 另写例外。
