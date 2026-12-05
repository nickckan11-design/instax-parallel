# 賽日 Runbook — HackBiz 2026（今天 5 Dec 2026）

場地：CityUHK Yeung Building, LT-6 ｜ 報到 09:00 ｜ 頒獎 19:00 ｜ 全程 09:00–19:00

## 時間軸（要點）

| 時間 | 官方流程 | 我哋要做 |
|---|---|---|
| 09:00–10:00 | 報到（帶 HKID／學生證） | 已過；遲到即場問工作人員 |
| 10:00–11:00 | 開幕、AI 工具示範、挑戰公布 | **同時**：填 `CHALLENGE.md`；決定解法方向 |
| 11:00–15:00 | 建造時間（4 小時，中間有導師 check-in） | 砌網站；每 30 分鐘 checkpoint |
| 15:00–17:00 | 評審看網站 + 準備 pitch | 網站凍結、不要再大改；寫 pitch、練 |
| 17:00–19:00 | 各隊上台 + 頒獎 | 上台（4–5 分鐘 + Q&A） |

## 建造時間的節奏（11:00 起算）

- **11:00–11:30 定義**：讀題目、寫 `CHALLENGE.md`、一句話解法、決定網站結構。**唔好寫 code 之前未諗清楚。**
- **11:30–13:00 骨架**：hero / problem / solution / AI / business / evidence / team 七段齊全（先求有，再求好）。
- **12:00–12:30 第一次 checkpoint**：開一次 `http://localhost:4173` 確認能顯示，截圖存檔。
- **13:00–14:00 內容**：真實數據、圖表、demo 流程、用 browse 抓的實證（browse 已配對你部 Chrome，可以直接抓）。
- **14:00–14:30 打磨**：響應式（手機版）、字體、對齊、層次；`taste-skill` / `impeccable` 出手。
- **14:30–15:00 凍結**：離線測試、跑一次 demo、抄一份去 USB／云端。**之後唔好再大改**（評審 15:00 開始看網站）。

## 網絡掛咗怎算（重要）

- 網站係**純靜態**，離線可開 → 就算全場死網，評審仍然睇到網站。唔好依賴任何 CDN、字體 API、圖片 hotlink。
- 模型（MiniMax）要網絡。掛咗就用：
  1. 手上已有的文案／數據（`CHALLENGE.md` + 預先寫好的段落），
  2. `site/` 內既有素材，
  3. 必要時轉用機上其他 provider（`opencode models` 看仲有邊個 key）。
- 一個都不要用：本機 `localhost` / `local` provider 指向 `192.168.0.20:8080`（你哋自己屋企網段，喺 CityU 連唔到，唔好選 `qwen3.8-27b`）。

## 評審會睇乜（官方 FAQ，逐項對應）

1. **創意解難 + 對問題的清晰回應** → Hero 一句話 + Problem 段
2. **對真實世界／商業需求的理解** → Who It Affects + Business Case 段（要講到「邊個付錢」）
3. **有效使用 AI** → How AI Is Used 段（講清邊步交 AI、邊步人做、點解）
4. **網站與視覺的說服力** → 全站版面、圖表、截圖、手機版
5. **最終 pitch 的強度** → `PITCH.md` 講稿骨架

## 突發狀況

| 情況 | 做法 |
|---|---|
| 題目唔明／有歧義 | 立刻問導師（on-site coaches）；唔好自己亂猜題意 |
| 網站開唔到 | `bash serve.sh`；再唔得就直接 double click `site/index.html`（file:// 一樣睇到） |
| 個 AI 唔回應 | `opencode service status`；不行就 `opencode --standalone`；再不行讀 `~/.local/share/opencode/log/opencode.log` |
| 想抓真實資料但 browse 唔通 | `browse status`；relay 冇跑就 `browse serve &` |
| 隊友掉線 | 把進度寫入 `site/` + `CHALLENGE.md`，其他人接手唔會斷線 |
| 時間唔夠 | 砍功能唔砍內容：保證七段齊 + 一張好圖表 + 一句清楚 business case |

## 收尾（19:00 前）

- [ ] `site/` 完整複製去 USB / 云端
- [ ] `CHALLENGE.md`、`PITCH.md` 留檔（將來做 portfolio 用）
- [ ] 記低評審意見（頒獎時可能會講）→ 之後用嚟做 v2
