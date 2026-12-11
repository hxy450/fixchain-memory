# 源到点由应用发通知且代理可能不可用时，保留前台投递、持久规则与系统代管分支

ID：`lesson-cca69a5013da83d9a1a8` · 版本：4

[本主题](index.md)

## 何时使用

源 AlarmManager 到点调用应用的通知发布，目标只接 publishReminder，未获代理能力的构建、首次 1700002 或名额耗尽时只报错或改弹应用内面板。 源 AlarmManager 到点用接收器或监听器处理重复、贪睡、开机恢复、按钮或写库。源允许先保存自定义周期，目标却在提交前因代理无法原生重复拒绝，或只发第一次不推进完整规则。逐按钮误填 WantAgent、发布失败吞成空 ID、忽略到点携带快照和只记日志也适用。

## 适用情境

用于同一提醒的保存、投递、动作、到点副作用与可达恢复，区分系统能独立显示的通知和应用需执行的业务。

## 例外与边界

- 源只需要展示提醒且系统路径已满足时，沿用已验证路径。应用不可执行且无获准后台机制时，只承诺设备上确实可达的通知和动作。把精确到点的业务副作用留作能力缺口。
- 源取现值、检查是否删除或明确要求幂等更新时使用源守卫。已批准的业务数据保护差异按批准条件落地。
- 周期或输入按源业务规则本身无效时走保存校验。源明确要求安排成功才提交时沿用该同一事务约定。

## 原因

系统代理适用于冻结或退出后的通知，仅在当前构建和设备能接受请求时可安排。合法本地编辑如果被代理能力门拦截会丢失，纯代理失败分支还会漏掉应用可运行时本可发出的通知。

## 做法

1. 源由接收器、监听器或回调自发通知，而目标准备或已经只走代理时，在规格落持久规则、通知权限、代管发布和前台回落。源允许先保存后安排时先保存完整有效规则。按源分别定绝对或相对时间、贪睡、重复、通知体、按钮、到点副作用与重启，用可兑现的投递范围验收。
2. 关闭和贪睡用 reminderAgentManager.ActionButton 的 title、API 11 起可用的 titleResource 与 ACTION_BUTTON_TYPE_CLOSE／ACTION_BUTTON_TYPE_SNOOZE。三方代理提醒最多两按钮，wantAgent 写在请求上用于通知体点击。需要应用动作时，应用可运行且 API 23 起已订阅的路径按 subscribeReminderState 的 reminderId 和 buttonType 接已识别的动作。需要对某按钮单独指定路由时用 notificationManager 的 NotificationActionButton.wantAgent，并让对应路由真实接收。
3. 按实际时刻选 ReminderRequestCalendar 或 ReminderRequestAlarm，原生字段能等效表达完整规则时才写原生重复。Alarm 用 daysOfWeek，Calendar 可用 repeatMonths 与 repeatDays 的组合，API 11 起也有 daysOfWeek。贪睡按源将分钟换成秒填 timeInterval（至少 30 秒）和 snoozeTimes。Timer 用 triggerTimeInSeconds，延时提醒由应用另行安排。
4. 任意间隔、次数上限或特殊日历规则无法等效原生化时，按持久规则计算下一次，发布单次日历提醒。在应用可执行的前台恢复或启动中按源过期策略推进并补挂，给用户说明何时才能安排后续发生。publishReminder 成功返回后才保存真实代理 ID。
5. 发布前确认通知开启、PUBLISH_AGENT_REMINDER 和当前构建在目标设备上的代理能力。API 12 起用 getAllValidReminders() 对账实际 ID，较早 API 用本地记录与 getValidReminders() 对账。通知关闭走未授权，1700002 且名额已满则按最早时刻滚动安排并在处理、取消或恢复时补挂。受管控构建未获代理权益时按无可用代理名额处理。代理发布失败时仍保留规则、原始错误和待处理状态，按第 6 步走已获准的通路。
6. 源到点会发通知且代理不可用、通知已允许时，在获准可执行的前台按下一到点安排定时器。到点用 notificationManager.publish 发普通通知并执行获准的源副作用，WantAgent 携带提醒实体和源约定的代际值，点击打开对应内容。退后台取消前台定时器。已有获准后台执行路径时继续用同一到点记录投递和结算，否则按源过期规则在可达入口补结算或重排，并提示仅前台可投递。按提醒身份和时刻去重。
7. 到点接收器或通知动作携带序列化快照，源随后直接 upsert 时，执行已经获准的到点或补结算入口中按该快照变更并写回。未带同源守卫时保留覆盖后续修改、重新插入已删项的结果。用第 6 步去重的是同一次发生的交付，不能用数据库 fired 字段替换快照写回条件。
8. 源排程成功和特定权限拒绝各发可见短提示时，分别在相同结果出口送到可用前台窗口。Stage API 11 起，已有 UIContext 用其 PromptAction.showToast，服务持有 stage 上下文且前台窗可取得时用 window.getLastWindow 后从该窗的 UIContext 显示，保留源格式化文本和后续提示。没有可用窗时按源可见时点通过可达入口交付，超出平台条件的报告差异。

## 可选检查

- 分别验证通知体、每个按钮、至少两次发生、通知拒绝、代理发布失败、超额和进程重建。核到点业务、可见通知及恢复记录。
- 在通知允许而代理不可用时，核可执行前台收到带有效目标的普通通知，同时核退后台取消前台定时及回到应用后的补结算。

来源支持：4 张卡 · 已知 2 次迁移（部分未记录） · 已知 2 个应用（部分未记录）

## 来源（按需复核）

- [case-3cdc388116566cb08735](../../store/cases/case-3cdc388116566cb08735/6d0768ed4925b6b36898f8df2a28079e213f3095214c16a510a4df3472ac2e97.json) · 结论：diagnosis, recommendation:3, recommendation:4
  卡片版本：`6d0768ed4925b6b36898f8df2a28079e213f3095214c16a510a4df3472ac2e97`
- [case-66a9e92f9e43a45bdf41](../../store/cases/case-66a9e92f9e43a45bdf41/64e8def15ccb5e1a3a5a6bbe53c1d6a35429cb8d96326d6ca0d50e6057c0d6a9.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`64e8def15ccb5e1a3a5a6bbe53c1d6a35429cb8d96326d6ca0d50e6057c0d6a9`
- [case-97530cfa88ec30cb186c](../../store/cases/case-97530cfa88ec30cb186c/e9a66b9b0d513325b2858b3d811641c06df59f79e8673e56184c2c01be9d3376.json) · 结论：diagnosis, recommendation:1, recommendation:2
  卡片版本：`e9a66b9b0d513325b2858b3d811641c06df59f79e8673e56184c2c01be9d3376`
- [case-ce77718017a412c9ee99](../../store/cases/case-ce77718017a412c9ee99/f26b51640a453b072b01f597770d284d389996c10c32aab7fa0cb7712cd8a5e3.json) · 结论：diagnosis, recommendation:1, recommendation:2, recommendation:3
  卡片版本：`f26b51640a453b072b01f597770d284d389996c10c32aab7fa0cb7712cd8a5e3`
