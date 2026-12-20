# 源端经 Context 取安卓 DateFormat 格式器时，目标跟随系统小时制与地区日期样式，不拼固定 HH:mm、yyyy-MM-dd

ID：`lesson-1fb47afe00a9f637405d` · 版本：2

[本主题](index.md)

## 何时使用

界面与数据装配阶段，把源端用 DateFormat.getTimeFormat(context)、getMediumDateFormat(context) 一类方法生成的显示文本（如列表行发布时间：当天显示时刻、较早显示日期）迁到目标时

## 适用情境

源端经 android.text.format.DateFormat 的 getTimeFormat、getDateFormat、getMediumDateFormat、getLongDateFormat（参数是 Context）取格式器，输出随用户的 12/24 小时设置与当前区域变化；目标准备用 getHours/getMinutes 补零拼 HH:mm，或把较早日期拼成 yyyy-MM-dd。

## 原因

安卓 getTimeFormat(context) 按 context 的配置区域取时刻格式，小时制取用户的 12/24 小时设置，用户没设时按该区域的默认；getDateFormat、getMediumDateFormat、getLongDateFormat 分别取该区域的 SHORT、MEDIUM、LONG 日期样式，月名、字段顺序和分隔符随区域变。固定拼接让 12 小时制用户仍看到 24 小时制时刻，较早日期丢掉地区样式；只在一种区域和小时制下看，显示没有差别。

## 做法

1. 时刻分支：用 i18n.System.is24HourClock() 读系统小时制，按结果设时制：24 小时制给时刻格式器设 hourCycle: 'h23'（0–23，对应安卓 Hm 骨架的 H），12 小时制设 hour12: true，两者不同时设（同时设时 hourCycle 不生效）；时刻格式器只给 hour: 'numeric'、minute: '2-digit' 两个字段，不配 dateStyle 或 timeStyle（配了时 hourCycle 的 h23 显示成不带上下午标记的 0–11、h11 显示成 1–24），时、分和上下午标记交给格式器按区域输出，不手拼数字与 AM/PM。
2. 日期分支：源端 getMediumDateFormat 写成 dateStyle 为 'medium' 的日期格式器；getDateFormat、getLongDateFormat 分别对应 'short'、'long'。
3. 格式器的区域取源端 context 配置区域在目标的对应值（应用没设语言时就是系统区域）。格式器用 ECMAScript 标准的 Intl.DateTimeFormat，或 @kit.LocalizationKit 的 intl.DateTimeFormat（后者 API 6 起就有，从 API 20 起标为废弃、声明指向前者）；工程 compatibleSdkVersion 低于 20 时用 intl.DateTimeFormat（文档没写 Intl.DateTimeFormat 从哪个 API 版本起可用），dateStyle、hour12、hourCycle 选项同名。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-4d688fc34b1d083d68b6](../../../store/cases/case-4d688fc34b1d083d68b6/ae3e2edf23c61ec38e770b00e79a05d0903cb4428e7d2bbaf5be31e301ab692e.json) · 结论：diagnosis, recommendation:1
  卡片版本：`ae3e2edf23c61ec38e770b00e79a05d0903cb4428e7d2bbaf5be31e301ab692e`
