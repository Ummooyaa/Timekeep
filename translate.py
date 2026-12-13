#!/usr/bin/env python3
"""Timekeep 简体中文汉化：编译前对 Sources/ 下的 Swift 文件做文字替换。
找不到的条目只会提示，不会让编译失败。"""
import pathlib, sys
import re as _re_mod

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
('"Add Timekeep\'s **\\"Log App Event\\"** action below it"'.replace("\\'", "'"), '"在它下面添加 Timekeep 的 **“Log App Event”** 操作"'),
('"Set **App Name** to **Current App Name** and **Event Type** to **Opened**"',
 '"将 **App Name** 设为 **Current App Name**（当前 App 的名称），**Event Type** 设为 **Opened**"'),
('"Tap **Done** — then repeat steps 2–8 for a second automation with **Is Closed** and **Event Type** set to **Closed**"',
 '"点 **完成**，然后重复步骤 2–8 创建第二个自动化：触发条件选 **已关闭**，**Event Type** 设为 **Closed**"'),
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
# 快捷指令里的动作名称、参数名保持英文，不翻译（避免影响已建好的自动化）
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
EVENT_LOG_VIEW = r'''import SwiftUI
import SwiftData

struct EventLogDebugView: View {
    @Query(sort: \AppEvent.timestamp, order: .reverse) private var events: [AppEvent]

    @Environment(\.modelContext) private var modelContext

    @State private var filterByDate = false
    @State private var selectedDate = Date()
    @State private var dayPart = DayPart.all
    @State private var searchText = ""

    enum DayPart: String, CaseIterable, Identifiable {
        case all = "全天"
        case morning = "上午"
        case afternoon = "下午"
        case evening = "晚上"

        var id: String { rawValue }

        var hours: Range<Int> {
            switch self {
            case .all: return 0..<24
            case .morning: return 0..<12
            case .afternoon: return 12..<18
            case .evening: return 18..<24
            }
        }
    }

    private let timeFormatter: DateFormatter = {
        let f = DateFormatter()
        f.dateFormat = "M月d日 HH:mm:ss"
        return f
    }()

    private var filteredEvents: [AppEvent] {
        let cal = Calendar.current
        return events.filter { event in
            if !searchText.isEmpty && !event.appName.localizedCaseInsensitiveContains(searchText) {
                return false
            }
            if filterByDate && !cal.isDate(event.timestamp, inSameDayAs: selectedDate) {
                return false
            }
            if dayPart != .all {
                let hour = cal.component(.hour, from: event.timestamp)
                if !dayPart.hours.contains(hour) {
                    return false
                }
            }
            return true
        }
    }

    private func shiftDay(_ offset: Int) {
        let moved = Calendar.current.date(byAdding: .day, value: offset, to: selectedDate) ?? selectedDate
        selectedDate = min(moved, Date())
    }

    var body: some View {
        List {
            Section("筛选") {
                Toggle("按日期筛选", isOn: $filterByDate.animation())

                if filterByDate {
                    DatePicker("日期", selection: $selectedDate, in: ...Date(), displayedComponents: .date)

                    HStack {
                        Button("前一天") { shiftDay(-1) }
                        Spacer()
                        Button("今天") { selectedDate = Date() }
                        Spacer()
                        Button("后一天") { shiftDay(1) }
                    }
                    .buttonStyle(.borderless)
                }

                Picker("时段", selection: $dayPart) {
                    ForEach(DayPart.allCases) { part in
                        Text(part.rawValue).tag(part)
                    }
                }
                .pickerStyle(.segmented)
            }

            Section("原始事件（\(filteredEvents.count)/\(events.count)）") {
                if filteredEvents.isEmpty {
                    Text("没有符合条件的事件")
                        .foregroundStyle(.secondary)
                }

                ForEach(filteredEvents, id: \.id) { event in
                    HStack(spacing: 12) {
                        AppIconSquare(appName: event.appName, size: 36)

                        VStack(alignment: .leading, spacing: 2) {
                            Text(event.appName)
                                .font(.body.weight(.medium))
                            Text(timeFormatter.string(from: event.timestamp))
                                .font(.caption)
                                .foregroundStyle(ColorGenerator.subtitleColor)
                        }

                        Spacer()

                        Text(event.eventType == "opened" ? "已打开" : "已关闭")
                            .font(.caption2.weight(.bold))
                            .foregroundStyle(.white)
                            .padding(.horizontal, 8)
                            .padding(.vertical, 3)
                            .background(
                                event.eventType == "opened" ? Color.green : Color.red,
                                in: Capsule()
                            )
                    }
                    .padding(.vertical, 2)
                    .swipeActions(edge: .trailing, allowsFullSwipe: false) {
                        Button(role: .destructive) {
                            modelContext.delete(event)
                            try? modelContext.save()
                        } label: {
                            Label("删除", systemImage: "trash")
                        }
                    }
                }
            }
        }
        .listStyle(.insetGrouped)
        .searchable(text: $searchText, placement: .navigationBarDrawer(displayMode: .always), prompt: "搜索 App")
        .navigationTitle("原始事件")
        .navigationBarTitleDisplayMode(.inline)
    }
}
'''

