# Buildwise 操作指南（deliverable 必須喺 Buildwise 砌）

## Buildwise 係咩

- 網址：**https://buildwise.diy/**（Bytewise 自家 AI 學習平台；HACK852 / HackBiz 工作坊就係佢哋教）
- 兩種模式：
  - **Chat Mode** — 問問題、brainstorm、查資料（寫文案、想 business plan 用）
  - **Build Mode** — 講你想要咩，佢寫真 code，預覽、改、**Deploy 同 share**（會攞到公開網址）
- 學生分 **Levels**：level 決定 AI  assist 程度同可唔可以接外部服務。留意 Build Mode 可能要升級先開到。
- **登入**：右上角 Log In / Sign Up（用自己 email；可能工作坊派咗專用帳戶，問導師）。

## 點樣用 browse MCP 幫手操作

呢部 Mac 嘅 Chrome 已經同 browse 配對（`browse status` → Extension: connected）。
所以：**你（人）負責登入／註冊**，之後我可以用 browse 開 Buildwise、開新 build、貼 prompt、睇預覽、撳 Deploy。
⚠️ 登入、驗證碼、付費一律你自己做（見 `~/.agents/AGENTS.md` 嘅安全閘門）。

## 建議工作流（11:15–15:30）

1. **先定 idea**（20 分鐘）：`notes/idea-brainstorm.md` 揀 1 個 idea + 填 `CHALLENGE.md` 嘅數字。
2. **先寫好所有文案**（30 分鐘）：用 Chat Mode 或我幫你出完整英文文案，落 `notes/site-copy.md`。
   → 因為 Buildwise 一次過生成嘅網站，「內容」控制得比「版面」好。**先有內容，再入 Buildwise。**
3. **入 Buildwise → Build Mode**，貼下面嘅 master prompt（一次過俾齊結構同內容）。
4. **Preview → 執**：用後續 edit prompts 逐段執（唔好一次過改太多）。
5. **Deploy → 拎公開網址**（15:15 前一定要有，15:30 死線）。
6. **驗收**：用 browse 開自己個公開網址，手機闊度睇一次，截圖存 `site/assets/`。
7. **交 Projection**：搵主辦嘅提交渠道（通常現場 QR / 表單 / 交俾工作人員），交網址。

## Master prompt（貼入 Buildwise Build Mode；`{{ }}` 內要換成你哋嘅內容）

```
Build a single-page marketing website for a business plan I present to the CEO of Fujifilm
about a new product line for the Instax instant camera brand in Hong Kong.

Audience: Fujifilm's CEO and product team. Tone: confident, premium, concise, business-first.
Language: English. Visual style: clean, modern, premium product launch (white or very light
background, one strong accent colour, generous whitespace, large product images,
real charts and diagrams — no clip-art). It must look like a real corporate pitch deck
in website form, and work on a phone.

Use exactly these sections, in this order, with these headings:

1. HERO
   {{one line: the product idea, who it is for, and the money outcome}}
   Two short supporting lines, and two buttons: "See the product" and "See the business case".
   A large hero image of the product (use an AI-generated or geometric product visual).

2. THE PROBLEM — why the current Instax lineup leaves money on the table
   {{2-3 sentences on the gap in the current lineup and the customer who is underserved}}
   Include a small table: Current Instax product | What it does | Who it leaves out

3. THE OPPORTUNITY — market facts
   {{3-4 real numbers about Hong Kong / Asia instant camera and creative-camera demand,
   with sources named}}
   Show these as 3 big stat tiles.

4. THE PRODUCT — {{product name}}
   {{2-3 sentences describing what it is and what it does}}
   Then a 4-step "How it works" flow with icons: Step 1 → Step 2 → Step 3 → Step 4.
   Then a "What makes it different" comparison table: {{our product}} vs {{competitor A}}
   vs {{competitor B}}, across 4-5 rows (price, format, what you can do after the shot,
   sharing, AI features).

5. THE BUSINESS CASE
   - Revenue model (one paragraph)
   - A pricing table: Product | Price | Unit cost | Margin
   - Unit economics per unit sold
   - Launch plan: 3 phases with timing (Phase 1 pilot, Phase 2 Hong Kong rollout,
     Phase 3 regional), each with a channel and a target number of units.
   - A customer forecast chart: units per year for Year 1, 2, 3 (use a real chart, not an image)
   - Total revenue and profit table for Year 1-3
   - Marketing plan: budget split across 3 channels with the % and the expected return

6. THE MARKET — who buys, and why us
   - 3 customer segments (persona cards: who they are, what they want, what they'd pay)
   - A comparison against similar products already on the market, with an honest
     "where we are weaker" note.

7. RISKS & MITIGATION
   - A 3-row table: Risk | Why it matters | How we handle it (including privacy,
     supply chain, and AI accuracy if the product uses AI)

8. ASK / CLOSE
   - The number we need (budget / headcount / pilot units), what we get back,
     and a clear next step.

Include at least 3 real data charts (bar, line, pie or donut) built with a charting
library, 2 comparison tables, 3 stat tiles, and a footer with the team name and
a contact line.
```

## 執細節用嘅 follow-up prompts（逐條俾，唔好一次過）

```
Make the hero section much stronger: bigger product visual, one line of benefit
plus one line of proof (a number), and make the two buttons look like primary/secondary.
```

```
Redesign the business case section so the numbers are the hero: use a 4-tile stat row
(unit price, gross margin, year-1 units, year-1 revenue), then the chart, then the tables.
```

```
Add a proper footer with the team name, roles, and a contact line. Add subtle scroll
reveal animations but keep it fast and keep everything readable without animation.
```

```
Check the page on a 390px-wide phone: fix any overflow, make the tables scroll
horizontally instead of squashing, and make sure the buttons are at least 44px tall.
```

```
Make the "How it works" flow an actual horizontal 4-step diagram with arrows, numbered
circles and one line of text each. Keep the icons simple line icons in the accent colour.
```

## 後備方案（Buildwise 出事時）

| 情況 | 做法 |
|---|---|
| Buildwise 唔畀註冊 / 要升級 | 問導師（工作坊 sponsor 就係 Bytewise，通常會有現場 code 或免費時段） |
| Buildwise 生成得好慢／唔聽指令 | 改用 Chat Mode 出文案 + 本地靜態站（`site/`），再喺 Buildwise 用「貼上呢段 HTML」類功能；真係唔得就用其他免費 host 頂住，交網址俾主辦，並喺 pitch 解釋 |
| 15:30 前仍未 deploy | **即刻**交任何可開嘅網址（本地站可以俾評審現場睇／用投影），唔好交空白 |

## 提交（Projection Submission）

- 交嘅應該係 **Buildwise deploy 出嚟嘅公開網址**。
- 提交渠道：現場通常有 QR code、表單或工作人員；**唔確定就即刻問導師**，唔好等到 15:30。
- 交之前自查：網址喺手機都開到、冇 `[placeholder]`、冇壞圖、hero 有數字。
