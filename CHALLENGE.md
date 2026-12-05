# THE CHALLENGE — Instax Next（官方原文，2026-12-05 現場公布）

> 以下「Challenge」與「Deliverable」兩段係由現場投影逐字抄落，唔係我哋改寫。

## Challenge（原文）

**Instax Next**

> "Instax is a well recognised photography brand in Hong Kong that many of you are familiar with.
> Imagine you are the lead product manager for Fujifilm and need to give a presentation to the
> CEO on new product ideas for the future, how they are different from existing products and how
> they can help Fujifilm make money."

## Deliverable（原文）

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

1. **新產品 idea 係乜？**（Instax 下一代產品：功能、型態、定位）→ **§4 THE PRODUCT**
2. **同現有產品有咩唔同？**（差異化：現時 Instax 有乜、痛點係乜、我哋點解唔同）→ **§2 THE PROBLEM + §4 比較表**
3. **點樣幫 Fujifilm 賺錢？**（收入模式、單價、成本、marketing、customer 數量、回本期）→ **§5 THE BUSINESS CASE**
4. **有冇相似產品？**（競品比較：LOMO / Polaroid / Ricoh / 手機拍立得 / 數碼相機替代品）→ **§4 比較表 + §6 THE MARKET**

## 今日現場時間表（現場投影版本，比官網準）

| 時間 | 流程 | 備註 |
|---|---|---|
| 09:00–10:00 | Registration | 已過 |
| 10:00–12:00 | Opening Ceremony | 題目喺呢段公布 |
| **11:00–15:30** | **AI Hackathon（建造時間 4.5 小時）** | 15:30 死線 |
| **15:30** | **Projection Submission Deadline（交網址）** | 交 Buildwise 網址 |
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
5. Pitch 的強度

## 支持機構（同場 sponsor，可能有 bonus 位）

GENESIS（主辦）、CityUHK、FUJIFILM、FOTOMAX

## 我哋嘅分工（2 人）

- **A（產品/AI）**：Buildwise 內用 AI 砌網站、執版面、執截圖、做 evidence
- **B（商業/內容）**：搵真實數據（Instax 銷量、價錢、競品、香港市場）、寫 business plan 段落、準備 pitch

---

## 我哋揀嘅產品 idea（已填 — 2026-12-05 15:25）

> **主線 = instax Duo**：新菲林格式 ＋ 新相機。**一撳，兩張相；撕開，一張自己留，一張送人。**
>
> ⚠️ 早前 version 寫過「instax Moments」（AI 出第二版本 ＋ 記憶帳訂閱），因為主辦講明「唔想收到幾十個一樣嘅產品」而放棄 —— AI 相機 ＋ 訂閱正正係最多人做嘅方向。
>
> **提交網址（Buildwise 已 deploy，永久、免密碼、已驗證手機版）：**
> ### 🔗 https://throne-jasmine-frost.buildwise.diy
>
> 本機靜態後備：`site/index.html`（單檔、零 CDN、離線可開）→ Netlify Drop `https://quiet-pothos-890624.netlify.app`（未 claim 前有密碼 `My-Drop-Site`）
> 完整文案、圖表、全部來源見 `site/index.html`（§8 Sources）。

- Product name: **instax Duo**
- 一句話: One press. Two prints. One of them is for someone else.
- 目標客群: 18–34 社交分享者（主）＋ 婚宴／活動攝影師與家庭送禮（B2B／副）
- 跟現有 Instax 最唔同嘅一點: **全地球冇一部相機一次過印兩張實物相。** 新 sheet 108×86mm、中間有撕線，撕開就係兩張標準 54×86mm instax mini 印；一盒 20 張售 HK$148（每張 HK$7.4，現時 HK$8.8）
- 單價 / 成本: HK$1,690 零售 / HK$1,180 淨收入 / HK$560 單位成本 → HK$620 毛利（52.5%）
- 首年預計 customers: **8,000 機主 ＋ 21,000 盒 Duo 菲林買家**（三年累計 152,000 機主 ＋ 628,000 盒買家）
- 三年收入: **HK$440.6M**（毛利 HK$250.0M、EBITDA HK$153.6M）。同一個客人、同一次數 → 菲林收入 **+68%**；每單位菲林多賺 **+34%**（直接答 Fujifilm 自己披露嘅銀價通脹）

