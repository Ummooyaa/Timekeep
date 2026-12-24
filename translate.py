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


def _find(name):
    return next((q for q in files if q.name == name), None)


# =====================  Swift 源码模板  =====================

MAIN_TAB_VIEW = r"""import SwiftUI
import SwiftData
import Observation
import UniformTypeIdentifiers

@Observable
final class UIState {
    static let shared = UIState()

    var searchText = ""
    var page = 0
    var selectedDate = Date()
    var showingSetup = false
    var showDeleteConfirm = false
    var scrollTopTick = 0
}

/// 搜索框右边的按钮：第一页是说明，第二页是删除
struct TopRightButton: View {
    @Bindable private var ui = UIState.shared

    var body: some View {
        Group {
            if ui.page == 0 {
                Button {
                    ui.showingSetup = true
                } label: {
                    Image(systemName: "info.circle")
                }
            } else {
                Button(role: .destructive) {
                    ui.showDeleteConfirm = true
                } label: {
                    Image(systemName: "trash")
                }
            }
        }
        .font(.title3)
        .frame(width: 34, height: 34)
    }
}


/// 备份文件格式：全部事件 JSON
struct BackupEvent: Codable {
    var appName: String
    var eventType: String
    var timestamp: Date
}

struct BackupFile: Codable {
    var version: Int
    var exportedAt: Date
    var events: [BackupEvent]
}

struct BackupDocument: FileDocument {
    static var readableContentTypes: [UTType] { [.json] }
    var data: Data
    init(data: Data) { self.data = data }
    init(configuration: ReadConfiguration) throws {
        data = configuration.file.regularFileContents ?? Data()
    }
    func fileWrapper(configuration: WriteConfiguration) throws -> FileWrapper {
        FileWrapper(regularFileWithContents: data)
    }
}

/// 底部左下角：备份按钮（与右下角「顶部」对称）
struct BackupButton: View {
    @Environment(\.modelContext) private var modelContext
    @Query(sort: \AppEvent.timestamp, order: .forward) private var events: [AppEvent]
    @State private var showingExporter = false
    @State private var showingImporter = false
    @State private var exportDocument: BackupDocument?
    @State private var resultMessage: String?

    private var exportFileName: String {
        let f = DateFormatter()
        f.dateFormat = "yyyyMMdd-HHmm"
        return "Timekeep备份-\(f.string(from: Date()))"
    }

    private func makeExport() {
        let backup = BackupFile(
            version: 1,
            exportedAt: Date(),
            events: events.map { BackupEvent(appName: $0.appName, eventType: $0.eventType, timestamp: $0.timestamp) }
        )
        let encoder = JSONEncoder()
        encoder.dateEncodingStrategy = .iso8601
        encoder.outputFormatting = [.prettyPrinted, .sortedKeys]
        if let data = try? encoder.encode(backup) {
            exportDocument = BackupDocument(data: data)
            showingExporter = true
        } else {
            resultMessage = "导出失败，请重试"
        }
    }

    private func importBackup(from url: URL) {
        let scoped = url.startAccessingSecurityScopedResource()
        defer { if scoped { url.stopAccessingSecurityScopedResource() } }
        guard let data = try? Data(contentsOf: url) else {
            resultMessage = "读取备份文件失败"
            return
        }
        let decoder = JSONDecoder()
        decoder.dateDecodingStrategy = .iso8601
        let imported: [BackupEvent]
        if let file = try? decoder.decode(BackupFile.self, from: data) {
            imported = file.events
        } else if let list = try? decoder.decode([BackupEvent].self, from: data) {
            imported = list
        } else {
            resultMessage = "这不是 Timekeep 备份文件"
            return
        }
        var existing = Set(events.map { "\($0.appName)|\($0.eventType)|\($0.timestamp.timeIntervalSince1970)" })
        var added = 0
        for item in imported {
            let key = "\(item.appName)|\(item.eventType)|\(item.timestamp.timeIntervalSince1970)"
            guard !existing.contains(key) else { continue }
            existing.insert(key)
            modelContext.insert(AppEvent(appName: item.appName, eventType: item.eventType, timestamp: item.timestamp))
            added += 1
        }
        try? modelContext.save()
        resultMessage = "导入完成：新增 \(added) 条记录，重复的已跳过"
    }

    var body: some View {
        Menu {
            Button {
                makeExport()
            } label: {
                Label("导出备份（\(events.count) 条）", systemImage: "square.and.arrow.up")
            }
            Button {
                showingImporter = true
            } label: {
                Label("导入备份", systemImage: "square.and.arrow.down")
            }
        } label: {
            Label("备份", systemImage: "externaldrive")
                .font(.caption.weight(.semibold))
                .padding(.horizontal, 10)
                .padding(.vertical, 5)
                .background(Color.gray.opacity(0.18), in: Capsule())
        }
        .buttonStyle(.plain)
        .fileExporter(
            isPresented: $showingExporter,
            document: exportDocument,
            contentType: .json,
            defaultFilename: exportFileName
        ) { result in
            if case .failure = result {
                resultMessage = "导出失败，请重试"
            }
        }
        .fileImporter(isPresented: $showingImporter, allowedContentTypes: [.json]) { result in
            switch result {
            case .success(let url):
                importBackup(from: url)
            case .failure:
                resultMessage = "导入失败，请重试"
            }
        }
        .alert("备份", isPresented: Binding(
            get: { resultMessage != nil },
            set: { if !$0 { resultMessage = nil } }
        )) {
            Button("好", role: .cancel) { resultMessage = nil }
        } message: {
            Text(resultMessage ?? "")
        }
    }
}

/// 底部：页面小圆点 + 回到顶部按钮（占独立一行，不遮挡内容）
struct BottomBar: View {
    @Bindable private var ui = UIState.shared

    var body: some View {
        ZStack {
            HStack(spacing: 8) {
                ForEach(0..<2, id: \.self) { i in
                    Circle()
                        .fill(i == ui.page ? Color.primary : Color.gray.opacity(0.35))
                        .frame(width: 7, height: 7)
                }
            }

            HStack {
                BackupButton()
                Spacer()
                Button {
                    ui.scrollTopTick += 1
                } label: {
                    Label("顶部", systemImage: "arrow.up.to.line")
                        .font(.caption.weight(.semibold))
                        .padding(.horizontal, 10)
                        .padding(.vertical, 5)
                        .background(Color.gray.opacity(0.18), in: Capsule())
                }
                .buttonStyle(.plain)
            }
            .padding(.horizontal)
        }
        .padding(.vertical, 6)
    }
}

struct MainTabView: View {
    @Bindable private var ui = UIState.shared
    @Query(sort: \AppEvent.timestamp, order: .forward) private var events: [AppEvent]
    @State private var didPickInitialDate = false

    /// 凌晨打开时今天往往还没有记录，默认跳到最近有记录的那天，
    /// 免得列表和统计看起来像记录全丢了。只在启动时选一次，不跟用户手动切日期打架。
    private func pickInitialDate() {
        guard !didPickInitialDate, let last = events.last else { return }
        didPickInitialDate = true
        let cal = Calendar.current
        if last.timestamp < cal.startOfDay(for: Date()) {
            ui.selectedDate = last.timestamp
        }
    }

    private var earliestDate: Date? {
        events.first?.timestamp
    }

    private var isToday: Bool {
        Calendar.current.isDateInToday(ui.selectedDate)
    }

    private var isEarliestDay: Bool {
        guard let earliest = earliestDate else { return true }
        return Calendar.current.isDate(ui.selectedDate, inSameDayAs: earliest) || ui.selectedDate < earliest
    }

    private var searchBar: some View {
        HStack(spacing: 10) {
            HStack(spacing: 6) {
                Image(systemName: "magnifyingglass")
                    .foregroundStyle(.secondary)

                TextField("搜索 App", text: $ui.searchText)
                    .textInputAutocapitalization(.never)
                    .autocorrectionDisabled()
                    .submitLabel(.search)

                if !ui.searchText.isEmpty {
                    Button {
                        ui.searchText = ""
                    } label: {
                        Image(systemName: "xmark.circle.fill")
                            .foregroundStyle(.secondary)
                    }
                    .buttonStyle(.plain)
                }
            }
            .padding(.horizontal, 10)
            .padding(.vertical, 8)
            .background(Color.gray.opacity(0.15), in: RoundedRectangle(cornerRadius: 10))

            TopRightButton()
        }
        .padding(.horizontal)
        .padding(.top, 6)
    }

    private var dateBar: some View {
        HStack {
            Button {
                ui.selectedDate = DateHelpers.offsetDay(ui.selectedDate, by: -1)
            } label: {
                Image(systemName: "chevron.left")
                    .font(.body.weight(.semibold))
            }
            .disabled(isEarliestDay)

            Spacer()

            DateJumpButton(
                label: CNDate.navLabel(ui.selectedDate),
                selectedDate: $ui.selectedDate,
                earliestDate: earliestDate
            )

            Spacer()

            Button {
                ui.selectedDate = DateHelpers.offsetDay(ui.selectedDate, by: 1)
            } label: {
                Image(systemName: "chevron.right")
                    .font(.body.weight(.semibold))
            }
            .disabled(isToday)
        }
        .padding(.horizontal)
        .padding(.vertical, 10)
    }

    var body: some View {
        NavigationStack {
            VStack(spacing: 0) {
                searchBar
                dateBar

                TabView(selection: $ui.page) {
                    DashboardView()
                        .tag(0)

                    EventLogDebugView()
                        .tag(1)
                }
                .tabViewStyle(.page(indexDisplayMode: .never))

                BottomBar()
            }
            .navigationDestination(for: String.self) { appName in
                AppDetailView(appName: appName)
            }
            .navigationTitle("Timekeep 屏幕使用时间线")
            .navigationBarTitleDisplayMode(.inline)
            .sheet(isPresented: $ui.showingSetup) {
                SetupGuideView()
            }
            .onAppear { pickInitialDate() }
            .onChange(of: events.count) { _, _ in pickInitialDate() }
        }
    }
}
"""

