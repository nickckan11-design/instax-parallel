# HackBiz 2026 — 賽日工作區（agents 讀這份）

比賽：**Genesis HackBiz 2026**，2026-12-05（今天）CityUHK Yeung Building LT-6。
時間軸：10:00 開幕＋AI 工具示範 → **11:00–15:00 建造** → 15:00–17:00 評審看網站＋準備 pitch → 17:00–19:00 上台 pitch＋頒獎。

## 目標（唯一）

用 AI 做出一個**網站**，講清楚並示範我哋對「當日公布的真實商業問題」的解法。
評審看五件事（官方 FAQ）：創意解難、對真實需求／商業需求的理解、AI 用得好不好、網站與視覺的說服力、pitch 的強度。

## 硬性規則（不要違反）

0. **交付物必須喺 Buildwise**（官方要求）：`https://buildwise.diy/` → Build Mode → Deploy → 公開網址，
   15:30 交 Projection 網址。詳見 `BUILDWISE.md`。本機 `site/` 係**文案草稿 + 離線備份 + 截圖來源**，
   唔係交付物（但如果 Buildwise 出事，佢就係後備）。
1. **本機 `site/` 保持純靜態**：只有 `site/index.html` + `site/styles.css`（+ 必要時少量 `site/app.js`）。
   不用 build step、不用 npm、不用框架、不引用 CDN。現場 Wi‑Fi 不穩，網站必須離線可開。
2. **素材本地化**：圖形用 CSS/SVG inline 或 `site/assets/` 內的本機檔案；不要 hotlink 外部圖片。
   字體用 system font stack（`-apple-system, "PingFang HK", "Noto Sans HK", sans-serif`）。
3. **英文為主**：評審是英文。繁中可做為次要版本，但不得拖慢或破壞英文版。
4. **不要動全域設定**：不要改 `~/.config/opencode/`、不要改 credentials、不要跑 `opencode auth login`。
5. **不要外傳任何憑證**（API key、Notion token、瀏覽器 cookie 全部不准進網站）。
6. **每 30 分鐘 checkpoint**：把當前版本寫進 `site/`，並在 Chrome 開一次確認能正常顯示。
7. 改版面前先讀 `~/Library/Application Support/AgentTools/SharedSkills/taste-skill/SKILL.md`
   （新設計的行銷／產品網站）或 `impeccable/SKILL.md`（介面審計、UX、responsive），
   依 `TASK-INDEX.md` 的路由走，不要同時把兩套當硬性要求。

## 網站必備段落（對應評分點）

| 段落 | 內容 | 對應評分 |
|---|---|---|
| Hero | 一句話說明解法 + 一個 CTA | 創意、clarity |
| The Problem | 真實痛點（具體到人：誰、多痛、幾時發生） | 真實需求理解 |
| Who It Affects | 持份者／用戶輪廓（可以是虛構 persona，但要合理） | 真實需求理解 |
| The Solution | 解法怎樣運作（用流程圖／步驟圖說明） | 創意、說服力 |
| How AI Is Used | 哪裡用了 AI、為什麼這樣用（評審會問） | AI 使用 |
| Business Case | 誰付錢、收入模式、成本、為何可持續 | 商業需求 |
| Evidence | 測試結果、數據、原型截圖、`browse` 抓的真實資料 | 說服力 |
| Team | 分工與角色 | pitch |
| CTA | 給評審／給用户的下一步 | 收尾 |

## 常用指令

```sh
bash serve.sh          # 本機起伺服器並開 Chrome（http://localhost:4173）
open http://localhost:4173   # 檢查頁面
```

## 現況

- `CHALLENGE.md` — 10:00 開幕公布題目後，**立刻**填它（我會照它產生網站骨架）
- `PITCH.md` — pitch 講稿骨架 + Q&A
- `site/` — 網站本體
