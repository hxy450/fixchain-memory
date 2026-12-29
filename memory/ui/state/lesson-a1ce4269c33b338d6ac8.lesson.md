# @ObservedV2 类的单例不写 static instance = new 本类()：这样建出的实例改 @Trace 字段界面不刷新

ID：`lesson-a1ce4269c33b338d6ac8` · 版本：2

[本主题](index.md)

## 何时使用

架构契约或公共组件实现阶段，为全局可观察状态（@ObservedV2 类）决定单例的创建与取得方式时

## 适用情境

用 @ObservedV2 单例承载运行中会变的应用级状态（窗口安全区与尺寸、深浅色、提示条占位高度等），靠其中 @Trace 字段刷新已在屏上的界面，或靠类内 @Monitor 通知非界面消费者。

## 原因

类自身静态初始化器里建出的实例早于类装饰器施加（这一机制是对现象的解释，旋转场景有只改创建时机的前后对照支持），改 @Trace 字段不刷新已显示的界面。冷启动读到的初值是对的，只有启动后再改值才暴露；下游照抄骨架的单例一起带上。

## 做法

1. 写成 private static shared: X | null = null; 加 static get instance()，首次访问时创建，不写 static (readonly) instance = new X()；架构契约与代码骨架里就写惰性创建（下游会照抄）。
2. 非界面消费者原先靠类内 @Monitor 得到通知的，改惰性创建后确认它会触发；确认不了就经写入方法直接回调监听者。

## 可选检查

- 检索 @ObservedV2 类的类体里有没有 static … = new 本类名(；有设备时启动后改一次值（旋转窗口、切深浅色、弹提示条并等它消失），确认读该值的界面随之更新和复位。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-29424b197d2c2fba1532](../../../store/cases/case-29424b197d2c2fba1532/dcbd3619e51104252f4e1f5f1abe71e42d36733ff88bdc5cc65b4766fd4fe473.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`dcbd3619e51104252f4e1f5f1abe71e42d36733ff88bdc5cc65b4766fd4fe473`