DASHBOARD_VIEW = r"""import SwiftUI
import SwiftData

struct DashboardView: View {
    @Query(sort: \AppEvent.timestamp, order: .forward) private var events: [AppEvent]

    private func computeStats() -> PeriodStats {
        let all = SessionCache.sessions(from: Array(events))
        return StatsCalculator.stats(for: StatsCalculator.sessions(for: UIState.shared.selectedDate, in: all))
    }

    var body: some View {
        let stats = computeStats()
        let searchText = UIState.shared.searchText
        let apps = stats.appBreakdown.filter {
            searchText.isEmpty || $0.appName.localizedCaseInsensitiveContains(searchText)
        }

        ScrollViewReader { proxy in
            ScrollView {
                VStack(spacing: 20) {
                    VStack(spacing: 4) {
                        Text("总使用时长")
                            .font(.subheadline)
                            .foregroundStyle(ColorGenerator.subtitleColor)

                        Text(TimeFormatter.format(stats.totalScreenTime))
                            .font(.system(size: 34, weight: .bold, design: .rounded))
                    }
                    .padding(.top, 8)

                    if apps.isEmpty {
                        Text(stats.appBreakdown.isEmpty
                             ? (events.isEmpty ? "还没有使用记录" : "这一天没有使用记录（共 \(events.count) 条记录，点日期可切换）")
                             : "没有匹配的 App")
                            .font(.subheadline)
                            .foregroundStyle(ColorGenerator.subtitleColor)
                            .padding(.top, 20)
                    } else {
                        VStack(alignment: .leading, spacing: 0) {
                            Text("最常使用")
                                .font(.headline)
                                .padding(.horizontal)
                                .padding(.bottom, 8)

                            let maxTime = stats.appBreakdown.first?.totalTime ?? 1

                            ForEach(apps) { appStats in
                                NavigationLink(value: appStats.appName) {
                                    AppUsageRow(stats: appStats, maxTime: maxTime)
                                        .padding(.horizontal)
                                        .padding(.vertical, 6)
                                }
                                .buttonStyle(.plain)
                            }
                        }
                    }
                }
                .padding(.bottom)
                .id("dashTop")
            }
            .scrollDismissesKeyboard(.immediately)
            .onChange(of: UIState.shared.scrollTopTick) { _, _ in
                if UIState.shared.page == 0 {
                    withAnimation {
                        proxy.scrollTo("dashTop", anchor: .top)
                    }
                }
            }
        }
    }
}
"""

