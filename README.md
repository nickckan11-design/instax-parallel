# instax Parallel — a business plan for the CEO of Fujifilm

**One moment. Two realities.**

A new instax camera and a new instax film pack that print the photograph you took — and the
photograph that almost happened. Both on real instax film, both in ninety seconds.

**Live site:** https://instax-parallel.vercel.app

---

## The idea in one paragraph

The most viral thing in consumer imaging right now is asking a phone what your life could have
looked like. It is shared, it is discussed, and it stays on a screen. instax Parallel is the
hardware-and-film answer: press the shutter once and the camera prints **two real instax mini
photographs** — the reality, and one parallel you chose from three generated possibilities.
A *Parallel Keep-card* holds the pair together, because a pair you can separate is just two
photographs.

Instax is the only brand on earth that can do this. The physical half of that moment does not
exist anywhere else.

## The numbers

| | |
|---|---|
| Ask | **HK$46M** over 24 months |
| Three-year cumulative revenue | **HK$625.9M** |
| Three-year cumulative gross profit | HK$302.8M |
| Three-year cumulative EBITDA | HK$175.1M (break-even month 16, ask repaid month 27) |
| Year 3 customers | 152,000 cameras, 548,000 pack buyers, 210,800 subscribers |
| Revenue lines | Parallel Pack HK$198 (38% GM) · Keep-card HK$18 (81%) · camera HK$2,980 (32%) · Parallel Pass HK$68/mo (94%) · City Memory B2B licences |

## Why it is worth Fujifilm's time

- **+13% revenue per unit of film**, and **50–100% more film volume per active buyer** — the
  product that monetises the ¥3bn film capacity expansion Fujifilm is already building.
- A **software and subscription revenue layer** in Consumer Imaging at 94% gross margin, on a
  franchise that currently converts customers only into film buyers.
- A **brand position nobody else can take**: Polaroid's October 2026 Polaroid Mod was reviewed as
  "a thousand times more fun than AI", so the category is empty on this lane.

## Repository

```
site/index.html        the deliverable — single self-contained file (inline CSS + JS, zero CDN, offline-openable)
site/assets/           imagery (AI-generated example outputs)
notes/                 research, market data, the Buildwise build prompt
CHALLENGE.md           the official brief, decomposed, and our answers to all four required questions
PITCH.md               five-minute pitch script and Q&A
PITCH.md / RUNBOOK.md  on-site runbook
tools/deploy-vercel.py one-command static deploy to Vercel (REST API, no node/npm needed)
```

## Deploying

```sh
VERCEL_TOKEN=… python3 tools/deploy-vercel.py instax-parallel
```

Static site, no build step. The Vercel project has deployment protection switched off so the URL
is public.

## Data and sources

Every external figure in the business plan is sourced. The full list of 16 sources is in
section 10 of the site, and the market anchors with their sources are in `CHALLENGE.md`.
Primary sources include FUJIFILM Holdings' results for the half year ended 30 September 2026
(9 Nov 2026), Fujifilm's instax film production-facility announcement (20 Oct 2026), the instax
mini Evo 2 / instax UP! / instax Biz product announcements, China-Hongkong Photo Products Holdings'
annual reports, Digital Camera World and TechRadar coverage, and the Hong Kong Census and
Statistics Department. Everything not sourced is explicitly labelled an assumption.

---

Genesis HackBiz 2026 · City University of Hong Kong · 5 December 2026

*instax and Fujifilm are trademarks of Fujifilm Corporation. This is an independent student
proposal and is not affiliated with or endorsed by Fujifilm Corporation.*
