# CustomDialogController 在打开处直接赋给组件成员，不先存方法内局部变量

ID：`lesson-07b8ffe55d262fbc5cb5` · 版本：1

[本主题](index.md)

## 何时使用

界面实现阶段，用 CustomDialogController 承载对话框并写打开与关闭代码时

## 适用情境

源端点击时新建对话框、在按钮或选项回调里关闭（MaterialAlertDialogBuilder…show()、ListPreference 等）；目标用 @CustomDialog 加 CustomDialogController，弹窗内部靠 this.controller 关闭自身；写者准备写 const dialog = new CustomDialogController(...)，或由公共 helper 先存局部再分发给成员。

## 原因

编译器按赋值目标给弹窗内容注入控制器：写成局部变量时注入的是不存在的 this.<变量名>，事后转赋成员不起作用。编译照常通过、弹窗能弹出，点内部关闭路径时 controller.close() 抛 TypeError 闪退，controller?.close() 则点了不关。

## 做法

1. 宿主组件声明成员 private xxxController: CustomDialogController | null = null，打开处写 this.xxxController = new CustomDialogController({ builder: Dialog({...}) }); this.xxxController.open()；每次点击新建也用这个写法。
2. 一个公共 helper 服务多个弹窗时，让同一个成员字段直接接收 new 的结果，或在各分支里分别直接赋给各自成员，不先存 const 再按键分发。

## 可选检查

- 每个弹窗点一遍确定、取消和列表项，弹窗关闭且进程仍在

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-9d1d703490f1636670d8](../../../store/cases/case-9d1d703490f1636670d8/5a069decb23067dc9abd92ee8c231d189d111648b1eb813b6f9479491fe6f993.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`5a069decb23067dc9abd92ee8c231d189d111648b1eb813b6f9479491fe6f993`
