# instax Parallel — 網站審查 + 優化報告（第二版：重設計後）

網站：https://instax-parallel.vercel.app
日期：2026-12-05（比賽當日）
工具：`tools/build-site.py`（可重現建置）、`tools/audit-site.py`（靜態審查）、`tools/deploy-vercel.py`（部署）、瀏覽器實機量測（browse MCP / Chrome）

---

## 0. 一句話總結

第一版係一份**文件**：22 段、雙語兩個版面、冇產品圖、資訊密度過高、動畫層有幾條規則根本冇生效。
第二版係一份**產品發布頁**：同一個 DOM 換文字（唔係兩套版面）、SVG 畫嘅產品圖、可拖曳嘅「現實／可能」對比器、會呼吸嘅背景、頁面由 20+ 屏壓到 **11 屏**，15 個闓度 × 2 種語言 **零橫向溢出**，審查腳本 **0 BUG / 0 WARN**。

---

## 1. 針對「太長、UI 唔好、冇產品圖、唔夠高級、中英文兩套版面、導航唔好」嘅逐項處理

| 你嘅批評 | 做咗乜 | 效果 |
|---|---|---|
| **太長、太多字** | 22 段 → 10 段；section padding 由 72–132px 收到 56–96px；h2 由 52px 收到 43px；所有詳細表格收埋入 `<details>`（單位經濟、三年預測、三階段、出處） | 頁面高 22,000px → **9,868px**（1440 闓，11 屏） |
| **UI / UX 唔好** | 重寫整個設計系統：暖紙底 `#F7F5F0`、墨黑 `#16130E`、Fujifilm 綠 `#0E6B45`；serif 大標 + system sans 內文；卡片、表格、膠囊標籤、details 全部重做 | 睇落係產品發布頁，唔係 Word 檔 |
| **冇產品圖** | 用 inline SVG 畫咗：Parallel 相機（米白機身、大鏡頭、屏幕顯示現實／可能分割畫面、機頂四格 What-If 轉盤、菲林出口露出相片）＋ Parallel 相紙盒（綠色書脊、雙格視窗）＋ 機身印字 | hero 有一件可以指住講嘅產品 |
| **唔夠高級、動畫要多但唔廉價** | 三層會呼吸嘅背景（緩慢漂移嘅 radial wash + SVG feTurbulence 膠片顆粒 + 淡格線）、hero 遮罩式逐行揭示、數字 count-up、可拖曳對比器、卡片 hairline wipe、按鈕 sheen、nav 下劃線畫出 | 有motion，但全部係慢速、大面積、低頻，唔會搶內容 |
| **中英文應該同一個版面** | **完全重寫 i18n 架構**：一個 DOM，每段文字帶 `data-zh`（中文），切換語言係**原地換字**，唔係換佈局 | 英文版同中文版 100% 同一版面、同一 scroll 結構 |
| **導航唔好** | 全新 sticky nav：wordmark + 5 個連結（hover / 當前段落下劃線）+ 語言 pill + 閱讀進度線；≤860px 自動變全屏 drawer | 手機唔再擠到爆 |

---

## 2. 查出嚟嘅真 bug（全部已修，並且加咗審查規則防再犯）

### 2.1 【最嚴重】交件網址 404 — alias 被搶
- **症狀**：`instax-parallel.vercel.app` 回 404，但個別 deployment 網址正常 200。
- **根因**：每次 `git push` 產生嘅 **BLOCKED** git deployment（Vercel account 級 deployment protection 仲開住）**搶走咗 production alias**，而佢係空嘅。
- **修**：解除 git link → 把 alias 釘返去正常 deployment → **部署腳本每次自動 `POST /v13/deployments/{id}/aliases` 釘死 alias**，並且**等 deployment READY 先 pin**（之前太早 pin 會被 API 拒絕）。
- **後續**：部署腳本加咗 180 秒 timeout + 4 次重試（場地 Wi-Fi 食緊時會 timeout）。

### 2.2 中文層從來冇高亮過（比較式寫錯）
- **症狀**：中文模式 nav 當前段落永遠冇下劃線。
- **根因**：`'#zh-money'.replace(/^#zh-/, '')` 得出 `'money'`（冇 `#`），另一邊比較 `'#money'` → 永遠唔相等。
- **修**：兩邊都正規化（去 `#`、去 `zh-`）再比。
- **防**：審查腳本加入語言覆蓋規則。