# ---- 功能修改：在主页最右边加一页“原始事件”，在每日统计页继续左滑即可打开 ----
import re
tab = next((p for p in files if p.name == "MainTabView.swift"), None)
if tab is not None and "EventLogDebugView" not in files[tab]:
    pat = re.compile(r"\}(\s*)\.tabViewStyle\(\.page")
    if pat.search(files[tab]):
        files[tab] = pat.sub(
            lambda m: "\n            NavigationStack {\n                EventLogDebugView()\n            }\n        }"
                      + m.group(1) + ".tabViewStyle(.page", files[tab], count=1)
        print("已添加：主页左滑进入“原始事件”页")
    else:
        print("未能添加原始事件页（MainTabView 结构已变）")

DATE_JUMP_VIEW = r'''

struct DateJumpButton: View {
    let label: String
    @Binding var selectedDate: Date
    var earliestDate: Date? = nil
    @State private var showing = false

    private var range: ClosedRange<Date> {
        let upper = Date()
        let lower = Calendar.current.startOfDay(for: min(earliestDate ?? upper, upper))
        return lower...upper
    }

    var body: some View {
        Button {
            showing = true
        } label: {
            HStack(spacing: 4) {
                Text(label)
                    .font(.subheadline.weight(.medium))
                Image(systemName: "calendar")
                    .font(.caption)
            }
        }
        .buttonStyle(.plain)
        .sheet(isPresented: $showing) {
            NavigationStack {
                DatePicker("选择日期", selection: $selectedDate, in: range, displayedComponents: .date)
                    .datePickerStyle(.graphical)
                    .padding()
                    .frame(maxHeight: .infinity, alignment: .top)
                    .navigationTitle("选择日期")
                    .navigationBarTitleDisplayMode(.inline)
                    .toolbar {
                        ToolbarItem(placement: .topBarTrailing) {
                            Button("完成") { showing = false }
                        }
                    }
                    .onChange(of: selectedDate) { _, _ in
                        showing = false
                    }
            }
            .presentationDetents([.medium, .large])
        }
    }
}
'''

# ---- 功能修改：点日期标签弹出日历选日期 ----
_pat3 = _re_mod.compile(r"Text\(periodLabel\)\s*\.font\(\.subheadline\.weight\(\.medium\)\)")
_done = 0
for _name in ("DashboardView.swift", "AppDetailView.swift"):
    _f = next((q for q in files if q.name == _name), None)
    if _f is not None and _pat3.search(files[_f]):
        files[_f] = _pat3.sub(
            "DateJumpButton(label: periodLabel, selectedDate: $selectedDate, earliestDate: earliestDate)",
            files[_f], count=1)
        _done += 1
_dh = next((q for q in files if q.name == "DateHelpers.swift"), None)
if _dh is not None and _done:
    files[_dh] = "import SwiftUI\n" + files[_dh] + DATE_JUMP_VIEW
    print("已添加：点日期弹出日历选日期（%d 个页面）" % _done)
