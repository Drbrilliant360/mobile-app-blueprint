# Foundations — tokens

Every visual attribute in an app comes from a token. `scripts/make_theme.py`
generates the full set from one brand color; this file explains each token and when
to use it. Units are density-independent (dp / pt / logical px).

## Contents
1. Color roles
2. Typography
3. Spacing and layout grid
4. Radius
5. Elevation, borders, blur
6. Sizes
7. Opacity and z-order
8. Naming

---

## 1. Color roles

Screens reference **roles**, never palette steps or hex values. Each role has a
light and a dark value.

### Neutrals (about 90% of any screen)
| Role | Use | Dark feel | Light feel |
|---|---|---|---|
| `bg` | Screen canvas | near-black, faint brand tint | off-white, faint brand tint |
| `surface` | Cards, list groups, inputs | one step lighter than bg | white |
| `surfaceRaised` | Sheets, dialogs, menus, cards on cards | two steps lighter | white + border |
| `surfaceSunken` | Wells, inactive track, search field on a card | darker than bg | light grey |
| `border` | Hairline dividers, card outlines | subtle | subtle |
| `borderStrong` | Input outline, outlined buttons and chips | visible | visible |
| `text` | Primary text, key numbers | ~97% white (never pure) | ~near-black (never pure) |
| `textMuted` | Secondary text, labels | ≥ 4.5:1 on surface | ≥ 4.5:1 |
| `textSubtle` | Placeholders, micro-labels, decimals, disabled | ≥ 3:1 | ≥ 3:1 |

Neutrals carry a trace of the brand hue (chroma ≈ 0.005–0.01 in OKLCH). This is why
the reference apps feel "of one piece": NMB's blacks are warm, S&I's are green-grey.

### Brand
| Role | Use |
|---|---|
| `brand` | Primary button fill, active tab/segment, key highlight, focused input border |
| `brandPressed` | Pressed state of brand fills |
| `onBrand` | Text/icon on `brand` (black or white, whichever has higher contrast) |
| `brandSoft` | Tinted containers: selected chip, icon tile, highlighted card, trend pill |
| `onBrandSoft` | Text/icon on `brandSoft` |

Budget: at most **one brand-filled element per screen** plus small accents (active
tab, a trend value). If two things are brand-filled, neither is primary.

### Semantic
`success`, `warning`, `danger`, `info`, each with a `…Soft` container and matching
`on…Soft` text color. Rules:
- Money in = `success`, money out = `text` (not red — spending is normal, not an error).
- `danger` is for errors and destructive actions only.
- Always pair with an icon or word; color is never the only signal.

### Utility
| Role | Use |
|---|---|
| `scrim` | Behind sheets/dialogs (black 56%) and over photos for legible text |
| `glass` | Translucent fill for floating chrome over content (with blur 20–24) |
| `focus` | Focus ring for keyboard / switch-access users |
| `chart1…chart5` | Data series; `chart1` = brand, others harmonised by the generator |

### Gradients
Allowed in three places only: the hero area of the home screen (brand hue glow
fading into `bg`), data-viz line art, and payment-card visuals. Never on buttons,
text or list rows.

## 2. Typography

One family. Weights: 400 Regular, 500 Medium (labels/buttons), 600 SemiBold
(emphasis). Use tabular lining figures for all numbers.

| Token | Size / line | Weight | Tracking | Use |
|---|---|---|---|---|
| `display` | 40 / 44 | 400 | −2% | Onboarding and hero headlines, 2–3 short lines |
| `h1` | 32 / 38 | 400 | −1.5% | Screen title on large-title screens |
| `h2` | 24 / 30 | 400 | −1% | Section hero, sheet title |
| `h3` | 20 / 26 | 600 | −0.5% | Card title, top bar title (large) |
| `title` | 17 / 24 | 600 | 0 | List row title, top bar title, button (large) |
| `body` | 16 / 24 | 400 | 0 | Default reading text, input text |
| `bodySm` | 14 / 20 | 400 | 0 | Secondary text, list subtitle |
| `label` | 14 / 18 | 500 | +1% | Buttons, chips, tabs, form labels |
| `caption` | 12 / 16 | 400 | +1% | Helper text, timestamps, tab bar labels |
| `overline` | 11 / 14 | 600 | +8%, uppercase | Section micro-labels |
| `numeralXL` | 44 / 48 | 500 | −2% | Balance / hero number |
| `numeralLg` | 28 / 32 | 600 | −1% | Stat tiles, amounts in rows of emphasis |