APP_DETAIL_VIEW = r"""import SwiftUI
import SwiftData

struct AppDetailView: View {
    let appName: String

    @Environment(\.modelContext) private var modelContext
    @Environment(\.dismiss) private var dismiss
    @Query(sort: \AppEvent.timestamp, order: .forward) private var events: [AppEvent]
    @State private var selectedDate: Date = .now
    @State private var showingRename = false
    @State private var newName = ""

    private var earliestDate: Date? {
        events.first?.timestamp
    }

    private var allSessions: [Session] {
        SessionCache.sessions(from: Array(events))
    }

    private var appSessions: [Session] {
        StatsCalculator.sessions(for: appName, in: allSessions)
    }

    private var daySessions: [Session] {
        StatsCalculator.sessions(for: selectedDate, in: appSessions)
    }

    private var stats: PeriodStats {
        StatsCalculator.stats(for: daySessions)
    }

    private var appColor: Color {
        ColorGenerator.color(for: appName)
    }

    private var sortedSessions: [Session] {
        daySessions.sorted { $0.startTime > $1.startTime }
    }

    private var isToday: Bool {
        Calendar.current.isDateInToday(selectedDate)
    }

    private var isEarliestDay: Bool {
        guard let earliest = earliestDate else { return true }
        return Calendar.current.isDate(selectedDate, inSameDayAs: earliest) || selectedDate < earliest
    }

    private var averageSessionText: String {
        guard !daySessions.isEmpty else { return "—" }
        let total = daySessions.compactMap(\.duration).reduce(0, +)
        let avg = total / Double(daySessions.count)
        return TimeFormatter.format(avg)
    }

    private func renameApp(to rawName: String) {
        let name = rawName.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !name.isEmpty, name != appName else { return }
        for event in events where event.appName == appName {
            event.appName = name
        }
        try? modelContext.save()
        AppAlias.add(from: appName, to: name)
        dismiss()
    }

    var body: some View {
        ScrollView {
            VStack(spacing: 20) {
                HStack {
                    Button {
                        selectedDate = DateHelpers.offsetDay(selectedDate, by: -1)
                    } label: {
                        Image(systemName: "chevron.left")
                            .font(.body.weight(.semibold))
                    }
                    .disabled(isEarliestDay)

                    Spacer()

                    DateJumpButton(
                        label: CNDate.navLabel(selectedDate),
                        selectedDate: $selectedDate,
                        earliestDate: earliestDate
                    )

                    Spacer()

                    Button {
                        selectedDate = DateHelpers.offsetDay(selectedDate, by: 1)
                    } label: {
                        Image(systemName: "chevron.right")
                            .font(.body.weight(.semibold))
                    }
                    .disabled(isToday)
                }
                .padding(.horizontal)

                VStack(spacing: 4) {
                    Text("总使用时长")
                        .font(.subheadline)
                        .foregroundStyle(ColorGenerator.subtitleColor)

                    Text(TimeFormatter.format(stats.totalScreenTime))
                        .font(.system(size: 34, weight: .bold, design: .rounded))
                }

                HStack(spacing: 12) {
                    summaryCard(label: "使用次数", value: "\(daySessions.count)")
                    summaryCard(label: "平均时长", value: averageSessionText)
                }
                .padding(.horizontal)

                if sortedSessions.isEmpty {
                    Text("这一天没有使用记录")
                        .font(.subheadline)
                        .foregroundStyle(ColorGenerator.subtitleColor)
                        .padding(.top, 10)
                } else {
                    VStack(alignment: .leading, spacing: 0) {
                        Text("使用记录")
                            .font(.headline)
                            .padding(.horizontal)
                            .padding(.bottom, 8)

                        ForEach(sortedSessions) { session in
                            SessionRow(session: session, color: appColor)
                                .padding(.horizontal)
                        }
                    }
                }
            }
            .padding(.vertical)
        }
        .navigationTitle(appName)
        .navigationBarTitleDisplayMode(.inline)
        .onAppear {
            selectedDate = UIState.shared.selectedDate
        }
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Button {
                    newName = appName
                    showingRename = true
                } label: {
                    Image(systemName: "pencil")
                }
            }
        }
        .alert("重命名 / 合并 App", isPresented: $showingRename) {
            TextField("新名称", text: $newName)
            Button("确定") { renameApp(to: newName) }
            Button("取消", role: .cancel) {}
        } message: {
            Text("改成已有的 App 名称，就会把两者的记录合并。之后快捷指令再用旧名称记录，也会自动归到新名称。")
        }
    }

    private func summaryCard(label: String, value: String) -> some View {
        VStack(spacing: 4) {
            Text(value)
                .font(.title3.weight(.semibold))
            Text(label)
                .font(.caption)
                .foregroundStyle(ColorGenerator.subtitleColor)
        }
        .frame(maxWidth: .infinity)
        .padding(.vertical, 12)
        .background(.quaternary.opacity(0.5), in: RoundedRectangle(cornerRadius: 12))
    }
}
"""

