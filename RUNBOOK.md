# 賽日 Runbook — HackBiz 2026（今天 5 Dec 2026，CityUHK Yeung Building LT-6）

⚠️ 時間表用**現場投影**嗰份（官網嗰份唔準）。以呢份為準。

| 時間 | 流程 | 我哋要做 |
|---|---|---|
| 09:00–10:00 | Registration | 已過 |
| 10:00–12:00 | Opening Ceremony（公布 Instax Next 題目） | 已填 `CHALLENGE.md`、揀緊 idea |
| **11:00–15:30** | **AI Hackathon（4.5 小時）** | 砌 Buildwise 網站 |
| **15:30** | **Projection Submission Deadline（交網址）** | 死線，唔好遲 |
| 15:30–16:45 | 評審獨立看作品 + 準備 pitch | 網站凍結、練 pitch |
| **16:45–18:00** | **Top 8 隊伍上台：5 分鐘講 + 3 分鐘 Q&A + 觀眾投票**（LT-1） | 上台 |
| 18:00–19:00 | Award Ceremony | |

**兩個關鍵後果**
1. 只有 **頭 8 名**上台 → 網站質素 = 入場券。
2. 觀眾投票 → pitch 要「聽得明、記得住」，唔止要啱。

## 建造時間節奏（11:00 起算）

- **11:00–11:30 定 idea**：兩人各執一份紙，15 分鐘內揀定一個產品 idea + 一句 why → 填 `CHALLENGE.md` 同 `notes/idea-brainstorm.md`
- **11:30–12:30 寫齊文案**：business plan 全部段落（英文）寫完，落 `notes/site-copy.md`
  → **內容先於版面**：Buildwise 砌出嚟嘅版面靚唔靚，靠文案齊唔齊決定一半
- **12:30–13:30 Buildwise Build Mode**：貼 `BUILDWISE.md` 嘅 master prompt → 預覽
- **13:30–14:15 執**：逐段 follow-up prompt；補 3 個真圖表；執手機版
- **14:15–15:00 Deploy + 驗收**：拎公開網址、手機開一次、截圖存 `site/assets/`、寫好提交渠道
- **15:00–15:30 死線前**：交網址（提早 30 分鐘交，唔好 15:29 交）；之後唔好再改
- **15:30–16:45**：練 pitch（每人講一次、掐時間）、備 Q&A、充電、抄備份

## Buildwise 流程（deliverable 必須喺 Buildwise）

1. Chrome 開 https://buildwise.diy/ → **你自己登入/註冊**（驗證碼、付費你自己處理）
2. 登入後同我講一聲「Buildwise 登入咗」→ 我用 browse MCP 開 Build Mode、貼 prompt、睇預覽、撳 Deploy
3. 完整 prompt 同 follow-up prompts 全部喺 `BUILDWISE.md`
4. Deploy 完會有一個公開網址 → 呢個就係要交嘅 Projection

## 網絡掛咗點算

- Buildwise 需要網絡。掛咗：
  1. 手機開熱點做後備（手機數據通常比場地 Wi‑Fi 穩）
  2. 退返本地靜態站 `site/`（已做好、離線可開）頂住，之後再試返 Buildwise
  3. 唔好用 `local` / `localhost` provider（指向 192.168.0.20:8080，喺 CityU 一定連唔到）
- 模型用 **MiniMax**（`minimax-coding-plan`）。備用 provider：`opencode models` 睇仲有邊個 key。

## 評審五項（官方）對住做

1. 創意解難 + 清晰回應 → Hero 一句話 + Problem／Opportunity
2. 真實／商業需求理解 → **Business case：邊個付錢、幾多錢、幾多客、回本期** ← 最易漏、最易加分
3. 有效使用 AI → 講清邊步交 AI、邊步人做、點解（AI 帶嚟咗咩實際好處）
4. 網站同視覺說服力 → 版面、真圖表、競品對比表、手機版
5. Pitch 強度 → `PITCH.md`（5 分鐘版）

## 提交前自查（15:30 前）

- [ ] Buildwise Deploy 咗，網址喺手機都開到
- [ ] 冇 `[placeholder]`、冇 "TBD"、冇 Lorem ipsum
- [ ] 至少 3 個**真數據圖表**（唔係圖片）
- [ ] 有競品對比表同「我哋弱啲嘅地方」嘅坦白說明
- [ ] Business case 有：單價、成本、毛利、marketing 預算、首年客戶數、3 年收入
- [ ] 圖片係本地／AI 生成，冇 hotlink、冇 CDN
- [ ] 15:00 前交，唔好 15:29 交

## 突發狀況

| 情況 | 做法 |
|---|---|
| Buildwise 唔畀註冊 / 要升級 | 問導師（Bytewise 係工作坊 sponsor，通常有現場 code） |
| Buildwise 生成唔聽指令 | 改用 Chat Mode 出文案；必要時用本地站頂住 |
| 提唔交到網址 | 即刻搵導師／工作人員，問 projection 提交渠道（可能係 QR code 或表單） |
| 時間唔夠 | 砍功能唔砍內容：保證 Problem／Opportunity／Product／Business／Market 五段齊 + 3 個圖表 |
| 投影 / share screen 出事 | 手機版 + 截圖存 `site/assets/` 兩手準備 |

## 收尾

- [ ] `site/` + Buildwise 網址 兩份都抄去 USB／云端
- [ ] `CHALLENGE.md`、business plan、pitch 講稿留檔（之後 portfolio 用）
- [ ] 記低評審意見 → 之後做 v2