else:
    print("未能添加日历选日期（页面结构已变）")

MAIN_TAB_VIEW = r'''import SwiftUI

struct MainTabView: View {
    var body: some View {
        TabView {
            NavigationStack {
                DashboardView()
                    .navigationDestination(for: String.self) { appName in
                        AppDetailView(appName: appName)
                    }
            }

            NavigationStack {
                EventLogDebugView()
            }
        }
        .tabViewStyle(.page(indexDisplayMode: .always))
    }
}
'''

# ---- 功能修改：去掉“活动记录”页，主页只剩 所有 App + 原始事件；ⓘ 设置指南按钮移到“所有 App”页 ----
_mt = next((q for q in files if q.name == "MainTabView.swift"), None)
_dv = next((q for q in files if q.name == "DashboardView.swift"), None)
if _mt is not None and _dv is not None:
    _t = files[_dv]
    _a = "    @State private var selectedDate: Date = .now\n"
    _b = _re_mod.compile(r"\.navigationBarTitleDisplayMode\(\.inline\)")
    if _a in _t and _b.search(_t) and "showingSetup" not in _t:
        _t = _t.replace(_a, _a + "    @State private var showingSetup = false\n    @State private var searchText = \"\"\n", 1)
        _t = _t.replace(
            "ForEach(stats.appBreakdown) { appStats in",
            "ForEach(stats.appBreakdown.filter { searchText.isEmpty || $0.appName.localizedCaseInsensitiveContains(searchText) }) { appStats in", 1)
        _t = _b.sub(
            ".navigationBarTitleDisplayMode(.inline)\n"
            "        .searchable(text: $searchText, placement: .navigationBarDrawer(displayMode: .always), prompt: \"搜索 App\")\n"
            "        .toolbar {\n"
            "            ToolbarItem(placement: .topBarTrailing) {\n"
            "                Button {\n"
            "                    showingSetup = true\n"
            "                } label: {\n"
            "                    Image(systemName: \"info.circle\")\n"
            "                }\n"
            "            }\n"
            "        }\n"
            "        .sheet(isPresented: $showingSetup) {\n"
            "            SetupGuideView()\n"
            "        }", _t, count=1)
        files[_dv] = _t
        files[_mt] = MAIN_TAB_VIEW
        print("已删除：活动记录页（ⓘ 设置指南按钮已移到“所有 App”页）")
    else:
        print("未能删除活动记录页（统计页结构已变，已保留原样）")

# ---- 功能修改：删除设置指南里的“查看原始事件”入口（已移到主页左滑页）----
import re as _re
sg = next((p for p in files if p.name == "SetupGuideView.swift"), None)
if sg is not None:
    pat2 = _re.compile(r"\n[ \t]*// Debug: raw event log\s*NavigationLink \{.*?\.padding\(\.top, 8\)", _re.S)
    if pat2.search(files[sg]):
        files[sg] = pat2.sub("", files[sg], count=1)
        print("已删除：设置指南里的“查看原始事件”按钮")
    else:
        print("未能删除设置指南里的按钮（结构已变）")

# ---- 新功能：App 重命名/合并、批量删除、图表点选、与前一天对比 ----
APP_ALIAS_SWIFT = r'''

enum AppAlias {
    static let key = "appAliases"

    static func resolve(_ name: String) -> String {
        let aliases = UserDefaults.standard.dictionary(forKey: key) as? [String: String] ?? [:]
        return aliases[name] ?? name
    }

    static func add(from old: String, to new: String) {
        var aliases = UserDefaults.standard.dictionary(forKey: key) as? [String: String] ?? [:]
        for (k, v) in aliases where v == old {
            aliases[k] = new
        }
        aliases[old] = new
        UserDefaults.standard.set(aliases, forKey: key)
    }
}
'''

def _patch(name, pairs):
    f = next((q for q in files if q.name == name), None)
    if f is None:
        print("未找到文件:", name)
        return False
    t = files[f]
    for old, new in pairs:
        if old not in t:
            print("补丁未匹配（已跳过整个文件）:", name, "|", old.strip()[:40])
            return False
        t = t.replace(old, new, 1)
    files[f] = t
    return True