EVENT_LOG_VIEW = r"""import SwiftUI
import SwiftData

struct EventLogDebugView: View {
    @Query(sort: \AppEvent.timestamp, order: .reverse) private var events: [AppEvent]
    @Environment(\.modelContext) private var modelContext
    @Bindable private var ui = UIState.shared

    @State private var parts: Set<DayPart> = []

    enum DayPart: String, CaseIterable, Identifiable {
        case morning = "上午"
        case afternoon = "下午"
        case evening = "晚上"

        var id: String { rawValue }

        var hours: Range<Int> {
            switch self {
            case .morning: return 0..<12
            case .afternoon: return 12..<18
            case .evening: return 18..<24
            }
        }
    }

    private let timeFormatter: DateFormatter = {
        let f = DateFormatter()
        f.locale = Locale(identifier: "zh_CN")
        f.dateFormat = "HH:mm:ss"
        return f
    }()

    /// 事件按时间倒序，所以只扫描到所选日期为止，不用逐条比较日历
    private func eventsOfDay(_ date: Date) -> [AppEvent] {
        let cal = Calendar.current
        let start = cal.startOfDay(for: date)
        let end = cal.date(byAdding: .day, value: 1, to: start) ?? start
        var result: [AppEvent] = []
        for event in events {
            let t = event.timestamp
            if t >= end { continue }
            if t < start { break }
            result.append(event)
        }
        return result
    }

    private func applyFilters(_ day: [AppEvent]) -> [AppEvent] {
        let cal = Calendar.current
        let query = ui.searchText
        return day.filter { event in
            if !query.isEmpty && !event.appName.localizedCaseInsensitiveContains(query) {
                return false
            }
            if !parts.isEmpty {
                let hour = cal.component(.hour, from: event.timestamp)
                if !parts.contains(where: { $0.hours.contains(hour) }) {
                    return false
                }
            }
            return true
        }
    }

    private func deleteAll(_ list: [AppEvent]) {
        for event in list {
            modelContext.delete(event)
        }
        try? modelContext.save()
    }

    private func chip(_ part: DayPart) -> some View {
        let on = parts.contains(part)
        return Button {
            if on {
                parts.remove(part)
            } else {
                parts.insert(part)
            }
        } label: {
            Text(part.rawValue)
                .font(.caption.weight(.semibold))
                .padding(.horizontal, 10)
                .padding(.vertical, 5)
                .foregroundStyle(on ? Color.white : Color.primary)
                .background(on ? Color.accentColor : Color.gray.opacity(0.2), in: Capsule())
        }
        .buttonStyle(.plain)
    }

    var body: some View {
        let day = eventsOfDay(ui.selectedDate)
        let list = applyFilters(day)
        let isFiltering = !ui.searchText.isEmpty || !parts.isEmpty
        let dayLabel = CNDate.fullLabel(ui.selectedDate)

        VStack(spacing: 0) {
            HStack(spacing: 8) {
                Text("时间线（\(list.count)/\(day.count)）")
                    .font(.subheadline.weight(.semibold))
                    .foregroundStyle(.secondary)

                Spacer()

                ForEach(DayPart.allCases) { part in
                    chip(part)
                }
            }
            .padding(.horizontal)
            .padding(.vertical, 8)

            ScrollViewReader { proxy in
            List {
                if list.isEmpty {
                    Text("没有符合条件的事件")
                        .foregroundStyle(.secondary)
                }

                ForEach(list, id: \.id) { event in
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
            .listStyle(.plain)
            .scrollDismissesKeyboard(.immediately)
            .onChange(of: UIState.shared.scrollTopTick) { _, _ in
                if UIState.shared.page == 1, let first = list.first {
                    withAnimation {
                        proxy.scrollTo(first.id, anchor: .top)
                    }
                }
            }
            }
        }
        .alert("删除当前筛选结果？", isPresented: $ui.showDeleteConfirm) {
            if list.isEmpty {
                Button("好", role: .cancel) {}
            } else {
                Button("删除 \(list.count) 条", role: .destructive) {
                    deleteAll(list)
                }
                Button("取消", role: .cancel) {}
            }
        } message: {
            Text(list.isEmpty
                 ? "当前没有符合条件的记录可删除。"
                 : (isFiltering
                    ? "将永久删除\(dayLabel)中当前筛选出的 \(list.count) 条记录，无法撤销。"
                    : "将永久删除\(dayLabel)的全部 \(list.count) 条记录，无法撤销。"))
        }
    }
}
"""

