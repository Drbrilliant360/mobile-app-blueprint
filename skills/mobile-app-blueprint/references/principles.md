# Principles — what the three studios do, and what we take

This file records what was observed in the source work (December 2026) and the
technique each observation became. These studios' screens are their own work: learn
the technique, never copy a screen, logo, illustration or brand asset.

## Contents
1. UXDA — strategy, structure, identity
2. Ron Design Lab — visual language and ergonomics
3. Lué Studio — craft and finish
4. The shared pattern across all three
5. Where they disagree, and what we choose

---

## 1. UXDA (theuxda.com) — financial UX

Looked at: portfolio (Emirates NBD, Liv X, Garanti BBVA eTrader, NMB Mkononi,
GCash GInvest, Bineo, Private Wealth Systems, BKT, United Arab Bank), the Liv, Bineo
and BKT case studies, their methodology article, and the Play Store listings of
NMB Mkononi, Liv X and BKT Smart.

### How they think
- **Value before screens.** Their published method starts with design thinking
  (Empathize → Define → Ideate → Prototype → Test) and a "Brand – User – Product"
  frame: what the brand stands for, what the user feels and needs, what the product
  can do. Screens come after those three are written down.
  → *Step 1 of the skill: frame the product before drawing.*
- **Emotion is a requirement.** For Bineo (Mexico) research showed people saw banks
  as untrustworthy, so the brief became "feel cared for": plain language, transparent
  information, a dashboard that explains opportunity instead of listing accounts.
  For BKT (Albania) the perception was "big, formal, like working in an Excel
  sheet", so the brief became "friendly and approachable".
  → *Write the intended feeling down; choose shapes, tone and color to serve it.*
- **A distinct digital brand identity per product.** Liv X borrows from fashion
  magazines and galleries — black canvas, yellow accent, the looping logo line drawn
  behind headers. NMB Mkononi is warm ember gradients on near-black with local
  imagery (Kilimanjaro on the virtual card). BKT is soft white cards on a red
  gradient header. Same banking jobs, three unmistakable apps.
  → *The Identity section: brand color, theme, typeface, one signature motif, voice.*
- **Local soul.** NMB's "world-class banking, Tanzanian soul": local landmarks,
  names, languages, services (airtime bundles, mobile-money style flows).
  → *Design with real local content; localise money, dates and imagery.*
- **Progressive disclosure.** GCash invest for 90M users and Garanti eTrader both
  serve novices and experts: the simple path is the default, depth is one tap away.
  → *3–5 things now, the rest one level down.*
- **Self-service.** BKT's goal was removing the need to visit a branch — every
  everyday task completes in the app without help.
  → *Every flow ends in a clear confirmation; errors say how to fix themselves.*

### Recurring structure seen in their apps
| Pattern | Seen in | Blueprint component |
|---|---|---|
| Greeting header with avatar left, search / hide-balance / chat icons right | Bineo, Liv X, NMB | TopBar (home variant) |
| Balance as the largest element; decimals and currency smaller and muted | Liv X, Bineo, BKT | BalanceHero |
| One-tap hide balance (eye) | Bineo, Liv X | BalanceHero `maskable` |
| Row of circular quick actions with labels (Top up, Send, Request, Bills) | Liv X, NMB | QuickActions |
| 5-slot tab bar, centre slot is a raised "move money" action | Bineo, BKT | TabBar `centerAction` |
| Pill segmented control with brand-colored active segment | Liv X | SegmentedControl |
| Product list cards with a thin colored left edge | Liv X | Card `accentEdge` |
| Dismissible nudge card ("Categorize this transaction") | Bineo | Banner / nudge Card |
| Insight card with a ring ("Safe to spend") | Bineo | StatTile + ProgressRing |
| Slider on a tick ruler for amounts and instalments | NMB, Liv X | RulerSlider |
| Option grid of outlined chips (tenure: 1 day … 28 days) | NMB | Chip `choice` grid |
| Slide to confirm for transfers | Liv X | SlideToConfirm |
| Story-style rings for offers | Liv X | StoryRing |
| Line icons in tinted rounded-square containers | BKT | Icon container `soft` |
| Services grid of icon tiles with 2-line labels | BKT, NMB | Tile grid |
| Rewards screen with a character/3D illustration | NMB | SuccessScreen / hero Card |
| Filter chips row above a categorised launcher ("All, New, Banking…") | NMB | Chip `filter` row |

## 2. Ron Design Lab — "App Mobile, Part 1" (7 concepts)

Looked at: the full case page (GoodNotes, Neatsy, Personal Assistant, S&I, Veri,
Subway AR, WellBeings) including every screen image.

### How they think
- "Mobile UX for enterprise does not mean shrinking a desktop screen. It means
  rewriting the workflow for a device users open standing up, in a hurry, one thumb
  at a time." → *Thumb-zone rule; one job per screen.*
- "Does this let the user think faster, or make them think about the tool?" — the
  test applied to every screen. → *Use it as the review question.*
