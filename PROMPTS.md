# 賽日指令詞典（直接 copy 去同 agent 講）

分三類：**砌網站**、**搵內容與證據**、**準備 Pitch**。
每條都可以直接講，agent 會自動睇 `AGENTS.md` 同 `CHALLENGE.md`。

## A. 砌網站

- 「讀 `CHALLENGE.md`，照住做 `site/index.html`。」
- 「而家做 Problem 段，用 `CHALLENGE.md` 第 2 節嘅資料，寫得具體啲，講到人。」
- 「Solution 段改成用 3 步流程圖講，唔好淨係文字。」
- 「Business Case 段幫我做一張表：持份者 / 得到乜 / 付出乜。」
- 「Evidence 段嘅圖用 CSS 畫，唔好引用外部圖片。」
- 「將成站改成繁中版，英文版保留（另存 index-zh.html）。」
- 「執靚佢：睇 `taste-skill/SKILL.md`，改版面同層次，唔好加新內容。」
- 「手機版檢查：闊度 390px 睇下有冇爆。」
- 「整多一個 `README.md` 講我哋個方案同點跑。」

## B. 搵內容、證據、真實數據

- 「幫我搵 [題目] 相關嘅真實新聞／政府數據，俾 3 個可用嘅數字加連結。」
- 「用 browse 開 [網站]，影張圖，做成 evidence 圖（存去 site/assets/）。」
- 「搵 2 個香港同類服務，寫低佢哋點計錢、邊度唔好，寫成 business case 嘅對比。」
- 「幫我寫 3 句『我哋點解同佢哋唔同』，要有理據唔好有空話。」
- 「將上面啲嘢寫入 `notes/` 俾我 review。」

## C. 準備 Pitch

- 「根據 `site/` 同 `CHALLENGE.md`，寫一份 4 分鐘 pitch 講稿，用廣東話口語，寫入 `PITCH.md`。」
- 「幫我預 8 條 Q&A，答案要短、要有理據。」
- 「將 pitch 濃縮成 3 句 elevator pitch。」
- 「幫我計時讀一次，話要幾耐。」
- 「寫 closing 一句要令人記住嘅。」

## D. 檢查與打包（15:00 前必做）

- 「逐段對 `AGENTS.md` 嘅『網站必備段落』檢查，話我知邊段仲係 placeholder。」
- 「檢查全站有冇 `[` 或 `TBD` 漏咗。」
- 「確認冇任何外部 link（CDN、字體、圖片），要完全離線可開。」
- 「截圖：整張 full-page screenshot 存去 site/assets/ 做 evidence。」
- 「`git add -A && git commit -m "final"` 然後幫我打包 `site/` 成 zip。」

## E. 卡住時

- 「`opencode service status` 睇吓個 service 生死。」
- 「`tail -n 60 ~/.local/share/opencode/log/opencode.log` 睇下有咩 error。」
- 「`browse status` 睇吓仲通唔通到 Chrome。」
- 「讀 `RUNBOOK.md` 嘅『突發狀況』，揀一個做法。」

## 30 秒自我檢查口訣

**內容 → 商業 → AI → 視覺 → Pitch**，五樣都要見到。任何一樣唔見，評審就會問。
