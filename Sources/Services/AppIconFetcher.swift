import SwiftUI

@MainActor
final class AppIconFetcher: ObservableObject {
    static let shared = AppIconFetcher()

    /// In-memory cache of loaded images
    private var memoryCache: [String: UIImage] = [:]

    /// Apps we've attempted to fetch, with the date of the last attempt.
    /// Failed fetches are retried after 24 hours.
    private var attempted: [String: Date] = [:]

    /// Known Apple apps → SF Symbol mapping (not on App Store)
    private static let sfSymbols: [String: String] = [
        "Safari": "safari.fill",
        "Mail": "envelope.fill",
        "Messages": "message.fill",
        "Calendar": "calendar",
        "Notes": "note.text",
        "Reminders": "checklist",
        "Maps": "map.fill",
        "Weather": "cloud.sun.fill",
        "Camera": "camera.fill",
        "Photos": "photo.fill",
        "Clock": "clock.fill",
        "Settings": "gear",
        "Files": "folder.fill",
        "App Store": "bag.fill",
        "Music": "music.note",
        "Podcasts": "antenna.radiowaves.left.and.right",
        "News": "newspaper.fill",
        "Health": "heart.fill",
        "Wallet": "creditcard.fill",
        "FaceTime": "video.fill",
        "Phone": "phone.fill",
        "Contacts": "person.crop.circle.fill",
        "Find My": "location.fill",
        "Shortcuts": "apps.iphone",
        "Voice Memos": "waveform",
        "Home": "house.fill",
        "Fitness": "figure.run",
        "Freeform": "scribble.variable",
        "Books": "book.fill",
        "Translate": "character.bubble.fill",
        "Calculator": "plusminus",
        "Compass": "safari",
        "Magnifier": "magnifyingglass",
        "Measure": "ruler.fill",
        "Tips": "lightbulb.fill",
    ]

    /// 搜索别名：中国区下架或商店名与中文名对不上的 App，用别名去查，
    /// 匹配校验也按别名算（欧易 -> OKX、币安 -> Binance）。
    private static let searchAliases: [String: String] = [
        "欧易": "OKX",
        "币安": "Binance",
    ]

    /// 手动图标：侧载 App 不在 App Store，指向各自 GitHub 仓库的图标原图。
    private static let manualIconURLs: [String: String] = [
        "LiveContainer": "https://raw.githubusercontent.com/LiveContainer/LiveContainer/main/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon1024.png",
        "MiniWatts": "https://raw.githubusercontent.com/ResistanceTo/MiniWatts/master/docs/icon.png",
        "Timekeep": "https://raw.githubusercontent.com/Ummooyaa/Timekeep/main/Sources/Assets.xcassets/AppIcon.appiconset/AppIcon.png",
    ]

    private init() {
        loadAttemptedSet()
        migrateClearIconCache()
        migrateClearAttemptedForCountryFix()
    }

    /// Returns cached icon or nil. Triggers a background fetch if not yet attempted.
    func icon(for appName: String) -> UIImage? {
        if let cached = memoryCache[appName] {
            return cached
        }

        // Try loading from disk
        if let diskImage = loadFromDisk(appName: appName) {
            memoryCache[appName] = diskImage
            return diskImage
        }

        // Trigger fetch if we haven't tried recently
        if !isRecentlyAttempted(appName) {
            Task {
                await fetchAndCache(appName: appName)
            }
        }

        return nil
    }

    /// SF Symbol name for known Apple apps, if any
    func sfSymbol(for appName: String) -> String? {
        Self.sfSymbols[appName]
    }

    /// Force a fetch attempt (e.g. called from the intent on first event)
    func fetchIfNeeded(appName: String) async {
        guard !isRecentlyAttempted(appName) else { return }
        guard loadFromDisk(appName: appName) == nil else { return }
        await fetchAndCache(appName: appName)
    }

    // MARK: - Private

    private func isRecentlyAttempted(_ appName: String) -> Bool {
        guard let lastAttempt = attempted[appName] else { return false }
        return Date().timeIntervalSince(lastAttempt) < 86_400 // 24 hours
    }

    private func fetchAndCache(appName: String) async {
        attempted[appName] = Date()
        saveAttemptedSet()

        // 侧载 App 不在商店：走手动图标表（含 Timekeep 自己，
        // UIImage(named: "AppIcon") 读不到 appiconset 里的图标）
        if let manual = Self.manualIconURLs[appName], let iconURL = URL(string: manual) {
            await downloadAndCache(iconURL: iconURL, appName: appName)
            return
        }

        // Skip Apple apps (SF Symbols) and our own app (bundled icon)
        if Self.sfSymbols[appName] != nil || appName == "Timekeep" { return }

        // 中文名先查中国区（微信/豆包/支付宝在美区名字对不上会被丢弃），
        // 英文名先查美区；一个区没匹配上再查另一个区。
        let searchTerm = Self.searchAliases[appName] ?? appName
        let countries = containsCJK(searchTerm) ? ["CN", "US"] : ["US", "CN"]
        for country in countries {
            guard let url = searchURL(for: searchTerm, country: country) else { continue }
            do {
                let (data, _) = try await URLSession.shared.data(from: url)
                guard let result = try? JSONDecoder().decode(ITunesSearchResult.self, from: data),
                      let firstApp = result.results.first,
                      isGoodMatch(searchName: searchTerm, trackName: firstApp.trackName ?? ""),
                      let iconURL = URL(string: firstApp.artworkUrl512 ?? firstApp.artworkUrl100) else {
                    continue
                }
                if await downloadAndCache(iconURL: iconURL, appName: appName) {
                    return
                }
            } catch {
                // 换下一个区继续试；都失败就保留彩色字母占位
                continue
            }
        }
    }