### The signature headline
Set the headline in Regular and bold exactly one word or phrase — the noun the
screen is about:

> Your **Challenges** · Scan **right foot** · Send **money** · Good morning, **Amina**

### Numbers
- Whole part in `numeralXL`/`text`; decimals and currency code at ~55% of the size in
  `textSubtle`, baseline-aligned: **950**.00 AED.
- Thousands separators per locale; never truncate an amount; shrink the font to fit
  (min 28) before wrapping.
- Trend: small pill, `successSoft`/`dangerSoft`, arrow icon + signed value.

## 3. Spacing and layout grid

Scale (token → value): `s0` 0 · `s1` 4 · `s2` 8 · `s3` 12 · `s4` 16 · `s5` 20 ·
`s6` 24 · `s8` 32 · `s10` 40 · `s12` 48 · `s16` 64.

| Relationship | Space |
|---|---|
| Screen side padding | 20 (24 on ≥ 412 wide) |
| Card inner padding | 20 (16 for compact rows) |
| Between cards / list groups | 12 |
| Between sections | 32 |
| Section label → its content | 12 |
| Title → subtitle | 4 |
| Icon → label (inline) | 8 |
| Label → input | 8; input → helper text 4 |
| Between form fields | 16 |
| Between grid tiles | 12 |
| Pinned button → safe-area bottom | 16 |
| Top bar → first content | 16 (8 when a large title follows) |

Grid: 4 columns on phones, 12 gutter. Tiles are 2-up (cards), 3-up (services) or
4-up (quick actions). Tablets: cap content at 600 wide and centre it, or switch to a
two-pane layout — never stretch a phone layout.

## 4. Radius

| Token | Value | Use |
|---|---|---|
| `rXs` | 8 | Tags, small badges, checkbox |
| `rSm` | 12 | Icon tiles, thumbnails, tooltips |
| `rMd` | 16 | Buttons, inputs, small cards, toasts |
| `rLg` | 24 | Cards, tiles, dialogs |
| `rXl` | 32 | Bottom sheets (top corners), hero cards, images |
| `rPill` | 999 | Chips, segmented control, FAB, pills, avatars |

Nested radius rule: inner radius = outer radius − padding (min 8). A 24 card with
12 padding holds a 12 thumbnail.

## 5. Elevation, borders, blur

| Level | Light | Dark | Use |
|---|---|---|---|
| `e0` | none | none | Cards on canvas (use surface tone + optional border) |
| `e1` | 0 1 2 / 6% + 0 4 12 / 4% | border only | Raised card, sticky header |
| `e2` | 0 8 24 / 10% | `surfaceRaised` + border | Floating pill, FAB, tab bar |
| `e3` | 0 16 48 / 16% | `surfaceRaised` + border + scrim | Sheets, dialogs, menus |

- Border width: 1 (hairline). Focused input: 1.5 in `brand`.
- Blur (`glass`): 20–24 radius, used for floating tab bar, floating pills and bars
  over imagery. Provide an opaque fallback where blur is expensive or unsupported.

## 6. Sizes

| Token | Value |
|---|---|
| Touch target minimum | 48 × 48 |
| Button heights | sm 40 · md 48 · lg 56 |
| Input height | 56 (text area min 112) |
| Icon sizes | 16 · 20 · 24 (default) · 32 |
| Icon button | 40 (compact) · 48 (default) · 56 (hero) |
| Avatar | 24 · 32 · 40 · 56 · 80 |
| Top bar height | 56 (+ status bar) |
| Tab bar height | 64 (+ bottom safe area); centre action 56 circle |
| List row min height | 56 single-line · 72 two-line |
| Chip height | 36 (32 compact) |
| Switch | 52 × 32 |
| Checkbox / radio | 24 |
| Progress bar | 6 thick; ring stroke 6–8 |
| Bottom sheet handle | 36 × 4 |

## 7. Opacity and z-order

- Disabled: 40% opacity on the whole control, no pointer events.
- Pressed overlay: 8% of `text` on neutral surfaces; `brandPressed` on brand.
- Scrim: 56%. Image text scrim: linear gradient 0% → 72% black over the lower half.
- Z-order (low → high): content · sticky header · tab bar · FAB · banner · sheet
  scrim · sheet · dialog · toast · system.

## 8. Naming

Use the role names above verbatim in code (`colors.surfaceRaised`, `space.s5`,
`radius.rLg`, `type.title`). Component-level tokens are derived names
(`button.primary.bg = brand`) and live next to the component, not in the global file.