DATE_EXTRA = r"""

enum CNDate {
    static let locale = Locale(identifier: "zh_CN")

    /// 例如 "12月14日 星期一"（不是今年则带年份）
    static func fullLabel(_ date: Date) -> String {
        let f = DateFormatter()
        f.locale = locale
        let sameYear = Calendar.current.isDate(date, equalTo: Date(), toGranularity: .year)
        f.dateFormat = sameYear ? "M月d日 EEEE" : "yyyy年M月d日 EEEE"
        return f.string(from: date)
    }

    /// 例如 "今天 · 12月14日 星期一"
    static func navLabel(_ date: Date) -> String {
        let cal = Calendar.current
        let base = fullLabel(date)
        if cal.isDateInToday(date) { return "今天 · " + base }
        if cal.isDateInYesterday(date) { return "昨天 · " + base }
        return base
    }
}

enum AppAlias {
    static let key = "appAliases"

    /// 内置别名：这些名字统一记成 Safari，打开 / 关闭怎么填都能配上对
    static let builtIn: [String: String] = [
        "Safari浏览器": "Safari",
        "Safari 浏览器": "Safari",
        "Safari瀏覽器": "Safari",
        "Safari 瀏覽器": "Safari",
    ]

    /// 苹果自带 App 的中文名 -> 英文名（只用来找图标，不改显示的名字）
    static let appleNames: [String: String] = [
        "邮件": "Mail", "郵件": "Mail",
        "信息": "Messages", "訊息": "Messages",
        "日历": "Calendar", "行事曆": "Calendar",
        "备忘录": "Notes", "備忘錄": "Notes",
        "提醒事项": "Reminders", "提醒事項": "Reminders",
        "地图": "Maps", "地圖": "Maps",
        "天气": "Weather", "天氣": "Weather",
        "相机": "Camera", "相機": "Camera",
        "照片": "Photos",
        "时钟": "Clock", "時鐘": "Clock",
        "设置": "Settings", "設定": "Settings",
        "文件": "Files", "檔案": "Files",
        "音乐": "Music", "音樂": "Music",
        "播客": "Podcasts",
        "健康": "Health",
        "钱包": "Wallet", "錢包": "Wallet",
        "电话": "Phone", "電話": "Phone",
        "通讯录": "Contacts", "聯絡人": "Contacts",
        "查找": "Find My", "尋找": "Find My",
        "快捷指令": "Shortcuts", "捷徑": "Shortcuts",
        "语音备忘录": "Voice Memos", "語音備忘錄": "Voice Memos",
        "家庭": "Home",
        "健身": "Fitness",
        "图书": "Books", "書籍": "Books",
        "翻译": "Translate", "翻譯": "Translate",
        "计算器": "Calculator", "計算機": "Calculator",
        "指南针": "Compass", "指南針": "Compass",
        "放大器": "Magnifier",
        "测距仪": "Measure", "測距儀": "Measure",
        "提示": "Tips",
        "无边记": "Freeform", "無邊記": "Freeform",
    ]

    static func appleKey(_ name: String) -> String {
        appleNames[name] ?? name
    }

    static func resolve(_ name: String) -> String {
        let aliases = UserDefaults.standard.dictionary(forKey: key) as? [String: String] ?? [:]
        if let mapped = aliases[name] { return mapped }
        return builtIn[name] ?? name
    }

    static func add(from old: String, to new: String) {
        var aliases = UserDefaults.standard.dictionary(forKey: key) as? [String: String] ?? [:]
        for (k, v) in aliases where v == old {
            aliases[k] = new
        }
        aliases[old] = new
        UserDefaults.standard.set(aliases, forKey: key)
        SessionCache.invalidate()
    }
}

enum SessionCache {
    private static var key = ""
    private static var cached: [Session] = []

    static func invalidate() {
        key = ""
    }

    static func sessions(from events: [AppEvent]) -> [Session] {
        let first = events.first?.timestamp.timeIntervalSince1970 ?? 0
        let last = events.last?.timestamp.timeIntervalSince1970 ?? 0
        let k = "\(events.count)|\(first)|\(last)"
        if k == key {
            return cached
        }
        let result = SessionComputer.computeSessions(from: events)
        cached = result
        key = k
        return result
    }
}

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
                    .environment(\.locale, Locale(identifier: "zh_CN"))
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
"""

