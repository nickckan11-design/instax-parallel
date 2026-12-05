# Buildwise Build Mode — ready-to-paste master prompt

> Copy everything inside the code fence below and paste it into Buildwise **Build Mode**.
> Source of truth = `notes/site-copy.md`. If you change a number here, change it there too.
> Keep the prompt in English — the site content is English.

---

## Paste this (single block, no edits)

```
Build a single-page marketing website for a business plan I will present to the CEO of Fujifilm
about a new product line for the instax instant camera brand, pitched from Hong Kong.

AUDIENCE
Fujifilm's CEO, the Consumer Imaging product team, and the investment committee.
TONE: confident, premium, concise, business-first. No hype, no emoji, no exclamation marks.
Every number on this site must come from the content I give you. Do not invent, round differently,
or add any figure that is not in this brief. Where I label something "Assumption", keep the word
"Assumption" visible next to it.

LANGUAGE: English throughout.

VISUAL STYLE
Clean, modern, premium product-launch. Near-white background (#F7F7F5) with one strong accent
colour (Fujifilm-style green #1B7F4B is fine) plus near-black text (#111). Generous whitespace,
large type, real charts and diagrams, thin hairline rules, no clip-art, no stock-photo collage.
It should look like a real corporate pitch deck in website form, and be fully readable and usable
on a 390px-wide phone. No external fonts, no CDN links, no hotlinked images - use inline SVG and
CSS for every graphic. Use a charting library to draw real charts, never images of charts.

STRUCTURE - use exactly these eight sections, in this order, with these headings:

1. HERO
2. THE PROBLEM - why the current instax lineup leaves money on the table
3. THE OPPORTUNITY - market facts
4. THE PRODUCT - instax Moments
5. THE BUSINESS CASE
6. THE MARKET - who buys, and why us
7. RISKS & MITIGATION
8. ASK / CLOSE

Also add a slim sticky top nav with the 8 section names, a footer with the team name and a contact
line, and a small "How to read this deck" note under the hero that says every figure is either
sourced or explicitly labelled Assumption.

HERE IS THE CONTENT. USE IT VERBATIM.

SECTION 1 - HERO

Headline: instax Moments - the first instax camera that keeps giving after the shutter.

Subheading: Every shot prints on instax film and generates a ready-to-post digital version in
about four seconds, filed automatically into a Memory Book that grows every month you own it.

Two supporting lines below the headline:
- Proof: instax FY2025 sales reached 200 billion yen - a fifth record year in a row - and
  Consumer Imaging grew +22.5% year on year in Q2 FY2026. The demand is real. The gap is what
  happens after the shutter.
- The bet: a new high-margin service line on top of the world's fastest-growing camera brand -
  HK$375M cumulative revenue in three years, break-even in month 14.

Two buttons: "See the product" and "See the business case". Primary and secondary styling.

Hero visual: a CSS/SVG render of a rounded-square hybrid camera ejecting an instax mini sheet,
with a small floating phone card beside it showing the matching "Moment" digital layout version.
Draw it with inline SVG - do not use an image file.

SECTION 2 - THE PROBLEM

Intro paragraph:
instax sells beautifully and then forgets the customer. Every product in the line ends at the
print: the photo is in the user's hand and nowhere else. No archive, no software, no service, no
data - and therefore no recurring revenue beyond "buy another pack of film."

Second paragraph:
The customer we are leaving on the table. A 24-year-old Hong Kong student or junior designer
shoots roughly 40 instax prints a year, spends about HK$350 on film, and ends up with a shoebox.
Nothing turns a good shot into something postable. Nothing makes them come back to the brand
except the next box of film, and nothing tells them that in 2024 they took 300 photos with their
grandmother.

Then this table, columns: Current instax product | What it does | Who it leaves out
- instax mini 13 / SQUARE 2 (HK$890 / HK$850) | Analog point-and-shoot. One button, one print. |
  Social-first users; anyone who wants to post the shot
- instax mini Evo / Evo Cinema (HK$2,980) | Digital sensor + instant print, film filters, sound
  and video | Prints, yes - but the shot is still gone. No archive, no service layer
- instax Link 3 printer (HK$1,250) | Prints photos taken on a phone | The photographer isn't even
  in the frame; the moment belongs to someone else's phone
- Phone camera + editing app | Infinite archive, perfect images | Nothing physical. The photo never
  exists in the hand

Then a highlighted callout box:
The structural gap: Fujifilm's Consumer Imaging business grew +22.5% in the last quarter and instax
is now 64% of all Imaging revenue - yet the entire model is one-time hardware plus consumables.
There is no subscription, no software, and no owned relationship between the brand and the customer
after the shutter fires.

SECTION 3 - THE OPPORTUNITY

Show these as 4 large stat tiles in a row (2x2 on mobile):
- 200 billion yen - instax FY2025 sales - fifth consecutive record year
- +22.5% - Consumer Imaging revenue growth, Q2 FY2026 - from 85.3bn to 104.5bn yen
- 64% - instax share of Fujifilm Imaging revenue - up from 58% a year ago
- -5.1% - Professional Imaging (X / GFX) revenue - 60.9bn to 57.7bn yen

Then two supporting fact blocks:
- Supply is the constraint, not demand. On 20 Oct 2026 Fujifilm committed a further 3 billion yen
  to instax film lines - taking capacity to roughly 20% above FY2026 and 70% above FY2022, fully
  operational by spring 2028. Demand has been outrunning supply for years; Fujifilm is building
  for it.
- R&D is already pointed here. Imaging R&D more than doubled in Q2 FY2026 to 5.2 billion yen
  (+108% year on year; 9.5bn in H1, +73%). Fujifilm is spending to build something new. This
  proposal says what.

SECTION 4 - THE PRODUCT - instax Moments

Intro:
A hybrid instant camera with a built-in AI processor. You press the shutter, instax film ejects,
and four seconds later the camera hands you a second version of the same moment - a laid-out
digital "Moment" with a postcard frame, caption, optional English/Chinese translation and share
copy - already filed in your Memory Book.

Then a horizontal 4-step "How it works" flow with numbered circles, simple line icons in the
accent colour, and arrows between them:
1. Shoot - hybrid sensor, instax mini film prints in the hand in 90 seconds. On-device AI removes
   passers-by and warns you about blown highlights before the shutter, not after.
2. Compose the Moment - the camera generates a second, share-ready digital version: layout,
   typography, caption and translation, in about 4 seconds. No app, no editing, no upload.
3. File it - every shot is auto-indexed by date, place and the people in it (face clustering runs
   on-device), and rolls into a continuously updated Memory Book: a month-by-month album that never
   needs tidying.
4. Recap - once a month, Moments auto-edits a 30-second highlight reel with a title and hands it
   to you to post. This is the habit that brings the customer back.

Then a comparison table, 5 columns: attribute | instax Moments | instax mini Evo Cinema |
Polaroid Now+ Gen 3 | Phone + instax Link 3. Rows and exact cell text:
- Price: HK$2,499 (+3 months Moments Pass free) | HK$2,980 | HK$1,499 | HK$1,250 (printer only)
- Format: instax mini, 10 shots per pack | instax mini | Polaroid i-Type, 8 shots per pack |
  instax mini / Square
- After the shot: AI-generated share-ready version + Memory Book archive + monthly auto-recap |
  Filter, print, record sound and video | Polaroid app filters, print | Print only; photos live on
  the phone
- Sharing: One tap to post - the Moment is already laid out | Manual app export, no layout |
  Manual app export | Manual app export
- AI: On-device: subject clean-up, framing hints, face clustering, layout and caption generation,
  monthly recap | None (filters only) | None (filters only) | Platform apps, but nothing that owns
  the archive
- Ongoing cost to the user: HK$38/mo Moments Pass (optional) + about HK$8 per print | about HK$8
  per print | about HK$15-16 per print (Polaroid packs HK$120-160 per 8-10 shots) | about HK$8
  per print
- Where it runs: 4 sec, on-device + private cloud | - | - | -

Then a sub-heading "Why AI, specifically" with a 3-column table: Use of AI | What it does | Why AI
and not rules
- Moment composer | Lays out the frame, picks a caption, translates English/Chinese, writes the
  share copy | Typography, layout judgement and translation are generative tasks - no fixed
  template set covers them
- Memory Book indexing | Groups photos by date, place and recurring people; names the trip, the
  occasion | A calendar cannot know that the same three faces appear at a wedding and at a beach in
  November
- Clean-up and framing hints | Removes passers-by from the background; warns before you over-expose
  | Detection is what makes the shot survivable in a crowd - the failure mode of instant cameras
- Monthly recap | Auto-edits a 30-second montage with a title | Editing a year of photos by hand is
  exactly the chore people never do
- Event analytics (instax Live) | Live footfall, share counts and hashtag performance for
  organisers | Event data is worthless without interpretation, and organisers have none

Then a distinct, visually different callout panel titled "Where we deliberately do not use AI - and
why":
We do not generate the photograph. People pay for a real moment, not a rendering. We do not
beautify or reshape faces - that is a trust risk and it is the fastest way to lose the customer who
bought a camera to capture real people. We do not train on customer photographs without explicit
opt-in, and customers' images are processed on-device by default. These are not omissions; they are
the reasons people will pay Fujifilm for a service rather than use a free app.

SECTION 5 - THE BUSINESS CASE

Sub-block 1, "Revenue model - three streams on one customer", as three numbered items:
1. Hardware: instax Moments at HK$2,499 retail, one-off.
2. Moments Pass: an optional service subscription at HK$38/month (HK$456/year) that unlocks the
   Memory Book, unlimited Moment compositions and the monthly recap. Three months are included
   with every camera.
3. Consumables: every Moments owner buys instax film - we model 4.5 packs per year (Assumption:
   +12% versus a mini owner, because a shareable Moment creates more shooting occasions).

Then this highlighted line:
The strategic point: Fujifilm's Consumer Imaging is a hardware-plus-consumables business. Moments
adds the first software/service revenue line in Consumer Imaging, at a 68% gross margin.

Sub-block 2, "Unit economics per camera sold", as a table. Put the word Assumption in the Note
column wherever it appears.
- Retail price | HK$2,499 | -
- Net revenue to Fujifilm | HK$1,750 | Assumption: about 30% trade/distribution margin to reach
  HK retail
- Unit cost | HK$830 | Assumption: BOM including on-device AI SoC, assembly, packaging, inbound
  freight, warranty provision
- Gross profit per unit | HK$920 (52.6%) | -
- Moments Pass attach rate | 55% of owners start a trial | Assumption
- Trial to paid conversion | 70% | Assumption
- Subscription gross profit | HK$26/month (HK$38 minus HK$12 service cost) = 68% | Assumption:
  HK$12/mo covers AI inference, storage and support
- Film pull-through | 4.5 packs/yr; net HK$50/pack, gross HK$18/pack | Assumption
- Blended LTV per customer | HK$1,201 (hardware HK$920 + subscription HK$200 + film HK$81) |
  Assumption: 20-month average paid lifetime
- CAC (Year 1) | HK$450 (Y1 marketing HK$3.6M divided by 8,000 customers) | -
- LTV / CAC | 2.7x | -
- Payback per customer | 4.5 months | -

Then a 4-tile stat row: Gross margin on hardware 52.6% | Gross margin on Moments Pass 68% |
LTV / CAC 2.7x | Payback 4.5 months.

Sub-block 3, "Pricing table": Product | Price | Unit cost | Margin
- instax Moments camera | HK$2,499 retail / HK$1,750 net | HK$830 | 52.6% gross
- Moments Pass (subscription) | HK$38/month | HK$12/month | 68% gross
- instax mini film (consumable) | about HK$82-95 per 10-shot pack at Fortress | - | about 36%
  gross (net HK$50)

Sub-block 4, "Launch plan - three phases": Phase | Timing | Channel | Target units
- Phase 1 - Hong Kong pilot | Months 1-12 | 5 partner retail chains + the FUJIFILM HOUSE OF
  PHOTOGRAPHY at The Mills + 12 event pilots | 8,000 cameras
- Phase 2 - HK rollout + Singapore + Taiwan | Months 13-24 | FOTOMAX 54-store network + Fortress
  and AV Life + brand-led direct | 45,000 cameras
- Phase 3 - + Malaysia, Philippines, Vietnam, and instax Live | Months 25-36 | FOTOMAX and CHKP
  corporate accounts + mall and event operators | 120,000 cameras

Sub-block 5, "Customer forecast". Draw a real grouped bar chart plus a real line chart from these
exact numbers (do not draw them as images):
              Year 1    Year 2    Year 3
Cameras sold  8,000     45,000    120,000
Camera revenue HK$14.00M HK$78.75M HK$210.00M
Subscription revenue HK$0.35M HK$6.32M HK$20.76M
Film revenue HK$1.80M HK$10.13M HK$27.00M
instax Live revenue -  -  HK$5.80M
Total revenue HK$16.15M HK$95.20M HK$263.56M
Gross profit HK$8.25M HK$49.37M HK$137.34M
EBITDA -HK$4.35M +HK$23.87M +HK$78.52M

Then a donut or bar chart of revenue mix in Year 3:
Camera revenue HK$210.00M, Film revenue HK$27.00M, Subscription revenue HK$20.76M,
instax Live revenue HK$5.80M.

Then the summary line:
Three-year cumulative: revenue HK$375M (about 6.7 billion yen), gross profit HK$195M,
EBITDA HK$98M.

Then "Marketing plan - Year 1 (HK$3.6M)": Channel | % | Budget | Expected return
- Retail demo activations + KOL/creator partnerships | 40% | HK$1.44M | 3,200 trial activations
  at HK$450 CAC
- Event and FOTOMAX co-branded pilots (weddings, mall activations, IP exhibitions) | 35% |
  HK$1.26M | 2,400 event-driven cameras at HK$525 CAC
- Performance digital and social (Instagram, Xiaohongshu, TikTok) | 25% | HK$0.90M | 2,400 cameras
  at HK$375 CAC

Then: Year 2-3 marketing settles at 10% of revenue as the business shifts from launch spend to
channel leverage.

Sub-block 6, "Phase 3 second revenue line - instax Live". Paragraph:
An AI-assisted self-service photo station for malls, weddings, concerts and exhibitions: guests
scan a QR, get an AI-assisted portrait with event-branded framing, and leave with an instax print
and a personalised postcard. The organiser gets a live dashboard of footfall and share performance.

Paragraph:
Why this is credible and not a slide: FOTOMAX is Hong Kong's largest photofinishing chain - 54
stores, established 1982, and part of China-Hongkong Photo Products Holdings, the exclusive
FUJIFILM distributor in Hong Kong and Macau since 1968. FOTOMAX already runs on-site interactive
photography and personalised-printing zones for exhibitions (for example the CHIIKAWA ARTIVERSE
show at K11 MUSEA, Aug-Sep 2026) and serves about 330,000 members. instax Live is not a new
channel we must build; it is productising a service our exclusive local distributor already sells.

Then a small table: instax Live, Year 3 | Value
- Stations deployed in Hong Kong (from month 7) | 60
- Station licence | HK$2,500/month
- Prints (800 per station per month) | 288,000
- Net revenue per print | HK$12
- Event sponsorships | 24 events x HK$60,000
- Year 3 revenue | HK$5.80M, gross margin about 52%

SECTION 6 - THE MARKET - who buys, and why us

Sub-block 1: "Three customer segments" as three persona cards side by side. Card headings:
Chloe, 24 - HKU student and part-time creator | Mr. Lam, 42 - wedding and event photographer,
studio owner | Mei, 58 - family and travel buyer. Each card has these four rows: What they want /
Current behaviour / What they pay today / What they would pay, plus a "Why we win" line.
- Chloe: Wants a print and something to post, in one second. Currently uses instax mini 13, about
  4 packs a year, films photos manually into Instagram. Pays about HK$350 a year on film. Would
  pay HK$2,499 + HK$38/mo. Why we win: the Moment is already laid out - zero editing.
- Mr. Lam: Wants reliable volume, event-branded layouts, one supplier. Buys 200+ packs a year, no
  system, no data, re-does layouts by hand. Pays about HK$18,000 a year on film. Would pay
  HK$2,499 per unit or an instax Live licence per event. Why we win: volume film pull-through
  plus event analytics in one box.
- Mei: Wants the 20 years of prints, organised, without doing it herself. instax mini + Square for
  grandchildren; prints sit in a box. Pays about HK$500 a year on film plus an occasional
  photobook. Would pay HK$2,499 + a family plan at HK$68/mo. Why we win: the Memory Book is the
  only product that solves "where are the 2019 photos".

Sub-block 2: "Market sizing - bottom-up, six launch markets". Table: Market | Population aged
18-34 | est. instax usage rate | Active instax film buyers per year
- Hong Kong | 1.90M | 22% | 236,000
- Singapore | 1.50M | 25% | 225,000
- Taiwan | 5.20M | 18% | 468,000
- Malaysia | 9.30M | 12% | 502,000
- Philippines | 31.00M | 5% | 620,000
- Vietnam | 27.00M | 6% | 648,000
- Total | 75.9M | - | 2,699,000 active buyers

Footnote: Population from Hong Kong Census and Statistics Department and UN World Population
Prospects 2024. The instax usage rate and active-buyer conversion are our assumptions, anchored to
Fujifilm's own disclosure that instax sells in 100+ countries with about 90% of sales outside Japan
and has passed 100 million cumulative units.

Then a highlighted line:
Penetration we are asking for: Year 3 sells 120,000 cameras and reaches 60,928 subscribers - 4.4%
of active instax film buyers in our six launch markets take a Moments camera, and 2.3% become paying
subscribers. We are not asking for a global share; we are asking for less than one in twenty of the
customers Fujifilm already sells film to.

Sub-block 3: "Comparison with what is already on the market". Table with 6 columns: attribute |
instax Moments | Polaroid Now+ Gen 3 | Polaroid Flip | Phone + instax Link 3 | Fujifilm X100-series
(digital). Rows:
- Price (HK): HK$2,499 | HK$1,499 | HK$1,899 | HK$1,250 | from about HK$13,000
- Physical print: Yes, instax mini | Yes, Polaroid i-Type | Yes, Polaroid i-Type | Yes, instax |
  No
- Print cost per shot: about HK$8 | about HK$15-16 | about HK$15-16 | about HK$8 | -
- Owns an archive after the shot: Yes - Memory Book | App gallery only | App gallery only | Phone
  gallery only | Yes, but no print
- AI does something for you: 5 production features | Filters | Filters | - | None on the print side
- Ongoing relationship: HK$38/mo service | None | None | None | None

Sub-block 4, styled as an honest caveat box titled "Where we are weaker - honestly":
- We are more expensive at purchase than the entry point. A mini 13 costs HK$890. Moments at
  HK$2,499 asks for 2.8x that. Our answer is the service and the print economics, but for a
  customer who only ever wants a print, we are the wrong product.
- We are slower than a phone. The digital Moment takes about four seconds; a phone is instant. If
  the customer only cares about the screen, we lose.
- Fujifilm has no consumer software muscle. The Memory Book needs a mobile app with a habit-forming
  daily loop. Fujifilm's existing X App is camera-centric and has no large consumer base. This is our
  single biggest execution risk, and it is why the ask funds a consumer app team rather than a
  firmware team.
- New film SKU, no manufacturing history. Moments film is a new pack with no yield history, and
  film capacity is currently the industry's binding constraint.
- Polaroid's brand is louder. Polaroid owns the retro moment; our differentiation is functional,
  not emotional. We have to win on what happens next.

SECTION 7 - RISKS & MITIGATION

Table: Risk | Why it matters | How we handle it. Use these six rows, with the full text exactly:
1. Subscription retention is unproven | Our whole strategic story is a service. If people churn at
   3 months, the software thesis collapses. | The hardware is profitable on its own (52.6% gross
   margin). The subscription is upside, not the bet. Year 1 pilot has a hard kill criterion: if
   6-month paid retention is below 45%, we stop investing in the service and run Moments as a
   premium hardware SKU with the Memory Book free for 1 year. We will publish that number
   internally at month 6, and the Board sees it before we spend the Year 2 budget.
2. AI cost per active user erodes the 68% margin | Every subscriber costs us inference, storage
   and support every month. | On-device first: subject detection, face clustering and framing hints
   run on the camera's own processor, so we only pay for composition and monthly recap. Target
   service cost HK$12/month or less; hard floor of 65% gross margin on Moments Pass; small models
   for curation, larger models only for composition. Batch processing for monthly recaps.
3. Privacy - these are people's faces | We are asking customers to put photographs of family,
   friends and children in a cloud service. One breach or one viral complaint destroys a new brand.
   | Face detection, clustering and indexing run on-device by default. Cloud features are opt-in,
   never opt-out. No third-party model training on customer images without explicit, separately
   revoked consent. Deletion within 30 days of unsubscribe, export in one tap. Compliance reviewed
   against Hong Kong PDPO and EU GDPR before launch, since instax sells in 100+ countries. We will
   publish our privacy design, not just our privacy policy.
4. Silver prices squeeze film margin | Fujifilm has already flagged rising silver costs against
   instax film margins in its own Q2 FY2026 disclosure, and is responding with pricing measures. |
   We do not build the plan on film margin expansion - the model assumes instax's current about 36%
   film gross margin holds. A Moments-specific film SKU priced at a premium tier lifts value per
   shot without raising cost per shot. Longer-term silver sourcing and pricing measures are already
   Fujifilm's stated response; we do not need a new plan, we need to not make it worse.
5. Supply: film capacity is the binding constraint | Demand has outrun supply for years; Fujifilm
   paused new orders for the instax SQUARE SQ1 in Japan. If Moments ships before capacity exists,
   we lose launch momentum. | Launch volumes are volume-committed against the 3 billion yen
   expansion announced 20 Oct 2026 (capacity about 20% above FY2026, about 70% above FY2022, full
   operation spring 2028). Year 1 is 8,000 units - deliberately sized to what existing capacity can
   absorb. If demand exceeds supply, we allocate to high-margin Moments film first. instax Live is
   film-positive: 288,000 prints in Year 3.
6. Competitors copy the feature set | Polaroid, LOMO and Kodak can ship an app filter within a
   year. | They can copy a filter; they cannot copy a Memory Book with three years of accumulated
   behaviour, an installed base of 120,000 cameras, or a Hong Kong service-and-print network. We also
   have the harder-to-copy asset: the exclusive Hong Kong distributor (CHKP, FOTOMAX) that owns the
   printing relationship at the point of sale.

SECTION 8 - ASK / CLOSE

Big number: HK$38M over 24 months.

Table: Use of funds | Amount
- Product development - camera hardware, on-device AI, Moments app, service infrastructure | HK$20M
- Go-to-market - Year 1 HK pilot (HK$3.6M) and Year 2 regional expansion | HK$12M
- Working capital - film inventory pre-commitment, receivables, launch stock | HK$6M

Then "What Fujifilm gets back", as four bullets:
- HK$375M cumulative revenue and HK$195M cumulative gross profit over three years, from a brand
  that already has 100+ million units installed and a 200 billion yen business to sell into.
- HK$98M cumulative EBITDA, with the business cash break-even in month 14 and the HK$38M ask fully
  repaid by operating cash flow in month 28.
- A first software/service revenue line in Consumer Imaging, at 68% gross margin, on a franchise
  that currently converts customers only into film buyers.
- A defensible position in the category, not a feature race: an archive, a service and a local
  print channel.

Then "The decision we are asking for", as three numbered points:
1. Approve a 90-day Hong Kong pilot - 8,000 units, HK$3.6M, gated on a month-6 retention and
   unit-economics review.
2. Name a sponsor in Consumer Imaging and one in Fujifilm Hong Kong to make the FOTOMAX and CHKP
   conversation real.
3. Next step: pilot design signed off within 30 days; first 500 units in market by month 4.

FINAL INSTRUCTIONS

1. At least four real charts built with a charting library, not images: a grouped bar chart of
   revenue by stream across Years 1-3, a line chart of cumulative customer counts (8,000 ->
   45,000 -> 120,000 cameras and 3,080 -> 19,635 -> 60,928 subscribers), a Year 3 revenue mix
   donut, and a bar chart of the Year 1 marketing split. Label every axis and every value.
2. Every table must be a real HTML table, styled cleanly, with the header row in a subtle accent
   tint. On mobile, tables must scroll horizontally instead of squashing.
3. Add a small "Sources" area near the bottom of the business case section listing the key
   external sources in tiny text: FUJIFILM Holdings results for the half year ended 30 September
   2026 (9 Nov 2026); Fujifilm production-facility announcement (20 Oct 2026); FUJIFILM Holdings
   FY2025 results; Fortress Hong Kong retail listings (5 Dec 2026); LHK Express instant-camera
   buying guide 2026; China-Hongkong Photo Products Holdings annual reports and SAP Hong Kong
   press release (Nov 2026); Hong Kong Census and Statistics Department; UN World Population
   Prospects 2024.
4. Any figure that is an assumption must visibly carry the word "Assumption" near it.
5. Do not invent extra statistics, awards, customer quotes, logos or partner names beyond those
   listed here. Do not use the words TBD, placeholder or lorem ipsum anywhere.
6. Make sure it works on a 390px-wide phone: no horizontal page overflow, buttons at least 44px
   tall, readable text, charts legible on small screens.
7. Add subtle scroll-reveal animation, but keep it fast and keep every section fully readable
   without animation.
8. Team and footer: use the team name and contact line I give you at the end. If I have not given
   you one yet, leave the footer as "instax Moments - presented by [TEAM NAME], Genesis HackBiz
   2026" and a single contact line reading "[CONTACT EMAIL]" so I can replace it later.
```