# 1) App 重命名 / 合并（在单个 App 详情页右上角的铅笔按钮）
_dh = next((q for q in files if q.name == "DateHelpers.swift"), None)
if _dh is not None and "enum AppAlias" not in files[_dh]:
    files[_dh] += APP_ALIAS_SWIFT
_ok1 = _dh is not None and _patch("AppDetailView.swift", [
    ("    let appName: String\n",
     "    let appName: String\n"
     "    @Environment(\\.modelContext) private var modelContext\n"
     "    @Environment(\\.dismiss) private var dismiss\n"
     "    @State private var showingRename = false\n"
     "    @State private var newName = \"\"\n"),
    ("    var body: some View {\n",
     "    private func renameApp(to rawName: String) {\n"
     "        let name = rawName.trimmingCharacters(in: .whitespacesAndNewlines)\n"
     "        guard !name.isEmpty, name != appName else { return }\n"
     "        for event in events where event.appName == appName {\n"
     "            event.appName = name\n"
     "        }\n"
     "        try? modelContext.save()\n"
     "        AppAlias.add(from: appName, to: name)\n"
     "        dismiss()\n"
     "    }\n\n"
     "    var body: some View {\n"),
    ("        .navigationTitle(appName)\n",
     "        .navigationTitle(appName)\n"
     "        .toolbar {\n"
     "            ToolbarItem(placement: .topBarTrailing) {\n"
     "                Button {\n"
     "                    newName = appName\n"
     "                    showingRename = true\n"
     "                } label: {\n"
     "                    Image(systemName: \"pencil\")\n"
     "                }\n"
     "            }\n"
     "        }\n"
     "        .alert(\"重命名 / 合并 App\", isPresented: $showingRename) {\n"
     "            TextField(\"新名称\", text: $newName)\n"
     "            Button(\"确定\") { renameApp(to: newName) }\n"
     "            Button(\"取消\", role: .cancel) {}\n"
     "        } message: {\n"
     "            Text(\"改成已有的 App 名称，就会把两者的记录合并。之后快捷指令再用旧名称记录，也会自动归到新名称。\")\n"
     "        }\n"),
])
if _ok1:
    _patch("LogAppEventIntent.swift", [
        ("let appName = appName.trimmingCharacters(in: .whitespaces)",
         "let appName = AppAlias.resolve(appName.trimmingCharacters(in: .whitespaces))"),
    ])
    print("已添加：App 重命名 / 合并（详情页右上角铅笔）")

# 2) 统计页：和前一天（上周）对比
if _patch("DashboardView.swift", [
    ("    var body: some View {\n",
     "    private var previousPeriodSessions: [Session] {\n"
     "        switch mode {\n"
     "        case .daily:\n"
     "            return StatsCalculator.sessions(for: DateHelpers.offsetDay(selectedDate, by: -1), in: allSessions)\n"
     "        case .weekly:\n"
     "            return StatsCalculator.sessions(forWeekOf: DateHelpers.offsetWeek(selectedDate, by: -1), in: allSessions)\n"
     "        }\n"
     "    }\n\n"
     "    private var compareText: (text: String, isUp: Bool)? {\n"
     "        let previous = StatsCalculator.stats(for: previousPeriodSessions).totalScreenTime\n"
     "        guard let change = StatsCalculator.percentChange(current: stats.totalScreenTime, previous: previous) else { return nil }\n"
     "        let word = mode == .daily ? \"前一天\" : \"上一周\"\n"
     "        let arrow = change > 0 ? \"↑\" : \"↓\"\n"
     "        return (\"较\\(word) \\(arrow)\\(abs(Int(change)))%（\\(word) \\(TimeFormatter.format(previous))）\", change > 0)\n"
     "    }\n\n"
     "    var body: some View {\n"),
    (".font(.system(size: 34, weight: .bold, design: .rounded))\n",
     ".font(.system(size: 34, weight: .bold, design: .rounded))\n\n"
     "                    if let compare = compareText {\n"
     "                        Text(compare.text)\n"
     "                            .font(.caption)\n"
     "                            .foregroundStyle(compare.isUp ? .red : .green)\n"
     "                    }\n"),
]):
    print("已添加：统计页与前一天（上周）对比")