# =====================  兼容性检查 + 应用  =====================
_need = ["func computeSessions(from", "func sessions(for date:", "func sessions(for appName:",
         "func stats(for sessions:", "AppUsageStats", "struct AppUsageRow", "struct SessionRow",
         "struct AppIconSquare", "ColorGenerator", "TimeFormatter", "struct SetupGuideView",
         "struct DashboardView", "struct AppDetailView", "struct MainTabView", "struct EventLogDebugView"]
_targets = ["MainTabView.swift", "DashboardView.swift", "AppDetailView.swift",
            "EventLogDebugView.swift", "DateHelpers.swift", "SetupGuideView.swift"]
_all = "\n".join(files.values())
_missing = [k for k in _need if k not in _all]
_absent = [n for n in _targets if _find(n) is None]

if _missing or _absent:
    print("【警告】源码结构与预期不符，已跳过界面改造，只做了文字汉化：", _missing, _absent)
else:
    files[_find("MainTabView.swift")] = MAIN_TAB_VIEW
    files[_find("DashboardView.swift")] = DASHBOARD_VIEW
    files[_find("AppDetailView.swift")] = APP_DETAIL_VIEW
    files[_find("EventLogDebugView.swift")] = EVENT_LOG_VIEW
    _dh = _find("DateHelpers.swift")
    files[_dh] = "import SwiftUI\n" + files[_dh] + DATE_EXTRA

    # 设置指南里删除“查看原始事件”按钮
    _sg = _find("SetupGuideView.swift")
    _pat = _re_mod.compile(r"\n[ \t]*// Debug: raw event log\s*NavigationLink \{.*?\.padding\(\.top, 8\)", _re_mod.S)
    if _pat.search(files[_sg]):
        files[_sg] = _pat.sub("", files[_sg], count=1)

    # 苹果自带 App（含中文名）统一使用系统图标
    _fe = _find("AppIconFetcher.swift")
    if _fe is not None:
        _t = files[_fe]
        _pairs = [
            ("    func sfSymbol(for appName: String) -> String? {\n        Self.sfSymbols[appName]\n    }",
             "    func sfSymbol(for appName: String) -> String? {\n"
             "        Self.sfSymbols[appName] ?? Self.sfSymbols[AppAlias.appleKey(AppAlias.resolve(appName))]\n    }"),
            ("    func icon(for appName: String) -> UIImage? {\n",
             "    func icon(for appName: String) -> UIImage? {\n        if sfSymbol(for: appName) != nil { return nil }\n"),
            ('if Self.sfSymbols[appName] != nil || appName == "Timekeep" { return }',
             'if sfSymbol(for: appName) != nil || appName == "Timekeep" { return }'),
        ]
        if all(o in _t for o, _ in _pairs):
            for o, n in _pairs:
                _t = _t.replace(o, n, 1)
            files[_fe] = _t
        else:
            print("提示：图标文件结构已变，苹果自带 App 中文名图标补丁已跳过")

    # 快捷指令再用旧名称记录时，自动归到合并后的新名称
    _it = _find("LogAppEventIntent.swift")
    _old = "let appName = appName.trimmingCharacters(in: .whitespaces)"
    if _it is not None and _old in files[_it]:
        files[_it] = files[_it].replace(
            _old, "let appName = AppAlias.resolve(appName.trimmingCharacters(in: .whitespaces))", 1)
    else:
        print("提示：未能接入 App 合并别名（快捷指令文件结构已变），合并后旧名称新记录不会自动归并")

    print("已完成界面改造：固定顶部 Timekeep + 搜索框，左右两页，仅按天统计，无图表，中文星期")