---

## Follow-up prompts — send ONE at a time, in this order

```
Make the hero section much stronger: bigger product visual, one line of benefit plus one line
of proof (a number), and make the two buttons look like primary/secondary.
```

```
Redesign the business case section so the numbers are the hero: use a 4-tile stat row
(unit price, gross margin, year-1 units, year-1 revenue), then the chart, then the tables.
```

```
Make the "How it works" flow an actual horizontal 4-step diagram with arrows, numbered
circles and one line of text each. Keep the icons simple line icons in the accent colour.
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
Give the "Where we are weaker - honestly" box its own distinct visual treatment so it reads
as deliberate candour, not an apology. Then make the six-row risk table readable on mobile.
```

---

## Self-check before Deploy

- [ ] No `TBD`, `placeholder`, `lorem ipsum`, `[TEAM NAME]` or `[CONTACT EMAIL]` left
- [ ] All 8 sections present, in order, with the exact headings
- [ ] ≥4 real charts (charting library), ≥4 tables, ≥3 stat-tile rows
- [ ] Every assumption labelled "Assumption"
- [ ] Numbers match `notes/site-copy.md` (spot-check: HK$375M cumulative revenue, HK$2,499 price,
      HK$8,000 / 45,000 / 120,000 units, 3,080 / 19,635 / 60,928 subscribers)
- [ ] Opens on a 390px phone, no overflow, buttons ≥44px
