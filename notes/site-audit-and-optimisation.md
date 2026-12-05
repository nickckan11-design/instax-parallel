# instax Parallel — 深度審查 + 全面優化報告

網站：https://instax-parallel.vercel.app
審查日期：2026-12-05
工具：`tools/audit-site.py`（靜態審查）、`tools/build-site.py`（可重現建置）、瀏覽器實機量測（browse MCP，Chrome）

---

## 0. 一句話總結

原本嗰版「內容齊但密度高、只有一種語言、冇動畫層」嘅 website，今次變成：
**一個 12 段（中英雙層）、15 個闊度零溢出、WCAG AA 通過、有一套克制嘅 premium 動畫系統、印得出亦列印得靚嘅單檔商業計劃頁。**
另修好一個**會令交件網址 404 嘅嚴重事故**（見 §2.1）。

---

## 1. 審查方法

| 層 | 點做 |
|---|---|
| 結構 | HTML parser 逐 tag 掃：重複 id、img alt／尺寸、表頭 scope、heading 層級跳級、死錨點、link 文字、標籤配平 |
| 樣式 | 直接讀 CSS 變數計 WCAG 對比度（唔係 hardcode） |
| 內容 | 核對過期字串（舊產品名、舊網址、舊部署 ID）、關鍵數字有冇出現 |
| 動效 | prefers-reduced-motion 覆蓋、動畫會唔會令內容永久不可見 |
| 版面 | 15 個闓度 × 2 種語言實機量測 scrollWidth / 溢出元素 |
| 執行期 | 瀏覽器實機：console 錯誤、slider 拖曳、語言切換、count-up、progress bar |

**審查腳本本身都出過錯並已修**：link 文字冇 capture、標籤配平用 stack 唔準（改成計數）、對比度讀唔到 cascade 後嘅 token（改成讀最後一次宣告）。修完先出報告——否則報告本身就唔可信。

---

## 2. 查出嚟嘅真 bug（全部已修）

### 2.1 【最嚴重】交件網址 404 — alias 被搶
- **症狀**：`instax-parallel.vercel.app` 開始回 404，但個別 deployment 網址仲正常 200。
- **根因**：每次 `git push` 產生嘅 **BLOCKED** git deployment（你個 Vercel account 仲開住 account 級 deployment protection），**搶走咗 production alias**，而佢係空嘅。Vercel 顯示「Ready」但 preview 404，就係咁嚟。
- **修**：剷走 3 個 BLOCKED deployment → 解除 git link → 把 alias 明確釘返去正常 deployment → **部署腳本改成每次 deploy 自動 `POST /v13/deployments/{id}/aliases` 把 alias 釘死**，同類事故唔會再發生。
- **代價**：`git push` 唔再自動部署。想恢復 → Vercel dashboard → Settings → **Deployment Protection** → 關咗 → 我即刻 link 返。

### 2.2 中文層喺 901–1200px 橫向溢出
- **根因**：中文 hero 喺 >900px 係兩欄，我 clone 入去嘅產品三卡圖（3 欄）被擠入第二欄，每格得 89px，但 Keep-card 圖要 226px。
- **修**：中文 hero 改單欄（產品圖放文字下面全闊）＋ Keep-card 視覺自適應 ＋ `overflow:hidden`。

### 2.3 Grid item 預設 `min-width:auto` 令闊表撐爆 track
- **症狀**：任何含 `min-width:620px` 表格嘅 grid，track 唔肯縮 → 整頁橫走。
- **修**：對 `.split / .g2 / .g3 / .g4 / .flow / .flywheel / .money / .prod3 / .quotes / .zh-*` 全部加 `min-width:0`，並限制 `.tblwrap{max-width:100%}`。

### 2.4 `transform` 唔改 layout box → Keep-card 圖計溢出時當全闊
- **修**：`overflow:hidden` + 收細 scale。

### 2.5 動畫 class 名撞 SVG 圖表 class（我自己引入嘅）
- `.ln` 已經係折線圖嘅 class，我嘅 hero 遮罩動畫又叫 `.ln` → `display:block;overflow:hidden` 會**破壞所有折線圖**。
- **修**：hero class 改名 `.hln`，圖表 `.ln` 唔受影響。

### 2.6 動畫嘅「隱藏初始狀態」冇 JS 會令內容永久消失
- hero 標題位移 105% 喺畫面外；script 一旦失效就永遠見唔到字。
- **修**：隱藏狀態改為 `html.motion .hln>i`（由 JS 即時加 class），冇 JS 就正常顯示。

### 2.7 動畫規則本身漏寫
- `motion.css` 寫咗初始狀態但**冇 `@keyframes mask / rise` 同 `body.is-ready` 動畫規則** → hero 標題位移咗就停喺畫面外（實機截圖見到標題消失）。
- **修**：補齊 keyframes ＋ `body.is-ready` 觸發 ＋ `prefers-reduced-motion:no-preference` 包住。

### 2.8 對比度唔合格
- `--ink-3: #7A7266` 喺紙色背景只有 **4.32:1**（AA 要 4.5）。
- **修**：改 `#655E54` → **5.82:1**（紙色）／**6.40:1**（卡片白）。accent 5.96:1、warm 4.77:1 亦全部過 AA。