    /// 下载图标并写入磁盘 + 内存缓存，成功返回 true。
    @discardableResult
    private func downloadAndCache(iconURL: URL, appName: String) async -> Bool {
        do {
            let (imageData, _) = try await URLSession.shared.data(from: iconURL)
            guard let image = UIImage(data: imageData) else { return false }
            saveToDisk(appName: appName, data: imageData)
            attempted.removeValue(forKey: appName)
            saveAttemptedSet()
            memoryCache[appName] = image
            return true
        } catch {
            return false
        }
    }

    private func containsCJK(_ text: String) -> Bool {
        text.unicodeScalars.contains { (0x4E00...0x9FFF).contains($0.value) }
    }

    private func isGoodMatch(searchName: String, trackName: String) -> Bool {
        let search = searchName.lowercased()
        let track = trackName.lowercased()
        // Either name contains the other (handles "Discord" vs "Discord - Chat, Talk & Hangout")
        return search.contains(track) || track.contains(search)
    }

    private func searchURL(for appName: String, country: String) -> URL? {
        var components = URLComponents(string: "https://itunes.apple.com/search")
        components?.queryItems = [
            URLQueryItem(name: "term", value: appName),
            URLQueryItem(name: "entity", value: "software"),
            URLQueryItem(name: "limit", value: "1"),
            URLQueryItem(name: "country", value: country),
        ]
        return components?.url
    }

    // MARK: - Disk cache

    private var cacheDirectory: URL {
        let dir = FileManager.default.urls(for: .cachesDirectory, in: .userDomainMask)[0]
            .appendingPathComponent("AppIcons", isDirectory: true)
        try? FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        return dir
    }

    private func fileName(for appName: String) -> String {
        appName.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? appName
    }

    private func saveToDisk(appName: String, data: Data) {
        let file = cacheDirectory.appendingPathComponent(fileName(for: appName) + ".png")
        try? data.write(to: file)
    }

    private func loadFromDisk(appName: String) -> UIImage? {
        let file = cacheDirectory.appendingPathComponent(fileName(for: appName) + ".png")
        guard let data = try? Data(contentsOf: file) else { return nil }
        return UIImage(data: data)
    }

    /// One-time migration: clear all cached icons so they are re-fetched with name validation.
    private func migrateClearIconCache() {
        let key = "didMigrateIconValidation"
        guard !UserDefaults.standard.bool(forKey: key) else { return }
        UserDefaults.standard.set(true, forKey: key)

        // Remove all cached icon PNGs (but keep attempted.json)
        if let files = try? FileManager.default.contentsOfDirectory(at: cacheDirectory, includingPropertiesForKeys: nil) {
            for file in files where file.pathExtension == "png" {
                try? FileManager.default.removeItem(at: file)
            }
        }
        // Clear in-memory state so everything is re-fetched
        memoryCache = [:]
        attempted = [:]
        saveAttemptedSet()
    }

    /// 一次性迁移（v1.2.4 图标修复）：只清失败记录，保留已抓到的好图标，
    /// 让微信/豆包/支付宝等立刻重试，不用等 24 小时冷却。
    private func migrateClearAttemptedForCountryFix() {
        let key = "didMigrateIconCountryFixV1"
        guard !UserDefaults.standard.bool(forKey: key) else { return }
        UserDefaults.standard.set(true, forKey: key)
        attempted = [:]
        saveAttemptedSet()
    }

    private var attemptedSetFile: URL {
        cacheDirectory.appendingPathComponent("attempted.json")
    }

    private func saveAttemptedSet() {
        let data = try? JSONEncoder().encode(attempted)
        try? data?.write(to: attemptedSetFile)
    }

    private func loadAttemptedSet() {
        guard let data = try? Data(contentsOf: attemptedSetFile) else { return }
        // Migrate from old format (array of strings) if needed
        if let dict = try? JSONDecoder().decode([String: Date].self, from: data) {
            attempted = dict
        } else if (try? JSONDecoder().decode([String].self, from: data)) != nil {
            // Old format (array of names): drop it so those apps get retried now
            attempted = [:]
        }
    }
}

// MARK: - iTunes API model

private struct ITunesSearchResult: Decodable {
    let resultCount: Int
    let results: [ITunesApp]
}

private struct ITunesApp: Decodable {
    let trackName: String?
    let bundleId: String?
    let artworkUrl100: String
    let artworkUrl512: String?
}