# 3) 图表：点按柱子显示具体数值
if _patch("UsageBarChart.swift", [
    ("    var accentColor: Color = .blue\n",
     "    var accentColor: Color = .blue\n    @State private var selectedX: Int? = nil\n"),
    ("        .frame(height: 180)\n",
     "        .chartXSelection(value: $selectedX)\n"
     "        .overlay(alignment: .topLeading) {\n"
     "            if let x = selectedX {\n"
     "                Text(selectionText(x))\n"
     "                    .font(.caption.weight(.semibold))\n"
     "                    .padding(.horizontal, 8)\n"
     "                    .padding(.vertical, 4)\n"
     "                    .background(.thinMaterial, in: Capsule())\n"
     "            }\n"
     "        }\n"
     "        .frame(height: 180)\n"),
    ("    private func hourLabel(_ hour: Int) -> String {\n",
     "    private func selectionText(_ x: Int) -> String {\n"
     "        switch mode {\n"
     "        case .daily:\n"
     "            guard (0...23).contains(x) else { return \"\" }\n"
     "            return \"\\(x)时　\\(TimeFormatter.format(hourlyData[x] ?? 0))\"\n"
     "        case .weekly:\n"
     "            guard (1...7).contains(x) else { return \"\" }\n"
     "            return \"周\\(weekdayLabel(x))　\\(TimeFormatter.format(dailyData[x] ?? 0))\"\n"
     "        }\n"
     "    }\n\n"
     "    private func hourLabel(_ hour: Int) -> String {\n"),
]):
    print("已添加：图表点按显示具体数值")

# 4) 原始事件页：一键删除当前筛选结果
def _ev(old, new):
    global EVENT_LOG_VIEW
    assert old in EVENT_LOG_VIEW, old[:40]
    EVENT_LOG_VIEW = EVENT_LOG_VIEW.replace(old, new, 1)
_ev('    @State private var searchText = ""\n',
    '    @State private var searchText = ""\n    @State private var showDeleteConfirm = false\n')
_ev('    private func shiftDay(_ offset: Int) {',
    '''    private var isFiltering: Bool {
        filterByDate || dayPart != .all || !searchText.isEmpty
    }

    private func deleteFiltered() {
        for event in filteredEvents {
            modelContext.delete(event)
        }
        try? modelContext.save()
    }

    private func shiftDay(_ offset: Int) {''')
_ev('        .navigationTitle("原始事件")\n        .navigationBarTitleDisplayMode(.inline)',
    '''        .navigationTitle("原始事件")
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Button(role: .destructive) {
                    showDeleteConfirm = true
                } label: {
                    Image(systemName: "trash")
                }
                .disabled(filteredEvents.isEmpty)
            }
        }
        .alert("删除当前筛选结果？", isPresented: $showDeleteConfirm) {
            Button("删除 \\(filteredEvents.count) 条", role: .destructive) {
                deleteFiltered()
            }
            Button("取消", role: .cancel) {}
        } message: {
            Text(isFiltering
                 ? "将永久删除当前筛选出的 \\(filteredEvents.count) 条记录，无法撤销。"
                 : "当前没有设置任何筛选，将永久删除全部 \\(filteredEvents.count) 条记录，无法撤销。")
        }''')
print("已添加：原始事件页一键删除筛选结果")

# ---- 功能修改：原始事件页加入日期 / 时段筛选 ----
ev = next((p for p in files if p.name == "EventLogDebugView.swift"), None)
if ev is not None:
    files[ev] = EVENT_LOG_VIEW
    print("已添加：原始事件页的日期 / 上午下午筛选")

for p, t in files.items():
    p.write_text(t, encoding="utf-8")
print(f"汉化完成：共替换 {changed} 处")