### 2.9 語言掣切咗中文就撳唔返
- 個掣喺 `#layer-en` 入面，切中文成層 hidden → 掣冇咗。
- **修**：nav 移出 `#layer-en`，兩種語言都常駐；掣嘅 active 狀態用滑動藥丸表達。

### 2.10 其他
- `th` 全部冇 `scope="col"`（中文層因為喺 polish 之後注入而漏掉）→ 已補 35 個
- heading 跳級：h1→h3（hero 內小標）、h2→h4（圖表標題、footer 標題）→ 圖表／footer 改 h3、hero 內改 h2（外觀不變）
- 4 張示例圖 `alt=""` 當裝飾 + 冇 width/height（有 CLS 風險）→ 改成描述性 alt + 1200×900 + `loading="lazy"`
- 冇 print stylesheet → 已加（business plan 應該印得出）
- 冇 skip link / `:focus-visible` / `aria-current` / live region → 已加

---

## 3. 動畫系統（重點：要有 UI 特效，但唔可以廉價）

### 3.1 設計原則（照呢幾條做，先唔會變「廉價網站」）
1. **Hero 只入場一次**，之後唔再動。
2. **唔好每個 section 都 fade 入** —— 內容淡入係最廉價嘅做法。改用「每個 section 標籤旁邊一條 1.5px 綫自己畫出嚟」。
3. **全頁只有一個 scroll 動效 moment**：三十秒摘要帶（數字由 0 count 上 + 卡片交錯上移）。
4. **所有 hover 都要有回應**（按下、卡片、表格行、圖表、轉盤、slider、掣）。
5. **所有動畫都要可被關掉**：`prefers-reduced-motion` 之下全部歸零，內容照樣可讀。
6. **唔用 parallax 喺文字上、唔用 scroll-jacking、唔用傾斜、唔用隨機閃爍。**

### 3.2 實際做咗乜

| # | 動效 | 細節 |
|---|---|---|
| 1 | **Hero 遮罩式標題入場** | 每行一個 `<span class="hln"><i>`，`overflow:hidden` + `translateY(105%)→0`，820ms `cubic-bezier(.19,1,.22,1)`，三行錯開 110ms |
| 2 | **Hero 其餘元素交錯上移** | 副標 → 數據 → What-If chips → 兩個掣 → 對比視覺，70–110ms 間距 |
| 3 | **閱讀進度線** | sticky nav 底 2px 綫，`scaleX` 跟住 scroll 比例。**功能為先**：頁面長，評審一眼知自己睇咗幾多 |
| 4 | **三十秒摘要帶 = 全頁唯一 scroll moment** | 6 個數字由 0 count 上（900ms、`easeOutCubic`、千分位格式），卡片 70ms 交錯上移 |
| 5 | **Section 標籤綫自己畫出嚟** | 每個 `.eyebrow` 旁 26px 綫由 0 scaleX 到 1 —— 有工藝感，但唔會令內容「突然出現」 |
| 6 | **卡片 hover 頂部綫抹入** | 2px accent 綫由左 scaleX 0→1（420ms），卡片同時上移 2px、標題變綠 |
| 7 | **按鈕光掃** | 一道 20% 透明度白斜光掠過（620ms），只喺 hover 一次 |
| 8 | **Nav 下劃線由左畫出** | `scaleX` 0→1；current section 有 `aria-current` |
| 9 | **語言掣滑動藥丸** | EN／中文 兩邊，active 嗰邊有底色藥丸滑過去（300ms） |
| 10 | **What-If 轉盤機械感** | hover 個外圈慢轉 26°、指針彈 10°（1s `cubic-bezier(.19,1,.22,1)`），刻度變清晰 |
| 11 | **對比台互動增強** | hover 個 frame 陰影加深、手柄陰影變大；拖動時 possibility 層輕微 `scale`（GPU，只 transform） |
| 12 | **表格行 hover** | 底色 `transition` 200ms |
| 13 | **摘要 `<details>` 展開** | summary hover 反白、箭嘴由 + 變 – |

### 3.3 效能
- 全部動畫只用 `transform` / `opacity` / `clip-path` → 合成層，唔觸發 layout
- `will-change` 只加喺會動嘅 SVG 層
- 冇 scroll 事件常駐監聽（用 `requestAnimationFrame` + `ticking` 节流）
- 零外部資源：無 CDN、無字體檔、無圖片檔（除 4 張示例圖）、單檔 168 KB

---

## 4. 商業級化改動

