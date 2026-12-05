# HANDOFF — 換 session 繼續做（2026-12-05 約 11:45）

## 任務一句講晒

Genesis **HackBiz 2026**（今日，CityUHK Yeung Building LT-6）。
官方題目：**Instax Next** —— 假設你係 Fujifilm 嘅 lead product manager，向 CEO 講新產品 idea、
同現有產品有咩唔同、點樣幫 Fujifilm 賺錢。
交付物：**一個用 Buildwise 砌嘅網站**（業務計劃：marketing、成本估算、會有幾多客戶）。

## 現場時間表（用現場投影嗰份，唔好用官網）

| 時間 | 流程 |
|---|---|
| 11:00–15:30 | AI Hackathon（建造） |
| **15:30** | **Projection Submission Deadline（交網址）** |
| 15:30–16:45 | 評審獨立看作品 + 準備 pitch |
| 16:45–18:00 | Top 8 上台：5 分鐘講 + 3 分鐘 Q&A + 觀眾投票 |
| 18:00–19:00 | 頒獎 |

## 而家個 folder 有咩（全部已寫好，唔好重新嚟過）

| 檔案 | 內容 | 狀態 |
|---|---|---|
| `CHALLENGE.md` | 官方題目原文＋拆解成 4 個必答問題＋現場時間表＋待填數字表 | 題目已填，**idea/數字未定** |
| `BUILDWISE.md` | Buildwise 操作指南＋**可直接貼嘅 master prompt**＋follow-up prompts＋提交方法 | 可用 |
| `notes/idea-brainstorm.md` | 3 個產品概念 + 真實市場數據（instax +22.5%、¥200bn、香港相紙價位等）＋ unit economics 骨架 | 可用 |
| `notes/challenge-photos/` | 3 張現場投影相（已轉 JPEG） | 已存 |
| `RUNBOOK.md` | 分鐘級時間表、Buildwise 流程、提交自查清單、突發狀況 | 已更新 |
| `PITCH.md` | 5 分鐘講稿骨架、10 條 Q&A、觀眾投票技巧 | 已更新 |
| `TEAM.md` | 2 人分工 | 已寫 |
| `PROMPTS.md` | 指令詞典 | 需更新（見下） |
| `site/` | 本機靜態站（文案用嘅骨架 + 離線備份） | 骨架級 |
| `git` | 已 init + commit，之後每 30 分鐘 commit | ✅ |

## 下一步三件事（按呢個順序）

1. **揀 idea（15 分鐘，兩人一齊）**
   讀 `notes/idea-brainstorm.md`。建議主線 **概念 A（instax Moments：AI + 訂閱式記憶服務）**，
   business plan 將 **概念 B（AI 沖曬站，用 FOTOMAX 渠道）** 當第二收入流。
   揀完填 `CHALLENGE.md` 底部「待填」兩段。

2. **寫齊英文文案（30 分鐘）**
   用 Buildwise **Chat Mode** 或叫我幫手，出齊 8 段 business plan 文案，落 `notes/site-copy.md`。
   參考 `BUILDWISE.md` master prompt 入面嘅段落結構（8 段：Hero / Problem / Opportunity /
   Product / Business Case / Market / Risks / Ask）。
   **數字要有來源或明確標「假設」**（評審一定追問點計）。

3. **入 Buildwise 砌**
   - Chrome 開 https://buildwise.diy/ → **用戶自己登入/註冊**（驗證碼、付費唔好由 agent 做）
   - 登入完講一聲「Buildwise 登入咗」→ 我用 browse MCP（已同呢部 Chrome 配對）開 Build Mode、
     貼 master prompt、睇預覽、逐段 follow-up 執、撳 Deploy、拎公開網址
   - **15:15 前一定要有公開網址**，15:30 死線交 Projection

## 環境現況（已確認可用）

- opencode CLI 2.4.4（`~/.local/bin/opencode`），MiniMax 憑證 OK（`minimax-coding-plan`）
- browse MCP：Chrome on CkanMacBook-Pro 已配對、Extension connected → 可以駕駛 Buildwise
- 本機站伺服器行緊：`http://localhost:4173`（`bash serve.sh`）
- 電腦已 `caffeinate` 鎖住唔會瞓（到約 17:00）
- `~/Downloads` 對 agent 係被 macOS 擋（讀唔到），所以 **唔好** 依賴 Downloads 入面嘅嘢

## 幾條唔好踩的坑

- **唔好**用 `local` / `localhost` provider（指向 `192.168.0.20:8080`，喺 CityU 連唔到）
- **唔好**引用 CDN／外部字體／hotlink 圖片（現場可能全場死網，投影時要離線可開）
- **唔好**喺網站或任何地方放入 API key、Notion token、cookie
- 唔好假設自己會上台：只有 Top 8 上台，但 **觀眾投票**影響名次 → 都要當自己會上台準備