## business plan 數字（已填 — 有來源或標「假設」）

| 項目 | 數字 | 來源／點計 |
|---|---|---|
| 現有 Instax 產品線與價位 | mini 13 HK$890 / SQUARE 2 HK$850 / Link 3 HK$1,250 / Evo Cinema HK$2,980；mini film 10 張裝 HK$82（20 張雙包 HK$145） | Fortress HK 產品頁（2026-12-05 查） |
| 我哋新產品單價 | HK$1,690（淨收入 HK$1,180）；Duo 菲林 HK$148／20 張 | **假設**：~30% 通路毛利 |
| 單位成本（物料/製造） | 機身 HK$560；Duo pack HK$42 | **假設**：BOM（+ 闊 print head）+ 組裝 + 包裝 + 運費 + 保養；Duo pack = 1.25× mini pack 材料 |
| 營銷預算 | Y1 HK$3.2M（21% 收入）→ Y2–3 收窄至 10% | 見 site §5 |
| 首年銷量（customers） | 8,000 機主 ＋ 21,000 盒買家 ＋ 84,000 盒 | **假設**：attach 9%、每人每年 4 盒、每年 40 撳 |
| 首年收入 | HK$18.18M（機 HK$9.44M ＋ 菲林 HK$8.74M） | 見 site §5 forecast |
| 三年累計收入 | **HK$440.6M**（毛利 HK$250.0M、EBITDA HK$153.6M；第 13 個月現金打和、第 27 個月回本） | 見 site §5 |
| 競品 A/B/C | Polaroid Now+ Gen 3 HK$1,499 / Polaroid Flip HK$1,899 / Polaroid I-2 HK$5,999；HP Sprocket 2；instax Evo Cinema HK$2,980 | YOHO HK、Imageplayground HK（2026-12-05 查） |

### 市場錨點（全部有官方來源）

| 事實 | 數字 | 來源 |
|---|---|---|
| instax FY2025 銷售 | ¥200bn，連續 5 年新高（FY2023 = ¥150bn） | Fujifilm FY2025 業績 / 2026-10 相紙產能新聞稿 |
| Consumer Imaging 增長 | Q2 FY2026 ¥85.3bn → ¥104.5bn（**+22.5%**） | FUJIFILM Holdings，2026-11-09 半年業績 |
| Imaging 內 instax 佔比 | 58% → **64%** | 同上 |
| Professional Imaging | ¥60.9bn → ¥57.7bn（**−5.1%**） | 同上 |
| Imaging R&D | Q2 ¥5.2bn（**+108% YoY**）；H1 ¥9.5bn（+73%） | 同上 |
| 相紙產能 | 2026-10-20 再投 ¥3bn → 產能比 FY2026 高約 20%、比 FY2022 高約 70%，2028 春天全開 | Fujifilm 新聞稿 2026-10-20 |
| FOTOMAX | 1982 年成立、**54 間分店**、~330,000 會員；CHKP（HKEX 1123）係 Fujifilm 自 1968 年起港澳獨家代理 | CHKP 年報 2024/25、2025/26；SAP HK 新聞稿 2026-11-02 |

> 完整來源清單見 `site/index.html` §8 Sources。

---

## 提交前自查

- [x] Buildwise 已 deploy → https://throne-jasmine-frost.buildwise.diy
- [x] 8 段齊、8 個真 SVG 圖表、8 個表
- [x] 手機 390px 零溢出、表格容器內橫向滾動、掣 ≥44px
- [x] 冇 TBD / placeholder / lorem ipsum
- [ ] 隊名 + 兩位成員姓名 + 真實聯絡電郵（現時 footer 用 `team@example.com`）
- [ ] 搵導師／掃現場 QR 交 Projection 網址
