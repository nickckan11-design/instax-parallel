# THE CHALLENGE — Instax Next（官方原文，2026-12-05 現場公布）

> 以下「Challenge」與「Deliverable」兩段係由現場投影逐字抄落，唔係我哋改寫。

## Challenge（原文）

**Instax Next**

> "Instax is a well recognised photography brand in Hong Kong that many of you are familiar with.
> Imagine you are the lead product manager for Fujifilm and need to give a presentation to the
> CEO on new product ideas for the future, how they are different from existing products and how
> they can help Fujifilm make money."

**Deliverable（原文）**

> "Your final deliverable will be a website built on **Buildwise**, describing your new project ideas
> and business plans (including marketing, cost estimates and how many customers you will have)."

## Business Plan 要包括什麼（官方原文）

- Information that the boss of a company might want to see
- Lots of information about the idea, how it works etc.
- How you will launch it to the market, who would like it, how it will make money
- How much money can it make? Are there similar products already?

> "Present this business plan on a website built in Buildwise. Include images, graphics, and all the
> information from your business plan."

## 拆解成 4 個必答問題（網站逐題要有答案）

1. **新產品 idea 係乜？**（Instax 下一代產品：功能、型態、定位）
2. **同現有產品有咩唔同？**（差異化：現時 Instax 有乜、痛點係乜、我哋點解唔同）
3. **點樣幫 Fujifilm 賺錢？**（收入模式、單價、成本、marketing、customer 數量、回本期）
4. **有冇相似產品？**（競品比較：LOMO / Polaroid / Ricoh / 手機拍立得 / 數碼相機替代品）

## 今日現場時間表（現場投影版本，比官網準）

| 時間 | 流程 | 備註 |
|---|---|---|
| 09:00–10:00 | Registration | 已過 |
| 10:00–12:00 | Opening Ceremony | 題目喺呢段公布 |
| **11:00–15:30** | **AI Hackathon（建造時間 4.5 小時）** | 15:30 死線 |
| **15:30** | **Projection Submission Deadline** | 交 Buildwise 網址 |
| 15:30–16:45 | Presentation preparation；評審**獨立**看作品 | 唔好再大改網站 |
| **16:45–18:00** | **Top 8 隊伍**喺 LT-1 上台：**5 分鐘講 + 3 分鐘 Q&A**，加**觀眾投票** | 只有 8 隊上台 |
| 18:00–19:00 | Award Ceremony | |

**後果**：只有頭 8 名上台 → 網站質素決定你哋上唔上到台；上台嗰 5 分鐘 + 觀眾票決定名次。
所以：**先確保 15:30 交到一個完整、靚、有 business 數字嘅網址**，再執細節。

## 評審睇乜（官方 FAQ）

1. 創意解難 + 對問題嘅清晰回應
2. 對真實世界／商業需求嘅理解
3. 有效使用 AI
4. 網站同視覺嘅說服力
5. Pitch 嘅強度

## 支持機構（同場 sponsor，可能有 bonus 位）

GENESIS（主辦）、CityUHK、FUJIFILM、FOTOMAX

## 我哋嘅分工（2 人）

- **A（產品/AI）**：Buildwise 內用 AI 砌網站、執版面、執截圖、做 evidence
- **B（商業/內容）**：搵真實數據（Instax 銷量、價錢、競品、香港市場）、寫 business plan 段落、準備 pitch

---

## 我哋揀嘅產品 idea（已填 — 2026-12-05）

> **主線 = 概念 A（instax Moments）**；**概念 B（AI 沖曬站）降級做 Phase 3 第二收入流**（instax Live，走 FOTOMAX 渠道）。
> 完整文案同所有來源見 `notes/site-copy.md`。

- Product name: **instax Moments**
- 一句話: The first instax camera that keeps giving after the shutter — 每次快門都印一張菲林，同時 4 秒內生成一張 AI 排版好嘅「Moment」社交版，並自動入一個持續更新嘅 Memory Book（回憶帳）
- 目標客群: 18–34 香港社交分享者（主）＋ 35+ 家庭／送禮（次）＋ 婚宴／活動商（Phase 3 B2B）
- 跟現有 Instax 最唔同嘅一點: 現有全部產品「影完就完」——冇 archive、冇 service、冇 recurring revenue；Moments 係 Consumer Imaging 第一條軟件／服務收入線（68% 毛利）
- 單價 / 成本: HK$2,499 零售 / HK$1,750 淨收入 / HK$830 單位成本 → HK$920 毛利（52.6%）
- 首年預計 customers: **8,000 機主 ＋ 3,080 付費 Moments 訂閱者**
- 三年收入: **HK$375M**（Moments HK$369M ＋ instax Live HK$5.8M）≈ ¥6.7bn

## business plan 數字（已填 — 有來源或標「假設」）

| 項目 | 數字 | 來源／點計 |
|---|---|---|
| 現有 Instax 產品線與價位 | mini 13 HK$890 / SQUARE 2 HK$850 / Link 3 HK$1,250 / Evo Cinema HK$2,980；mini film 10 張裝 HK$82–95（Fortress） | Fortress HK 產品頁（2026-12-05 查） |
| 我哋新產品單價 | HK$2,499（淨收入 HK$1,750） | 假設：~30% 通路毛利 |
| 單位成本（物料/製造） | HK$830 | **假設**：BOM（含 on-device AI SoC）+ 組裝 + 包裝 + 進口運費 + 保養 |
| 營銷預算 | Y1 HK$3.6M（22% 收入）→ Y2–3 收窄至 10% | 見 site-copy §5 |
| 首年銷量（customers） | 8,000 機主 ＋ 3,080 付費訂閱者（55% attach × 70% 轉付費） | **假設**（attach / 轉換率） |
| 首年收入 | HK$16.15M | 14.00（機）+ 0.35（訂閱）+ 1.80（相紙） |
| 三年累計收入 | **HK$375M**（毛利 HK$195M、EBITDA HK$98M） | 見 site-copy §5 forecast 表 |
| 競品 A/B/C | Polaroid Now+ Gen 3 HK$1,499 / Polaroid Flip HK$1,899 / Polaroid I-2 HK$5,999；HP Sprocket 2 | YOHO HK、Imageplayground HK（2026-12-05 查） |

### 市場錨點（全部有官方來源）

| 事實 | 數字 | 來源 |
|---|---|---|
| instax FY2025 銷售 | ¥200bn，連續 5 年新高（FY2023 = ¥150bn） | Fujifilm FY2025 業績 / 2026-10 相紙產能新聞稿 |
| Consumer Imaging 增長 | Q2 FY2026 ¥85.3bn → ¥104.5bn（**+22.5%**） | FUJIFILM Holdings，2026-11-09 半年業績 |
| Imaging 內 instax 佔比 | 58% → **64%** | 同上 |
| Professional Imaging | ¥60.9bn → ¥57.7bn（**−5.1%**） | 同上 |
| Imaging R&D | Q2 ¥5.2bn（**+108% YoY**）；H1 ¥9.5bn（+73%） | 同上 |
| 相紙產能 | 2026-10-20 再投 ¥3bn → 產能比 FY2026 高約 20%、比 FY2022 高約 70%，2028 春天全開 | Fujifilm 新聞稿 2026-10-20 |
| FOTOMAX | 1982 年成立、**54 間分店**；CHKP（HKEX 1123）係 Fujifilm 自 1968 年起港澳獨家代理 | CHKP 年報 2024/25、2025/26；SAP HK 新聞稿 2026-11-02 |

> 完整來源清單見 `notes/site-copy.md` §9。