### 2.3 密度轉換令段落「打嗝」／出現孤兒尾巴
- **症狀**：Problem 段出現「…easier to share.instax UP! scans prints and organises collections…」；月度提示段落變成「…not regret.forward-looking, never backwards: …」。
- **根因**：縮短文字嘅 replace 停喺 anchor 之後第一個 `<`，所以**一個含 inline tag 嘅 anchor 會令原文被保留**（重複），或者只換走半句（孤兒）。
- **修**：改成「整段換走」，anchor 含 tag 都安全。
- **防**：審查腳本新增規則 —— 任何 `<p>/<li>/<td>/<figcaption>` 入面出現重複 45 字元即報 BUG。**呢個規則捉到舊 build 2 段**。

### 2.4 三十秒摘要帶嘅六個數字同四條 Q&A 從來冇顯示過
- **症狀**：最緊要嗰一節係一片黑色空白（截圖先發現）。
- **根因**：`html.motion .blink .bt>div{opacity:0}`（specificity 0,3,2）贏過 `.blink.in .bt>div{opacity:1}`（0,3,1）。
- **修**：reveal 規則加上同一個 `html.motion` 前綴（0,4,2）。
- **防**：審查腳本新增規則 —— 逐條比對 specificity，任何「隱藏起始狀態」必須有**更高 specificity 或 animation** 嘅 reveal 規則。**呢個規則喺舊 build 揪出 2 條死規則。**

### 2.5 分段標籤嘅綠線從來冇畫出嚟
- **根因**：`.eyebrow::before{transform:scaleX(0)}` 冇對應嘅 reveal。
- **修**：起始狀態 scope 落 `html.motion`，用 `body.is-ready` animation 畫出（無 JS 時預設可見）。

### 2.6 Nav 點擊後，段落標題被 sticky nav 遮住
- **修**：`section[id]{scroll-margin-top:74px}`。

### 2.7 Grid item 預設 `min-width:auto` 令闊格撐爆 track
- 30 秒帶嘅數字格（`HK$626M`）喺 320px 闓度撐爆 77px → 改 `min-width:0` + `overflow-wrap:anywhere` + ≤420px 單欄。

### 2.8 手機版 nav 撐爆頁面
- `.nav__links` 冇 `overflow-x` 亦冇喺窄屏隱藏 → 320px 闓度溢出 77px。
- **修**：≤860px 收埋連結、顯示 drawer；≤560px / ≤380px 逐級縮細 wordmark、語言 pill、burger。

### 2.9 其他（第一版已修）
ZH 層 901–1200px 溢出、`.ln` class 同 SVG 圖表撞名、`transform` 唔影響 layout box、no-JS hero 唔見、缺少 `@keyframes mask/rise`、對比度 4.32:1 唔合格、語言掣撳唔到、缺 `th scope` / alt / print CSS。

---

## 3. 而家嘅審查腳本捉乜（`tools/audit-site.py`）

| 類別 | 規則 |
|---|---|
| 結構 | 重複 id、標籤配平、doctype、內部錨點有冇對應 id |
| **i18n** | **每一段可見文字都要有中文版**（冇 `data-zh` 就報 BUG）；`data-zh` 唔可以係空；有 `data-zh` 嘅元素唔可以互相嵌套（會被覆蓋） |
| 圖片 | 全部圖必須係本地檔、要存在、要 alt、要 width/height（防 CLS）、唔准外部 hotlink |
| a11y | `lang`、skip link、reduced-motion、button `type`、svg role |
| **動效** | **隱藏起始狀態必須有 reveal（比 specificity）** —— 直接捉死規則 |
| 內容 | 過期字串（instax Duo / instax Moments / 舊部署 id）、關鍵數字有冇出現 |
| 離線 | 任何 `src/href` 指向 http(s) 都報 WARN（必須離線可開） |

**目前結果：0 BUG / 0 WARN。**

後來加多咗兩條規則：
- **i18n 覆蓋**：任何可見文字如果冇 `data-zh`，即報 BUG（確保中文版冇漏譯）。
- **英文版不得混入中文**：一次批量字串替換曾經把「Phase 2」換成「第二期」，令英文正文變成中英夾雜；新規則會掃描英文正文入面嘅中文字符並報 BUG。

---

## 4. 實機量測

