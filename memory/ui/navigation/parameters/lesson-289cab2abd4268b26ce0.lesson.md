# 源页面从 arguments、Intent extras 或缓存接收的实体键与数据，在目标以显式入参承接并由宿主真实传入

ID：`lesson-289cab2abd4268b26ce0` · 版本：6

[本主题](index.md)

## 何时使用

界面转换与接线阶段，为 Tab 子组件、多实例子页或详情页定义入参，并在宿主或调用方挂载、跳转时；生成按名字构造目的地的 Navigation 路由表（pageMap、navDestination 分发函数）时；撤回或调整宿主传给子页面的参数时

## 适用情境

源 Fragment 经 newInstance/arguments 或宿主 setCurrentCity 获得城市、ID 等实体键，详情 Activity 经 Intent Serializable 或首页缓存拿到首页数据；目标子组件以 @Param 或路由参数接收，宿主可能新增无参 Builder 挂载，或子组件改读全局选中状态。也包括子页面声明带默认值的状态参数（如当前分组类型），源端据此切换新增按钮与条目元信息，宿主在接线中写了该参数又删掉。

## 例外与边界

- 「不让子组件改读全局选中状态」针对源端由宿主或启动方逐个传入实体键的子页；源端子页本来就从与宿主共享的状态读取（同一 Activity 级的共享 ViewModel、全局单例），且同一时刻只有一个实例时，目标照源端读共享状态，不强行改成入参。多实例子页仍按各自的入参承接。

## 原因

入参没有真实来源时，子组件只能用默认值：城市为空就在请求前进入错误态，多实例子页读全局选中城市导致串城，详情页的列表只剩静态占位。来源为同一应用三处：宿主新增吞掉参数的无参 Builder 挂载 15 日 Tab；天气页组件不声明城市入参、多实例容器丢弃插槽参数；空气质量与天气趋势详情页的入参只有城市与坐标，首页 15 日数据没有任何交接来源。另一应用的宿主接线删掉了当前空间类型的传参，子页面永远取默认值 0：新增按钮被隐藏或拦截，具体空间下仍显示条目空间信息；删除后既没有改用其他派生，也没有在回执中列为未决。

## 做法

1. 列出源页面全部入参来源（arguments、Intent extras、宿主注入、读取的缓存），目标以 @Param 或路由参数一一承接；列表类状态要有等价数据来源，不只留静态占位。
2. 宿主接线时逐项对照子组件的 @Param/@Event 声明，默认值为空或 0 且组件会据此报错的参数，在宿主找到真实来源再传入；不新增吞参数的无参 Builder，也不让子组件改读全局选中状态。按名字构造目的地的路由表就是这些页面的宿主：从 param 解出调用方传入的实体键、模式与开关逐项传给目标页，页面暴露的动作回调接到导航栈跳转，不只透传导航栈与返回回调。
3. 撤回某个传参时同时给出替代派生（如按当前选中项是否为空判断）或在交接中列为未决，不让子页面静默落回默认值。

## 可选检查

- 从宿主进入该页时，组件收到的实体键有效（如 cityCode > 0），事件回调已绑定到导航。

来源支持：6 张卡 · 已知 3 次迁移（部分未记录） · 已知 3 个应用（部分未记录）

## 来源（按需复核）

- [case-1cfad6c2eaf32070939a](../../../../store/cases/case-1cfad6c2eaf32070939a/3c79d5b1de5c3ffd0a4aa9db8d9f83b9b27b12e5185e2bbb0b389fb4eb6906d6.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`3c79d5b1de5c3ffd0a4aa9db8d9f83b9b27b12e5185e2bbb0b389fb4eb6906d6`
- [case-35171ce59437beebb0ea](../../../../store/cases/case-35171ce59437beebb0ea/1f6ff7c8d7fdd7a93e12ec27d499ba7f9ba6f4e20a0f30f0b74983830a97b754.json) · 结论：diagnosis, recommendation:2, recommendation:3
  卡片版本：`1f6ff7c8d7fdd7a93e12ec27d499ba7f9ba6f4e20a0f30f0b74983830a97b754`
- [case-5d12548f9d559985c27d](../../../../store/cases/case-5d12548f9d559985c27d/bf995abaec72cd49c646291b4aed7854bc4d2cb2b099443e2690a99d68a09969.json) · 结论：diagnosis
  卡片版本：`bf995abaec72cd49c646291b4aed7854bc4d2cb2b099443e2690a99d68a09969`
- [case-cacc1baade8945267b09](../../../../store/cases/case-cacc1baade8945267b09/088c711a8f7cd764e0603d31a5f6111ea6f3574a45882b7ae85c9660493ed213.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`088c711a8f7cd764e0603d31a5f6111ea6f3574a45882b7ae85c9660493ed213`
- [case-d5698429a34c85664785](../../../../store/cases/case-d5698429a34c85664785/cdfeb294c14a280254fea37778a563799183fd19aadffd6c3e10775ea00878c2.json) · 结论：diagnosis, recommendation:3
  卡片版本：`cdfeb294c14a280254fea37778a563799183fd19aadffd6c3e10775ea00878c2`
- [case-e7af91622703010ed47f](../../../../store/cases/case-e7af91622703010ed47f/1606a31c2627b111959a4580bb12295c719cfa9ccc26511541ff17ee5cab7d86.json) · 结论：recommendation:3
  卡片版本：`1606a31c2627b111959a4580bb12295c719cfa9ccc26511541ff17ee5cab7d86`