| 改動 | 理由 |
|---|---|
| **「Next step」CTA band**（Sources 前） | 一份 business plan 講完要求之後要有「而家做咩」——兩個按鈕（傾 pilot／睇要求）＋ 三點理由 ＋ 聯絡 |
| **Skip-to-content link** | 鍵盤／螢幕閱讀器用戶可以直接跳入內容 |
| **`:focus-visible` 統一焦點環** | 之前完全冇，鍵盤用戶見唔到焦點喺邊 |
| **`aria-current` 標示當前 section** | 導航對螢幕閱讀器有意義 |
| **Live region 語言切換公告** | 切換後有語音提示 |
| **Print stylesheet** | business plan 一定要印得出：白底黑字、隱藏 nav／按鈕／slider、`<details>` 打印時自動展開、外鏈自動顯示 URL、分頁避斷 |
| **中文層加咗同一個 CTA band 同 4 格示例圖** | 中英內容對等，唔係「翻譯殘缺版」 |
| **表頭 `scope="col"`、圖片 alt ＋尺寸、lazy load** | a11y ＋ CLS |
| **`<details>` 折叠 5 個最密嘅塊** | 14 行 unit economics、14 行查證對照表、launch plan、market sizing、16 條來源 → 標題就寫明「點我展開」 |

---

## 5. 驗證結果

| 項目 | 結果 |
|---|---|
| 靜態審查 | **0 BUG、0 WARN**（4 個 INFO 全部對比度已過 AA） |
| 橫向溢出 | **15 個闓度 × 2 種語言 = 30 組，全部零溢出**（320 / 360 / 390 / 430 / 600 / 768 / 820 / 900 / 960 / 1024 / 1100 / 1200 / 1280 / 1440 / 1600） |
| 對比度 | 正文 8:1、卡片 6.4:1、小字 5.8:1、accent 5.96:1、warm 4.77:1 —— **全部過 WCAG AA** |
| Hero 入場 | 標題 2 行、opacity 1、可見高度正常 ✔ |
| 語言切換 | EN↔中文，nav 標籤同錨點跟住變，23,378 中文字，零溢出 ✔ |
| 三十秒帶 count-up | 6 個數字最終值正確（HK$46M / HK$626M / HK$303M / Month 16 / 548k / +13%）✔ |
| Slider | 拖到 20%／30% 位置正確反映 ✔ |
| Console | 無錯誤 ✔ |
| 檔案大小 | 168 KB 單檔（無 build step、無 node/npm） |

---

## 6. 建置同部署工作流（可重現）

```
tools/base/index.html      ← 手寫嘅英文頁（改呢個，唔好改輸出）
tools/src/zh-layer.html    ← 中文層
tools/src/motion.css      ← 動畫／打磨層
tools/src/motion.js       ← 動畫控制器
site/index.html           ← 產出（單檔、自足、唯一交付檔）

python3 tools/build-site.py     ← base + 密度 pass + 打磨 + 注入中文層 → site/index.html
python3 tools/audit-site.py     ← 靜態審查
python3 tools/deploy-vercel.py  ← 部署（自動釘 alias）
```

改嘢嘅正確次序：**改 base／src → build → audit → deploy**。唔好直接改 `site/index.html`，下次 build 會蓋咗。

---

## 7. 仲未做（要你）

| | 影響 | 狀態 |
|---|---|---|
| **A1–A4 示例圖** | Hero 同「輸出會係咩樣」四格而家用 CSS 漸變示意。呢四張係成個 pitch 嘅情感核 | prompts 已俾你；放 `site/assets/` 即自動生效（`onerror` 會安全降級） |
| **隊名 + 兩位成員姓名 + 真實電郵** | footer 同 CTA band 現時用 `team@example.com`／「待填」 | 你俾字我就改 |

---

## 8. 已知 trade-off（誠實記錄）

1. **`git push` 唔再自動部署** —— 因為 account 級 protection 會令 git deployment 全部 BLOCKED 並搶走 alias。要恢復就要先關 protection（見 §2.1）。
2. **中文層嘅「sections 標籤」由 JS 動畫** —— 如果 judge 用嘅瀏覽器 disable 咗 JS，內容照樣完整可讀（隱藏狀態只喺 `html.motion` 下生效），只係冇動畫。
3. **Chart 內嘅少量軸標籤仍然係英文**（例如 "Year 1 - Hong Kong pilot"、圖例）—— 中文層我改用中文自繪嘅版本（收入線、印相數、行銷分配），只有 donut 同客戶累積線係 clone 共用，因為佢哋嘅文字最少。
4. **Keep-card 視覺係 CSS 拼出嚟嘅圖解**，唔係產品相 —— 因為產品唔存在，畫假相唔誠實。
5. **示例圖位置已寫好但檔案未到** —— 圖片一到就會自動蓋住漸變示意，唔使改版面。

---

## 9. 建議下一步（按優先）

1. 交 **https://instax-parallel.vercel.app** 去 https://comp.hackbiz.tech/submit
2. 生成 A1–A4 圖放入 `site/assets/` → 我即刻重新 deploy
3. 填隊名／姓名／電郵 → 重新 deploy
4. （可選）關咗 Vercel account 級 Deployment Protection → 我 link 返 git，之後 `git push` 就自動上線
5. 用 `PITCH.md` 練 5 分鐘講稿（已經重寫成 Parallel 版，10 條 Q&A 全部針對評審最可能問嘅問題）

*instax 同 Fujifilm 係 Fujifilm Corporation 嘅商標；本頁係獨立學生提案，與 Fujifilm Corporation 冇關聯亦未獲其認可。*
