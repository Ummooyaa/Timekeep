# ⏱️ Timekeep

**[English](#english) · [中文](#中文)**

---

<a id="english"></a>

## English

### What is Timekeep?

Timekeep records **exactly when each app was opened and closed** on your iPhone — real timestamps, not just totals.

Apple's built-in Screen Time only shows how long you used an app in total. Timekeep shows the actual timeline: `03:44:52 Firefox opened`, `03:46:02 Firefox closed`. Every session, to the second.

**Use case:** want to know what happened on your phone while it wasn't in your hand? Set up two Shortcuts automations once, and Timekeep quietly logs every app open/close. Check the timeline later — partner, boss, or anyone else checking your phone leaves a trace in the record.

### Features

- 📋 **Exact timeline** — every app open/close event with timestamps, grouped by day
- 📊 **Daily stats** — total usage, open count, average session length per app
- 🔍 **Search & filter** — find an app fast, jump to any date
- 🏷️ **Rename / merge apps** — aliases for apps with unclear names
- 🗑️ **Filtered deletion** — clean up records by app or date
- 🔒 **Local only** — all data stored on-device (SwiftData), nothing uploaded
- 🇨🇳 **Simplified Chinese UI** — fully localized interface

### How it works

Timekeep uses iOS Shortcuts automations. When an app opens or closes, the automation calls Timekeep's "Log App Event" action, and the event is saved with the current timestamp. Sessions are stitched together from open/close pairs.

### Setup

1. Install the IPA (see Download below).
2. Open **Shortcuts** → **Automation** → **+** → **App**.
3. Choose the apps you want to track, select **Is Opened**, turn off **Ask Before Running**, add action **Log App Event** (from Timekeep), set event type to **Opened**.
4. Repeat: another automation with **Is Closed**, event type **Closed**.
5. Done. Open Timekeep anytime to see the timeline.

> Tip: you can select multiple apps in one automation. The more apps you add, the more complete the record.

### Download

Unsigned IPA is built automatically by GitHub Actions on every push to `main`. Download it from the **Actions** artifacts or **Releases**, then sideload with LiveContainer / SideStore / AltStore. iOS 17+.

### About this fork

This is a fork of the original Timekeep project, localized to Simplified Chinese and modified by **Ummooyaa**: Chinese UI and dates, fixed top bar with search, swipe pages, daily-only stats, date jumping, app rename/merge, filtered deletion. All credit for the original idea and core implementation goes to the upstream author. Licensed under AGPL-3.0.

**Maintainer: [Ummooyaa](https://github.com/Ummooyaa)**

---

<a id="中文"></a>



> 真实案例：作者曾被反诈预警 15 次，民警上门核实、银行卡反复冻结。靠 Timekeep 时间线对照预警时间点，锁定是某个 VPN App 在后台触发，卸载后再未预警。哪个 App 在哪个时间点干了什么，一查便知。

## 中文

### Timekeep 是什么？

Timekeep 记录 iPhone 上**每个 App 打开和关闭的准确时间**——是真实时间戳，不只是总时长。

苹果自带「屏幕使用时间」只告诉你总共用了多久，Timekeep 给你完整时间线：`03:44:52 Firefox 已打开`、`03:46:02 Firefox 已关闭`，每一次使用，精确到秒。

**使用场景：** 想知道手机不在你手里的时候发生了什么？设置好两个快捷指令自动化，Timekeep 就在后台默默记录每个 App 的打开/关闭。事后翻时间线一目了然——对象、老公、老板谁查过岗、动过哪个 App，都有记录。

### 功能

- 📋 **精确时间线**——每个 App 打开/关闭事件带时间戳，按天分组
- 📊 **每日统计**——每个 App 的总时长、使用次数、平均时长
- 🔍 **搜索筛选**——快速找 App，任意日期跳转
- 🏷️ **重命名/合并**——给名字不清楚的 App 起别名
- 🗑️ **筛选删除**——按 App 或日期清理记录
- 🔒 **纯本地**——数据只存手机本地（SwiftData），不上传
- 🇨🇳 **简体中文界面**——完整汉化

### 原理

利用 iOS 快捷指令自动化：App 打开或关闭时，自动化调用 Timekeep 的「Log App Event」动作，把事件和当前时间存下来，打开/关闭配对拼成使用时段。

### 设置方法

1. 安装 IPA（见下方下载）。
2. 打开**快捷指令** → **自动化** → **+** → **App**。
3. 选要记录的 App，选**已打开**，关掉**运行前询问**，添加动作 **Log App Event**（来自 Timekeep），事件类型选**打开**。
4. 再建一个自动化：**已关闭**，事件类型选**关闭**。
5. 完成。随时打开 Timekeep 看时间线。

> 小提示：一个自动化可以选多个 App，选得越全，记录越完整。

### 下载

每次推送到 `main` 分支，GitHub Actions 自动打包未签名 IPA。在 **Actions** 产物或 **Releases** 下载，用 LiveContainer / SideStore / AltStore 侧载安装。需要 iOS 17+。

### 关于这个 Fork

本项目 Fork 自原版 Timekeep，由 **Ummooyaa** 汉化并修改：中文界面和日期、顶部固定搜索、左右滑动分页、只看每日统计、日期跳转、App 重命名/合并、筛选删除。原始创意和核心实现归原作者所有。协议 AGPL-3.0。

**维护者：[Ummooyaa](https://github.com/Ummooyaa)**

---

<div align="center">

知道手机在你不在时发生了什么 ⏱️

</div>


> 注意：打开自动化可一次多选全部 App；关闭自动化受 iOS 限制需每个 App 单独建一条（作者建了 37 条）。Timekeep 需单独侧载安装，放 LiveContainer 里快捷指令识别不到自动化动作。