| 指標 | 數值 |
|---|---|
| 頁面大小（`index.html`，單檔） | 97 KB |
| 圖片 | 11 張，4.3 MB（已壓到 1500px / q78；首屏只載入 1 張，其餘 lazy） |
| 外部請求 | **0**（冇 CDN、冇字體、冇追蹤） |
| 頁面高度（1440 闓） | 11,222 px ≈ 12 屏（英文）／10,545 px（中文） |
| 橫向溢出 | 320 / 375 / 414 / 768 / 1024 / 1440 px × EN + 中文 = **全部 0** |
| 圖片載入 | 11 個 `<img>` 全部 200，無壞圖 |
| 語言切換 | 原地換字，版面、scroll 位置、slider 狀態全部保留 |
| reduced-motion | 關閉所有 reveal / 漂浮 / count-up，內容仍然完整可見 |
| 列印 | 專用 print stylesheet（深色帶轉白底、details 展開、URL 附註） |

---

## 5. 重建之後嘅架構（可重現）

```
tools/base/index.html    手寫主體（唯一 source of truth，唔好改 site/index.html）
tools/src/motion.css     設計系統 + 動畫 + 背景
tools/src/app.js         語言切換、對比器、drawer、reveal、count-up、progress
tools/build-site.py      build → site/index.html（單檔，離線可開）
tools/audit-site.py      靜態審查（0 BUG / 0 WARN）
tools/deploy-vercel.py   部署 + 釘 alias（等 READY、180s timeout、4 次重試）
site/assets/             6 張生成圖（a1–a4 對照圖、residency 展牆、茶記枱面）
```

```sh
python3 tools/build-site.py
python3 tools/audit-site.py
VERCEL_TOKEN=… python3 tools/deploy-vercel.py instax-parallel
```

---

## 6. 仲差嘅嘢 / 下一步

1. **產品相片（已完成）**：9 張生成圖已接入 —— hero 產品照（米白配綠機身）、整套平鋪、出片口特寫、Keep-card、轉盤特寫、茶記枱面、香港街頭、一對印相、3/4 機身照。提示稿留底在 `notes/image-prompts.md`。
2. **隊名 / 姓名 / 電郵**：footer 而家用中性措辭（「學生團隊」），有需要可以填真名。
3. **交件**：https://comp.hackbiz.tech/submit → 貼 https://instax-parallel.vercel.app ，description 用 `notes/submission.md` 內嘅 A 版。
4. **賽後**：撤銷 個 GitHub classic PAT（`ghp_…`，scope 包含 admin:enterprise / delete_repo），並且唔好重新 connect git（會再搶走 production alias）。

---

## 7. 第三輪升級：大型 AI 產品官網感（2026-12-05 晚）

### 7.1 視覺

| 改動 | 效果 |
|---|---|
| **Hero 改成深色發光舞台** | 底色 `#100E0A` + 四層緩慢漂移嘅 radial aurora（30s）+ SVG 膠片顆粒 + 淡格線 + 跟游標嘅光暈（420px circle，跟 pointer 移動） |
| **標題漸變字** | 「Two realities.」用 220% 漸變 + 11s sheen 動畫（`@supports background-clip:text` 包住，唔支援就退回純色） |
| **浮動藥丸導航** | 桌面版 nav 由 full-width bar 改成 `position:fixed` 嘅深色玻璃藥丸（圓角 999px、blur 18px、內陰影），閱讀進度線藏喺藥丸底部 |
| **逐字揭示** | 每個章節標題按原空白分段拆成詞／中文字，進場時逐個由下往上浮現（中文 24ms/字、上限 640ms；英文 14ms/詞、上限 460ms） |
| **圖片揭幕** | 每張相片由 `clip-path: inset(0 0 100% 0)` + scale(1.07) 揭開 |
| **卡片游標光** | 每張卡 `.card/.persona/.step/.risk` 都有跟游標嘅 radial gradient（`--mx/--my`） |
| **磁吸按鈕** | `.btn` 跟游標位移（水平 0.14、垂直 0.22 倍），離開自動復位 |
| **Hero 視差** | 產品圖隨 scroll 慢速下沉（最多 70px） |
| **Bento 排版** | 「點樣賣：四層」由 4 等分改成 4+2 / 2+4 不對稱 bento |
| **其他** | 段落標籤綠線自己畫出、details 嘅「+」打開時旋轉、未載入嘅相片用紙色底（唔會出現白洞） |

### 7.2 呢一輪捉到嘅 bug

