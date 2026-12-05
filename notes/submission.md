# 交件資料（comp.hackbiz.tech/submit）

| 欄位 | 內容 |
|---|---|
| Team number | 11 |
| Team name | **Parallel**（或 Two Realities） |
| Student names | Nick Kan, Linda Huang, Leo Kei |
| Project title | **instax Parallel** |
| Website link | https://instax-parallel.vercel.app/ |
| Project description | 見下面 A 版（143 words） |

---

## A 版（建議用，143 words）

```
Every phone can now show you the life you didn't live. None of them can print it.

instax Parallel is a new camera and a new film pack that print two real photographs from one press: the one you took, and the one you almost took. The second is permanently marked POSSIBILITY in the border. Same sheet, same chemistry, same ninety seconds. A Keep-card holds the pair as one object.

The business is blunt: film makes every customer shoot twice as much, and every photograph carries a 13% premium. HK$46M over 24 months, HK$626M of revenue in three years, cash break-even in month 16.

Phase 1 needs no new hardware. A firmware mode on the instax mini Evo 2, plus instax UP!, runs the entire pilot.

We are asking Fujifilm for one thing: the right to print what people already want to keep.
```

## B 版（102 words，最短）

```
A phone can show you a million versions of your life. None of them is a photograph.

instax Parallel prints two real instax prints from one press: the moment you lived, and the moment you almost lived — the second permanently marked POSSIBILITY. Same sheet, same chemistry, same ninety seconds.

It pays the way a consumable pays: film makes every customer shoot twice as much, at a 13% premium per photograph. HK$46M over 24 months, HK$626M revenue in three years, break-even in month 16. No new hardware in Phase 1.

Give Fujifilm the right to print what people already want to keep.
```

## C 版（126 words，技術派）

```
No camera on earth prints two physical photographs from one press. We found the way.

instax Parallel is a new instax camera and film pack. One press, two real prints: the one you took, and the one you almost took, permanently marked POSSIBILITY. The sheet and the chemistry never change — so there is no new tooling, no new format, and no new supply chain.

The economics are a consumable's economics. Film makes every customer shoot twice as much, each photograph priced 13% higher. HK$46M for 24 months, HK$626M of three-year revenue, break-even in month 16, and the first HK$1.5M of deposits arrive before a single camera ships.

Fujifilm is the only company on earth that can do this. We are asking for a 90-day pilot.
```

---

## 交件後

1. 撤銷 個 GitHub classic PAT（`ghp_…`，scope 包含 `admin:enterprise` / `delete_repo`）：GitHub → Settings → Developer settings → Personal access tokens → 刪除。
2. **唔好**重新 connect Vercel 同 git：之前 account 級 deployment protection 令每個 git deployment 都係 BLOCKED，而且會搶走 production alias（網址會 404）。部署已經改為 script 自動釘 alias。
