# 编译修复只改报错定位的行与符号，不以删掉功能或语义不同的替代换取通过；必须整文件重写时逐段对照上一版，未报错的写法原样保留

## 何时使用

编译修复阶段，为修某条编译错误决定局部修改还是整文件重写时

## 适用情境

修复循环用 here-string 或 Write 整文件重写页面来处理导入导出、@Entry 等报错，文件里还有未被报错的组件用法（页签 builder、状态绑定、导入等）。或报错只涉及某个导入或符号，修复者考虑把相关功能块（如自绘趋势图）整体换成占位以通过编译。“报错定位的符号”包括它的声明处：报属性不存在、而这个字段确实属于源端模型时，在目标的数据类声明里补上字段也算定位内的修改，不改用名字相近但语义不同的字段。也包括报错来自调用了 SDK 不存在的参数字段（如在 AlertDialog 参数里写自定义内容 builder），修复者准备删掉该字段连同其中承载的控件。也包括编译报某 API 在当前上下文不受支持（如服务卡片页不支持通用尺寸事件），删掉该调用后能编译但行为退化（取不到尺寸、状态永不赋值）。 也包括报错指向 SDK 中不存在的 API（如映射给单调时钟的 Web API），修复者准备换成语义不同的替代（如会随校时跳变的墙钟）。也包括报错指出枚举没有某成员（如 FontWeight.SemiBold），修复者准备按名称就近批量替换成相邻成员（如 Medium）。也包括类型不符的报错（如 Resource 不能赋给只收 string 的 PopupOptions.message），修复者准备把本地化资源换成枚举名、原始标识等字面串。 也包括修复者按类比把同一改法扩散到没有报错的文件（“潜伏同型”），或以“未检索到某关键字”推断某类写法不受支持。“未报错的写法原样保留”只管编译修复这一步的改动范围，不等于这些写法运行正确：例如 stateStyles 的状态值写成属性键值对象能编译、页面一渲染就崩，这类运行期问题按运行表现另行修正，不拿本条拦着不改。

## 原因

整文件重写时顺手换掉未报错的写法，会引入新的编译错误或行为变化；修复者只盯着原报错，新错误被当成原问题的延续，一直拖到交付。来源中为修导入导出错误重写主页，把未见报错的 @Builder 页签改成不存在的 { title } 重载，构建因此在生成结束时仍失败。又一应用中构建修复者看到的日志只报 '@kit.ArkUI' 未导出两个 Canvas 相关类型，却把整个 Canvas 趋势图换成文字点列，规格要求的 15 日折线随之消失，直到用户返修才重建。第三个应用里，修复者为消除 AlertDialog 不存在的 builder 字段引发的连锁错误，把警告文本降成 message，同时删掉了“不再提示”复选框及其偏好写入，只留注释待后续切片回补；它自己也判断真正对等的是自定义弹窗，截至观察截止复选框仍缺失。删掉承载行为的调用后，若注释与文件头仍声称该行为存在，后续读者会以为功能完整，退化被掩盖到运行时。第四个应用里，编译门把找不到的单调时钟换成墙钟，只把差异作为缺口上报，主线程也只记入遗留披露，帧计时语义一直错到返修。另一应用的编译门只收到一处 stateStyles 报错，修复者却按类比把未报错的同型文件也改成键值对象写法，编译放行而页面运行即崩；事后该文件的原写法被证实可编译可运行。

## 做法

1. 只改报错指向的行和符号；必须重写时先与上一版逐段对照，未报错的组件用法保持原样，确需改动的先按 API 签名或编译器重载提示确认可用形态。
2. 报错只指向导入或单个符号时，修正导入（如改用全局可用的类型）并保留功能；确需降级时回写规格、把对应验收保持未完成，不以占位替换后报告通过。
3. 报错指向不存在的 API 字段时，改用能承载同一内容的可用 API（例如用自定义弹窗承载复选框），而不是连内容一起删掉；替换缺失的 API 或枚举成员时，按原调用注释与规格写明的语义在本地 d.ts 中检索候选并读完声明，包括属性方法是否另接受数值、字符串等能精确表达原值的形式（如 fontWeight 接受 100～900、间隔 100 的数值，600 合法；不合范围或间隔的数值编译能过，运行时按默认 400 处理），不按名称就近换成相邻成员；只剩语义不同的替代时不在门内落地，作为决策缺口回报，由主线程在生成期补查修正，不只记入遗留披露；只能临时降级时按占位规则登记丢失的控件与写入、回补位置，并在报告中列为行为差异。
4. 确需删除承载核心行为的调用时，同步改掉仍声称该行为存在的注释与文件头，把行为退化和可替代的平台 API 列为待修项回报，不以“编译通过”收口。
5. 类型不符时只转换类型、不换数据来源：Resource 赋给只收 string 的字段时，用 resourceManager.getStringSync($r(...).id) 一类写法取当前语言的字符串，或改用接受 Resource 或自定义 builder 的重载；不以枚举名、rawName 等字面串代替本地化文案。要以“源端本来如此”解释改动时，先回读对应源码。
6. 不把修复按类比扩散到没有报错的文件；基于“未检索到关键字”得出的推断先用一个未报错的同型文件反证。UI DSL 的替代写法在编译门报告里列为需打开页面验证的项。
7. 报“某类型上不存在某成员”时，不用本地接口加类型断言（如 as Object as 接口）换通过：强转不会在运行时补出成员，调用即抛 TypeError。在 .d.ts 里按整个类体确认成员声明在哪个类（同一文件可含多个类，不凭固定行数的 grep -A 窗口下结论），改调那个类的实例；接手别人写的强转时同样回声明核对，不以注释里“运行时有该方法”为据。
8. 为补某个类型上缺的属性（如 ApplicationContext 没有 config）时，另取一个有该属性的引用只用来读，原变量、字段和经它发出的调用不动：整体改声明类型或取值对象，会让一行没改的调用换接收方，两种类型的同名成员作用级别可能不同（如两级 Context 的 setColorMode），这就是语义替换。