1. **逐字揭示抽走咗空格** —— `Five revenue lines` 變成 `Fiverevenuelines`（word span 之間冇空白節點）。修：每個詞 span 之後補返一個真實空格。
2. **中文標題嘅標點被吞** —— tokenizer 冇匹配全形標點，「手機可以給你…，但沒有…」變成「手機可以給你…但沒有…」。修：重寫 tokenizer —— 先按原本空白分段，中文段逐字拆但**標點黏喺前一個字**，再按原本分段用單空格接回。**語句一個字都唔會改**（審查腳本已加規則核對）。
3. **Bento 第一張卡變成巨大空卡** —— `grid-auto-rows:1fr` + `span 2` 令佢撐到兩行高。修：改用 6 欄、4+2 / 2+4 排列。
4. **Hero 上面有一條淺色邊** —— fixed 導航之上露出 body 底色。修：桌面版 nav 改 `position:fixed`，hero 補 `padding-top`。
5. **審查腳本自己出錯** —— i18n 掃描改用「去掉 script/style 後嘅可見頁面」，但深度計算仲用原始 HTML，offset 對唔上，令 5 條出處來源誤報。修：兩邊都用同一份可見頁面。

### 7.3 審查規則（而家共 15 條）

結構（id 唯一、標籤配平、死錨點）、**i18n 覆蓋（每段文字都要有中文版）**、**英文正文不得混入中文**、圖片（本地、存在、有 alt、有尺寸）、a11y（lang、skip link、reduced-motion、button type、svg role）、**動效 specificity（隱藏狀態一定要有更高 specificity 嘅 reveal）**、內容（過期字串、關鍵數字）、離線（零外部請求）、對比度（讀真實 token）。

**結果：0 BUG / 0 WARN。**

### 7.4 實機覆核

- 7 個闓度（320 → 1920）× 2 種語言：**橫向溢出全部 0**
- 11 張相片全部 200，無壞圖
- 逐字揭示後，每個標題嘅 `textContent` 與原文**逐字相同**（中文 0 差異）
- `prefers-reduced-motion: reduce`：所有 reveal 關閉、0 個隱藏元素、hero 可見
- 鍵盤：`focus-visible` 2px 描邊正常
- Console：0 錯誤、0 警告

### 7.5 第四輪：三十秒摘要改成 sticky scrollytelling

**做法**：`#seconds` 由一個普通深色帶改成 250vh 嘅高區段，入面嘅面板 `position:sticky` 固定喺畫面上。滾動經過嗰段時，一條進度線由 0 填到 1，同時十個項目（六個數字 + 四條答案）逐個「點亮」—— 數字係由 0 count up 到目標值，答案係由 16% 透明度淡入。點亮次序 0–9 寫喺 `data-step` 入面。

**自動降級（重要）**
| 情況 | 行為 |
|---|---|
| 面板內容高過 `100vh − 120px`（手機、中文版、部分平板） | 加 `.scrolly--static`：取消 sticky，變成普通段落，十個項目一次過顯示 |
| `prefers-reduced-motion: reduce` | 同上，直接靜態顯示 |
| 視窗改大細 | 即時重算 fit，必要時喺 sticky / static 之間切換 |

**呢一輪捉到嘅 bug**

1. **sticky 完全失效，畫面變全黑** —— `.band{overflow:hidden}` 係 sticky 嘅祖先，`overflow` 唔等於 `visible` 會令 `position:sticky` 失效（元素只會喺嗰個容器內「黏」，而嗰個容器唔會捲動）。修：`.scrolly{overflow:visible}`。
2. **`data-step` 掛咗去錯嘅地方** —— hero 嘅 stat strip 同三十秒帶嘅六個數字卡係同一段 markup，機械式取代令四個 `data-step` 掛咗落 hero（而且重複咗 step 2、漏咗 step 4）。修：改為逐行精準重編號，並清走 hero 嘅殘留屬性。
3. **中文版面板內容被裁切** —— 中文 Q&A 較長，行尾貼死內容邊界。修：欄位比例由 1.06/0.94 改成 0.9/1.1，`li` 加 `padding-right:8px`、行高 1.6。
4. **光暈 pseudo-element 令整頁橫向溢出 86px** —— `inset:-10vh -6vw` 嘅負水平 inset 撐闊咗文件。修：改成 `inset:-14vh 0`，並移除令文字被裁的 `overflow:hidden`。
5. **手機版靜態降級仍然佔住 300vh 空位** —— media query 寫喺 `.scrolly--static` 之後，把 `height:auto` 蓋返。修：改成 `.scrolly:not(.scrolly--static){height:300vh}`。

**覆核**：桌面（1440）sticky 模式、十個項目按 0→10 逐個點亮、進度線同步；中文版同樣；375 / 320px 自動靜態降級；七個闓度橫向溢出全部 0；Console 0 錯誤。
