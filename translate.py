#!/usr/bin/env python3
"""Timekeep 简体中文汉化：编译前对 Sources/ 下的 Swift 文件做文字替换。
找不到的条目只会提示，不会让编译失败。"""
import pathlib, sys

R = [
# ---- 引导页 ----
('"Your personal screen time story"', '"记录你的屏幕使用时间线"'),
('"Swipe to learn more →"', '"向左滑动了解更多 →"'),
('"Two Shortcuts"', '"两个快捷指令"'),
('"Two quick Shortcuts automations detect when you open and close any tracked app and tell Timekeep."',
 '"两个快捷指令自动化会检测你打开和关闭被追踪的 App，并通知 Timekeep。"'),
('"Session Tracking"', '"使用时段追踪"'),
('"Timekeep figures out when you left an app by seeing when you opened the next one."',
 '"Timekeep 会根据你打开下一个 App 的时间，推算出你离开上一个 App 的时间。"'),
('"Analytics"', '"数据统计"'),
('"See your daily and weekly screen time with charts and breakdowns."',
 '"通过图表和明细查看每日和每周的屏幕使用时间。"'),
('"Swipe to set up →"', '"向左滑动开始设置 →"'),
('"One-Time Setup"', '"一次性设置"'),
('"Create two automations in Shortcuts — it takes about two minutes. You can always find these instructions again via the ⓘ button."',
 '"在快捷指令中创建两个自动化，大约需要两分钟。之后可以随时点右上角的 ⓘ 按钮重新查看这些说明。"'),
('"Get Started"', '"开始使用"'),
# ---- 设置指南 ----
('"Create two Shortcuts automations and Timekeep tracks every app you choose."',
 '"创建两个快捷指令自动化后，Timekeep 就会追踪你选择的每个 App。"'),
('"Create a single Shortcuts automation and Timekeep tracks every app you use."',
 '"创建快捷指令自动化后，Timekeep 就会追踪你使用的每个 App。"'),
('"Open the **Shortcuts** app → **Automation** tab"', '"打开 **快捷指令** App → **自动化** 标签页"'),
('"Tap **+** → choose **App** as the trigger"', '"点 **+** → 选择触发条件 **App**"'),
('"Tap **Choose** and select every app you want to track"', '"点 **选取**，勾选所有想追踪的 App"'),
('"Check **Is Opened** only → set to **Run Immediately**"', '"只勾选 **已打开** → 设为 **立即运行**"'),
('"Tap **New Blank Automation**"', '"点 **新建空白自动化**"'),
('"Add a **Scripting** action: **Get Name of Current App**"', '"添加 **脚本** 操作：**获取当前 App 的名称**"'),
('"Add Timekeep\'s **\\"Log App Event\\"** action below it"'.replace("\\'", "'"), '"在它下面添加 Timekeep 的 **“记录应用事件”** 操作"'),
('"Set **App Name** to **Current App Name** and **Event Type** to **Opened**"',
 '"将 **应用名称** 设为 **当前 App 的名称**，**事件类型** 设为 **已打开**"'),
('"Tap **Done** — then repeat steps 2–8 for a second automation with **Is Closed** and **Event Type** set to **Closed**"',
 '"点 **完成**，然后重复步骤 2–8 创建第二个自动化：触发条件选 **已关闭**，**事件类型** 设为 **已关闭**"'),
('"**To track new apps later**, just edit both automations and add more apps to the triggers."',
 '"**以后想追踪新的 App**，只需编辑这两个自动化，在触发条件里添加即可。"'),
('"View Raw Events"', '"查看原始事件"'),
('"Delete All Data"', '"删除所有数据"'),
('"Delete All Data?"', '"删除所有数据？"'),
('"Delete"', '"删除"'),
('"Cancel"', '"取消"'),
('"This will permanently delete all recorded app events and sessions. This cannot be undone."',
 '"这会永久删除所有已记录的 App 事件和使用时段，且无法撤销。"'),
('"Done"', '"完成"'),
('"Raw Events"', '"原始事件"'),
('"Raw Events (\\(events.count))"', '"原始事件（\\(events.count)）"'),
# ---- 主界面 ----
('"Activity log"', '"活动记录"'),
('"Search apps"', '"搜索 App"'),
('"No Activity Yet"', '"暂无活动"'),
('"Set up Shortcuts automations to start tracking your screen time."', '"设置快捷指令自动化后即可开始追踪屏幕使用时间。"'),
('"Setup Guide"', '"设置指南"'),
('"All apps"', '"所有 App"'),
('"Most used"', '"最常使用"'),
('"Daily"', '"每日"'),
('"Weekly"', '"每周"'),
('"Period"', '"周期"'),
('"active"', '"使用中"'),
('"Active"', '"使用中"'),
('"\\(abs(Int(change)))% from last period"', '"较上一周期 \\(abs(Int(change)))%"'),
('"Total time"', '"总时长"'),
('"Sessions"', '"使用次数"'),
('"Avg session"', '"平均时长"'),
('"Today\'s sessions"', '"今日使用记录"'),
('"\\(formatter.string(from: selectedDate)) sessions"', '"\\(formatter.string(from: selectedDate)) 使用记录"'),
('"Started \\(TimeFormatter.timeString(session.startTime))"', '"开始于 \\(TimeFormatter.timeString(session.startTime))"'),
# ---- 日期 / 时间 ----
('"Today — \\(dateStr)"', '"今天 — \\(dateStr)"'),
('"Yesterday — \\(dateStr)"', '"昨天 — \\(dateStr)"'),
('"Today"', '"今天"'),
('"Yesterday"', '"昨天"'),
('"This week"', '"本周"'),
('"Last week"', '"上周"'),
('"EEEE, MMMM d"', '"M月d日 EEEE"'),
('"MMM d, h:mm:ss a"', '"M月d日 HH:mm:ss"'),
('"MMM d"', '"M月d日"'),
('"h:mm a"', '"HH:mm"'),
('"h:mm"', '"HH:mm"'),
('"\\(hours)h \\(minutes)m"', '"\\(hours)小时\\(minutes)分钟"'),
('"\\(hours)h"', '"\\(hours)小时"'),
('"\\(minutes)m"', '"\\(minutes)分钟"'),
('"< 1m"', '"不到1分钟"'),
('"12a"', '"0时"'), ('"\\(hour)a"', '"\\(hour)时"'),
('"12p"', '"12时"'), ('"\\(hour - 12)p"', '"\\(hour)时"'),
('["", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]', '["", "日", "一", "二", "三", "四", "五", "六"]'),
('"\\(Int(minutes / 60))h"', '"\\(Int(minutes / 60))时"'),
('"\\(Int(minutes))m"', '"\\(Int(minutes))分"'),
# ---- 快捷指令操作（与设置指南保持一致）----
('"Log App Event"', '"记录应用事件"'),
('"Records that an app was opened or closed, for screen time tracking"', '"记录某个 App 被打开或关闭，用于屏幕使用时间统计"'),
('"App Name"', '"应用名称"'),
('"Event Type"', '"事件类型"'),
('"Opened"', '"已打开"'),
('"Closed"', '"已关闭"'),
('"Log \\(\\.$appName) \\(\\.$eventType)"', '"记录 \\(\\.$appName) \\(\\.$eventType)"'),
]

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "Sources")
files = {p: p.read_text(encoding="utf-8") for p in root.rglob("*.swift")}
changed = 0
for old, new in R:
    hit = 0
    for p, t in files.items():
        if old in t:
            files[p] = t.replace(old, new)
            hit += t.count(old)
    if hit:
        changed += hit
    else:
        print("未找到（可能版本已变）:", old[:60])
for p, t in files.items():
    p.write_text(t, encoding="utf-8")
print(f"汉化完成：共替换 {changed} 处")
