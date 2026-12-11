# 源语言表取 Locale 自称并对未设置回退时，保存显式语言并按真实 locale 生成标签

ID：`lesson-3548f311ddfafd487ed0` · 版本：1

[本主题](index.md)

## 何时使用

源选项用 Locale.getDisplayName(it) 和应用语言 lookup 的 fallback，目标手写首字母大写的名称、仅比较主语言，或用 getAppPreferredLanguage() 直接认定用户曾设置。

## 适用情境

用于应用语言选项中候选 ID、界面显示名、当前选中和未设置的分支。

## 例外与边界

- 源明确跟随系统或有单独的系统项时按源保留该选项与有效语言。已有源版本输出的同一自称表和独立显式状态时沿用。

## 原因

已生效的语言可能来自系统默认，而不是显式应用设置。自称的大小写和地区、文字系统属于当前 locale 的数据，手写或首字母转换会改变可见标签与选中项。

## 做法

1. 看到 getDisplayName(it) 与 getApplicationLocales 或 lookup 时，将每个完整候选 tag、使用自身 locale 的标签与用户是否显式设置分别建模。地区和脚本继续参与匹配。
2. 标签用源 Android ICU 以完整候选 locale 同时作内容和显示 locale 得到的原输出，保持原大小写、脚本、地区与括号。源匹配域只有裸语言、目标 i18n.System.getDisplayLanguage(tag, tag, false) 输出等效时可运行时生成，带地区或脚本的完整自称用源 ICU 结果生成资源。
3. 使用 i18n.System.setAppPreferredLanguage 的应用同时持久化显式 tag 或未设置状态，从已保存的 tag 按源 lookup 匹配，未设置或未匹配按源写明的 fallback。源回退 Locale.ENGLISH 时选英语，系统有效语言只能用于源跟随分支。

## 可选检查

- 用带地区/脚本、未设置且系统为另一种语言、显式选择等于系统语言三支核显示和选中。

来源支持：1 张卡 · 1 次迁移 · 1 个应用

## 来源（按需复核）

- [case-69c1c089176794fbe5db](../../../store/cases/case-69c1c089176794fbe5db/b6131de55c36c64007547c63dde577de0ce2d2dc6c6b56d93289e389777e5a27.json) · 结论：diagnosis, recommendation:5
  卡片版本：`b6131de55c36c64007547c63dde577de0ce2d2dc6c6b56d93289e389777e5a27`