来源支持：16 张卡 · 已知 9 次迁移（部分未记录） · 已知 9 个应用（部分未记录）

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-13（提交 66aca759）；安卓 android-36.1 的源码；androidx.compose.ui:ui-text-android 1.10.4。和具体应用无关，直接用，不用再查；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔做法第 3 步〕Text 的 fontWeight 传 number 时合法取值是 100～900、间隔 100，不设时为 400；传超出范围或不合间隔的数值（如 650）时按默认 400 处理（带 options 的重载里，不合间隔的值在 enableVariableFontWeight 为 true 时按传入值）；string 只认数值字符串和 "bold"、"bolder"、"lighter"、"regular"、"medium"
- 〔做法第 3 步〕ArkUI FontWeight 枚举各成员的实际字重：Lighter 100，Normal 与 Regular 400，Medium 500，Bold 700，Bolder 900；没有对应 300、600 的成员
- 〔做法第 3 步〕安卓 Compose 的 FontWeight 命名常量对应的数值：Thin 100、ExtraLight 200、Light 300、Normal 400、Medium 500、SemiBold 600、Bold 700、ExtraBold 800、Black 900
- 〔适用情境 / 做法第 3 步〕java.lang.System.nanoTime() 只用于量经过的时间，起点任意、与系统时间和墙钟无关；在安卓上它不计深度睡眠的时间
- 〔适用情境 / 做法第 3 步〕systemDateTime.getUptime(timeType, isNanoseconds) 返回自系统启动以来经过的时间：TimeType.STARTUP 含深度睡眠，TimeType.ACTIVE 不含；isNanoseconds 不传时为 false，返回毫秒，传 true 返回纳秒
- 〔适用情境 / 做法第 3 步〕systemDateTime.getTime(isNanoseconds) 返回自 Unix 纪元到当前系统时间经过的时间（isNanoseconds 不传时为 false，单位毫秒），取的是系统时间，不是自启动起算的单调计时
- 〔做法第 6 步〕StateStyles 的 normal、pressed 等状态字段在声明里是 any 类型，状态值写成什么形式类型检查都不拦
- 〔做法第 6 步〕stateStyles 的状态值写成属性键值对象（如 pressed: { backgroundColor: $r(...) }）时编译通过，页面渲染时崩溃，报 TypeError undefined is not callable，位置在 $r( 所在列
- 〔做法第 6 步〕同一 .ets 文件只有一个 @ComponentV2 struct 时，stateStyles 引用本组件的 @Styles 方法（pressed: this.<方法名>）能编译，页面打开、长按都不崩；文件里有两个 @ComponentV2 struct 时，同样的引用编译报 10905203，而以点号开头的内联样式块（pressed: { .backgroundColor(...) }）能编译并正常打开
- 〔做法第 7 步〕UIContext 本身没有 openCustomDialog、closeCustomDialog：它们声明在同一文件的 PromptAction 类上，经 UIContext.getPromptAction(): PromptAction（API 10 起，组件里用 this.getUIContext() 取 UIContext）拿到实例后调用。用 ComponentContent 的签名是 openCustomDialog<T extends Object>(dialogContent: ComponentContent<T>, options?: promptAction.BaseDialogOptions): Promise<void> 和 closeCustomDialog<T extends Object>(dialogContent: ComponentContent<T>): Promise<void>（API 12 起）；类型从 '@kit.ArkUI' 导入（ComponentContent、PromptAction、promptAction）
- 〔做法第 7 步〕@ohos.arkui.UIContext.d.ts 一个文件里声明了 UIContext、PromptAction、Router、OverlayManager 等许多类；HarmonyOS 6.1.0 的这份声明里，openCustomDialog 距 PromptAction 的类声明行超过 200 行
- 〔做法第 7 步〕ArkTS 的类型转换只有 as T 写法；迁移适配规则写明错误的类型转换会导致编译时错误或运行时抛 ClassCastException
- 〔做法第 7 步〕经 as Object as <本地接口> 把对象强转成它并未实现的接口、接口里声明了对象上没有的方法时，编译通过，运行到调用这个方法才报 TypeError: undefined is not callable，应用崩溃
- 〔做法第 8 步〕属性 config: Configuration 声明在 UIAbilityContext（API 9 起）、AbilityStageContext、ExtensionContext 上，ApplicationContext 和基类 Context 没有这个属性；Context.getApplicationContext(): ApplicationContext（API 9 起）从任一上下文取应用级上下文
- 〔做法第 8 步〕setColorMode(colorMode: ConfigurationConstant.ColorMode): void 有两级：ApplicationContext 的（API 11 起）设整个应用，UIAbilityContext 的（API 18 起）设单个 UIAbility，生效优先级是 UIAbility > 应用 > 系统；枚举值 COLOR_MODE_NOT_SET（-1）、COLOR_MODE_DARK（0）、COLOR_MODE_LIGHT（1），ConfigurationConstant 从 '@kit.AbilityKit' 导入；都要在页面加载完成后、在主线程调用
- 〔做法第 8 步〕卡里鸿蒙模拟器上，应用运行中经 UIAbilityContext.setColorMode 从固定深色或浅色设回 COLOR_MODE_NOT_SET 后，应用不跟随系统深浅色，重启应用才恢复；经 getApplicationContext().setColorMode 设回 COLOR_MODE_NOT_SET 时，切换系统深浅色应用跟随
