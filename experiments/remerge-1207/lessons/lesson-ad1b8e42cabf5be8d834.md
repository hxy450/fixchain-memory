<!-- lesson-ad1b8e42cabf5be8d834 · 由 lesson-af15c43279110b3b7692 那组卡重新归并 · 新建 -->

# 源端文字 Toast 已列入统一入口的替换清单时，先导出公共门面，再按批替换直调与页内提示并核到归零

## 何时使用

执行已批准的统一 Toast 计划，正在拆分业务批次、移动页面或弹层控制器、下沉公共工具，或准备做全量收口时。

## 适用情境

Android 业务经公共工具或 Toast.makeText(...).show() 发出文字提示，已批准的替换清单要求这些调用统一走公共门面并在对应业务完成时归零。ArkTS 页面或控制器仍直调平台接口、经各自的 helper 绕过公共入口，或用状态和定时器驱动页内 Text 来充当同一则瞬时提示。

## 例外与边界

- 源端本身使用页内校验文字、自定义 Toast 视图或带操作的 Snackbar 时，保留各自的承载和交互，按源端契约迁移。
- 已接入计划指定门面的调用保持原有接线，门面内部承接显示的底层调用计入公共适配，业务侧豁免以计划已批准的具体调用点为限。

## 原因

页面搬迁保留现有调用链，局部实现会随页面进入新模块。独立的替换清单如果没有绑定门面的交付路径和逐批验收项，业务提示就会继续分散，统一的文案、时长和去重策略无法经过同一个入口。

## 做法

1. 从获批替换清单对上源端公共工具或 Toast.makeText(...).show() 的文字提示。目标侧仍从业务直调平台、经局部 helper 发出该 Toast，或让页面用状态和定时器显示同一则 Text 提示时，把这些调用点纳入本批替换。
2. 开工前把获批替换清单逐行写进相应批次的检查项，为统一 Toast 写明负责批次、门面文件和导出路径、业务替换范围及归零判据。审计或计划回执截断时，按标题补读公共能力目标和替换清单再动手。
3. 先在各调用方共同依赖的底层模块实现或接通薄门面，把已批准的文案、时长和去重策略放进去。已有或指定的底层适配由门面调用，未指定后端且为 Stage 模型 API 10 及以上的界面提示时，由调用方传入承载该提示的 UIContext，门面通过 getPromptAction().showToast 显示文字。
4. 门面供其他模块使用且放在 HAR 时，从该模块 oh-package.json5 的 main 所指定的入口导出（默认 Index.ets），调用方声明依赖后从包名导入。
5. 移动页面或控制器时在原触发分支改用门面，保留该处的文案、时长档位及调用条件，删除只为仿 Toast 存在的页内状态、计时器和 Text。清单内已有 openToast/closeToast 配对时，经门面保留异步取得 ID 和按 ID 主动关闭的能力。
6. 自己写脚本批量查本批业务源码及最终全量范围，只看脚本报出的绕行点，包括模块级或 UIContext 的 Toast 调用及其别名、局部 helper 和仍由页面状态与定时器驱动的 Toast 文本。逐行记录清单结果，确认门面已可供业务调用，且业务绕行已归零或剩余命中均有已批准豁免，Toast 行才通过。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

已核实的平台事实（核实时用的是 HarmonyOS 6.1.0（API 23，SDK 6.1.0.105）；OpenHarmony 文档 master 2026-12-05（提交 83bf7994）；安卓 平台源码 android-36.1。和具体应用无关，可以直接用；其中的默认值只在应用自己的主题、样式、清单和代码没有另设时成立，应用有没有另设要到应用里看）：
- 〔适用情境 / 做法第 1 步〕Android 的 Toast.makeText(Context context, CharSequence text, int duration) 和 Toast.makeText(Context context, int resId, int duration) 分别用文本和字符串资源创建标准文字 Toast，资源重载先解析字符串，调用 Toast.show() 发起显示。
- 〔做法第 1、6 步〕模块级 promptAction.showToast(options: ShowToastOptions): void 自 API 9 起显示文字 Toast，自 API 18 起弃用，直接调用时可能遇到 UI 上下文不明确。模块可通过 import { promptAction } from '@kit.ArkUI' 引入，也在 @ohos.promptAction 中声明。
- 〔做法第 1、6 步〕旧模块用 import prompt from '@ohos.prompt' 或 import prompt from '@system.prompt' 时，prompt.showToast(options: ShowToastOptions): void 都显示文字提示。前者自 API 8 起可用并自 API 9 起废弃，后者自 API 3 起可用并自 API 8 起停止维护。
- 〔做法第 1、3、6 步〕Stage 模型自 API 10 起可通过 UIContext.getPromptAction(): PromptAction 取得绑定该 UI 实例的对象，通过 PromptAction.showToast(options: promptAction.ShowToastOptions): void 显示自动消失的文字 Toast，该接口不支持按 ID 主动关闭。UIContext、PromptAction 和 promptAction 均可从 @kit.ArkUI 导入。
- 〔做法第 4 步〕HAR 的类和方法由入口声明文件对外导出，默认入口是 Index.ets，oh-package.json5 的 main 可另行指定。其他模块配置 HAR 依赖后，可以按包名导入这些导出项。
- 〔适用情境 / 做法第 5、6 步〕ArkUI 在状态变量控制的 if 中构建 Text 时，节点是所在容器的子组件。状态变量变化会重算条件，命中分支变化时移除旧分支的子组件，并将新分支的子组件挂到同一父容器。
- 〔做法第 5、6 步〕Stage 模型自 API 18 起，模块级 promptAction 与 UIContext 取得的 PromptAction 都提供 openToast(options: promptAction.ShowToastOptions): Promise<number> 和 closeToast(toastId: number): void。成功打开时返回对应文字 Toast 的 ID，按此 ID 可主动关闭该条 Toast。