- "If a control did not serve the current task, it did not appear on the current
  screen." → *Progressive disclosure, again.*
- The best app "is not the one with the most features. It is the one that respects
  the user's time most seriously."
- Reported fixes: making core actions visually dominant cut drop-off; grouping
  related data in cards with consistent scroll behaviour lifted engagement 31%;
  replacing a lookup table with a slider lifted conversion; one-step device pairing
  with a clear cue at every step cut abandonment.

### Visual language observed
- **Canvas:** pure or near black, phone content on very dark grey surfaces; some
  screens flip to a warm off-white or pale tint — each concept still has one palette.
- **One vivid accent per app:** mint (S&I), acid lime (Veri), green (Neatsy),
  violet (Subway), coral/yellow/cream blocks (GoodNotes). Accent fills the primary
  button and one highlighted card, nothing else.
- **Type:** geometric sans. Screen titles are large and light with one bold word:
  "Your **Challenges**", "Scan **right foot**", "3D scan **ready**",
  "**Travel** Cards". Titles often break onto two or three lines ("My / Notes").
- **Numbers:** huge ("$ 9.528.00", "$ 55.320"), with a small tinted trend pill
  beneath ("+$2.520.31").
- **Shape:** cards with 24–32 radius; pill chips with a count badge ("All 23");
  circular 44–56 icon buttons, often outlined; squircle icon tiles.
- **Thumb-reach actions:** a floating paired pill at the bottom (＋ and mic), a
  prev/next pill pair, a big circular mic, a square accent "next" button.
- **Controls:** large stepper (− 8 +) with a unit label, chunky switch with "On"
  text, ruler-style size slider, pager dots/dashes, tabbed brand comparison.
- **Cards as objects:** colored note cards with a small grab handle, cards tilted or
  stacked a few degrees for depth, frosted-glass cards over imagery.
- **Data as line art:** thin multi-line wave forms with a spectrum gradient for
  voice and progress; rings for goals; avatar stacks with "+2".
- **Photography:** full-bleed, real people, with a dark scrim and text set directly
  on the image (onboarding/pairing screens).
- **Presentation labels:** "/ section / subtitle" slash labels and hairline
  connector lines — useful for docs and onboarding, not for app chrome.

## 3. Lué Studio (lue.studio) — craft

Looked at: home, philosophy, works (Firecrawl, Blackalgo, Antimetal, AuthKit, Index,
Reflect, Clearbit, Klarna…). Their portfolio is web and brand, so we take the
finishing standard, not screen layouts.

- **First principles, no templates.** "Every project starts from zero, sketched,
  prototyped, and built from scratch with intention." A two-person designer +
  engineer team. → *Design and build are one loop; the blueprint gives structure,
  the identity is always made fresh.*
- **Storytelling first.** Every case opens with one sentence of what and why.
  → *Onboarding and empty states tell the product's story in a line.*
- **Restraint in type:** one neo-grotesque family at Regular weight, 16 body,
  14 UI labels with +2% tracking, near-black at 80% opacity instead of pure black;
  one oversized serif display line as the single dramatic gesture.
  → *Two weights; text color is `text` (not #000) and hierarchy comes from size and
  opacity before weight.*
- **Material and light:** frosted, softly lit pill controls floating over an
  atmospheric background; content in large-radius containers with hairline borders
  and generous whitespace. → *Glass is reserved for floating chrome over imagery
  (tab bar, top bar, floating pills).*
- **Motion as identity:** every project is shown in motion; hover, scroll and load
  are choreographed. → *Each app gets one signature transition; see motion.md.*
- **Numbered sections** ("01", "02") and coordinates as quiet detail.
  → *Micro-labels and step counters.*
- **Selectivity:** "if we're not world-class at it, we don't do it."
  → *Cut features before cutting quality.*

## 4. The shared pattern

All three converge on the same recipe, which is the blueprint's core:

1. A calm, mostly neutral canvas (often dark).
2. One saturated brand color used sparingly.
3. Very large type and numbers for the one thing that matters.
4. Big soft shapes and generous spacing.
5. Few choices per screen; primary action obvious and reachable.
6. One ownable visual idea per product.
7. Motion and micro-feedback that make state obvious.
8. Human, plain language.

## 5. Where they differ, and our default

| Question | UXDA | Ron Design Lab | Lué | Blueprint default |
|---|---|---|---|---|
| Density | Medium–high (real banking) | Low (concepts) | Very low | Medium: Ron's air on hero areas, UXDA's density in lists |
| Navigation | 5-tab bar + centre action | Often no chrome, floating actions | n.a. | Tab bar for apps with 3–5 areas; floating pill for single-purpose tools |
| Decoration | Brand motif + 3D hero imagery | Line art, tilted cards | Atmosphere, glass | One motif only |
| Theme | Dark or light per brand | Mostly dark | Light site, dark work | Choose per brand; ship both |
| Icons | Line, sometimes in tinted tiles | Thin line, in circles | Minimal | Line icons 1.5 stroke; containers optional |