# =====================  版本号（每次更新请把 APP_VERSION 往上加）  =====================
import datetime as _dt
APP_VERSION = "1.2.6"
APP_BUILD = _dt.datetime.now().strftime("%m%d%H%M")
_pbx = root.parent / "Timekeep.xcodeproj" / "project.pbxproj"
if _pbx.exists():
    _t = _pbx.read_text(encoding="utf-8")
    _t = _re_mod.sub(r"MARKETING_VERSION = [^;]+;", "MARKETING_VERSION = %s;" % APP_VERSION, _t)
    _t = _re_mod.sub(r"CURRENT_PROJECT_VERSION = [^;]+;", "CURRENT_PROJECT_VERSION = %s;" % APP_BUILD, _t)
    _pbx.write_text(_t, encoding="utf-8")
    print("版本号已更新：%s（构建 %s）" % (APP_VERSION, APP_BUILD))
_sg2 = _find("SetupGuideView.swift")
if _sg2 is not None and "// Delete all data" in files[_sg2] and "CFBundleShortVersionString" not in files[_sg2]:
    files[_sg2] = files[_sg2].replace(
        "                    // Delete all data\n",
        '                    Text("版本 \\(Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? "") (\\(Bundle.main.infoDictionary?["CFBundleVersion"] as? String ?? ""))")\n'
        "                        .font(.caption)\n"
        "                        .foregroundStyle(.secondary)\n"
        "                        .frame(maxWidth: .infinity)\n"
        "                        .padding(.top, 8)\n\n"
        "                    // Delete all data\n", 1)

for p, t in files.items():
    p.write_text(t, encoding="utf-8")
print(f"汉化完成：共替换 {changed} 处")
