# 子页打开时底栏等壳元素仍可见（子 Fragment 或导航图目的地）时映射为壳内回退栈，不做独立路由页

ID：`lesson-7bcb44f0e376ec67e5a8` · 版本：3

[本主题](index.md)

## 何时使用

壳层导航实现与页面形态决策阶段，为源端在内容区压栈加载、且子页期间底栏等壳元素仍可见的子 Fragment 或导航图目的地确定承载方式、返回与底部导航选中语义时

## 适用情境

源主 Activity 用 loadChildFragment（hide 加 add 加 addToBackStack）打开详情、搜索等子页，子页期间底栏与迷你播放条仍在，工具栏随栈深显示上箭头，带 navigationTag 时同步底栏选中；启动器构造时写入默认 extras。目标同时有 Navigation 路由与壳内容槽。也包括 Jetpack Navigation 形态：Activity 布局里 NavHostFragment 与底栏、FAB 并列（宿主常带等于栏高的底部内边距），导航图内的详情、设置类二级目的地打开时壳元素仍在；源端有“重选当前底栏项就弹出详情页”一类代码即说明如此。

## 例外与边界

- 返回时要回到上一页原来的样子：源端 hide 只隐藏上一页、不销毁，弹栈后显示的是同一个实例（输入、滚动位置、已加载的数据都在）；壳内容区若用 if/else 按 tag 切换，切走的分支组件会被删除、其中的状态随之丢失，需保留上一页的组件实例，或把要恢复的状态放在壳状态里随子栈一起记录。

## 原因

把子页做成 NavDestination 路由会离开壳（失去底栏与迷你条），改成清栈切页会丢失返回路径与上箭头；登记中的错误提示可能与规格冲突。

## 做法

1. 先看 Activity 布局与底栏监听，不只看导航图：逐个目的地写明打开后底栏、FAB、提示条是否仍在，仍在的由壳内容区承载，不做整页 router 页面，也不做包住整个壳的根 Navigation 的 NavDestination。壳状态维护子回退栈（入栈记录上一页 tag 与参数），清栈入口清空它；返回键与上箭头先弹子栈，再走默认页、抽屉、退出分支；navigationTag 非空时覆盖底栏选中。
2. 页面元数据为子组件且源经 loadChildFragment 打开的页，转换为以 @Param 接参数的可嵌入组件，由壳内容区按 tag 承载，不以已存在页面的先例覆盖。
3. 调用点按源 API 区分 loadFragment（清栈并持久化）与 loadChildFragment（压栈）；映射启动器时核对构造器写入的默认 extras；登记提示与规格冲突时以规格为准。

来源支持：2 张卡 · 2 次迁移 · 2 个应用

## 来源（按需复核）

- [case-05f3fb8501654bad9261](../../../../store/cases/case-05f3fb8501654bad9261/c3ebadbaaf308de331a649301a6027546ced7fd25ed2c9ec764635848bdf6d9b.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3, recommendation:4, recommendation:5
  卡片版本：`c3ebadbaaf308de331a649301a6027546ced7fd25ed2c9ec764635848bdf6d9b`
- [case-85a342694b12cf35ba54](../../../../store/cases/case-85a342694b12cf35ba54/ea021a934edc868b04433874c42762a9689322112b34ed3e563373486e34da45.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:4
  卡片版本：`ea021a934edc868b04433874c42762a9689322112b34ed3e563373486e34da45`
