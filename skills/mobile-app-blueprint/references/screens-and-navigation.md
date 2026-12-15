# Screens and navigation

## Contents
1. Navigation model
2. The thumb zone
3. Screen blueprints (11)
4. Flow patterns
5. Responsive and platform notes

---

## 1. Navigation model

Choose one per app and keep to it.

| Model | When | Structure |
|---|---|---|
| **Tab bar** (default) | The app has 3–5 peer areas (banking, commerce, health tracker, super app) | TabBar at the bottom; each tab owns its own stack |
| **Tab bar + centre action** | One action dominates the product (transfer, scan, create, record) | 5 slots, centre is a raised 56 circle that opens the flow as a modal |
| **Hub + floating pill** | Single-purpose tools (notes, companion app for a device, assistant) | One home screen; a FloatingPill with 2–3 actions; everything else is pushed or opened as sheets |

Standard tab sets (rename to fit, keep the order logic: overview → core → action → discover → me):
- Finance: Home · Cards/Wealth · **Transfer** · Lifestyle/Offers · Services/Profile
- Commerce: Home · Browse · **Cart/Scan** · Orders · Profile
- Health/device: Today · Trends · **Log/Scan** · Coach · Profile

Rules:
- Three kinds of movement, three transitions: **push** (deeper, slides from the
  right, has Back), **modal** (a task; rises from the bottom, has Close, hides the
  tab bar), **sheet** (a quick choice or detail over the current screen).
- Max depth from a tab: 3 pushes. Deeper means the information architecture is wrong.
- A flow (transfer, checkout, onboarding, KYC) is always modal: it has its own
  StepProgress, hides the tab bar, and ends in a SuccessScreen that returns to where
  the user started.
- Settings, help and rarely-used features live under Profile/Services — not in a
  hamburger drawer.
- Deep links and notifications land on the exact screen with a working Back to the
  tab root.
- Search is global from the home TopBar and searches features and content
  ("Find benefits, offers, products").

## 2. The thumb zone

Divide the screen into thirds:

| Zone | Content |
|---|---|
| Top third (hard to reach) | Status, greeting, title, read-only info, rarely used icons (search, notifications) |
| Middle third | Scrollable content, the key number, cards |
| Bottom third (easy) | Primary button, tab bar, FAB / FloatingPill, quick actions, input being edited |

- The primary action is pinned at the bottom in flows; on browse screens the tab
  bar / floating actions live there.
- Destructive actions are *not* placed where the thumb rests by default — they go
  in a menu or at the end of a sheet.
- Sheets bring top-of-screen choices down to the thumb: prefer a sheet to a new
  screen for pickers and short forms.

## 3. Screen blueprints

Each blueprint lists the anatomy top → bottom. Start from these.

### 3.1 Home / dashboard
1. TopBar `home`: avatar · search / hide-balance / notifications.
2. Greeting line: "Good morning, **Amina**" (`h2`), optional one-line status.
3. Hero: BalanceHero (or the product's key number / today's summary) on the
   signature motif or hero gradient.
4. QuickActions row (3–5).
5. Optional nudge Banner (one at a time, dismissible).
6. Section "My products / accounts" — cards or ListRows (pager if several).
7. Section "Insights" — 2-up StatTiles or one insight card with ProgressRing.
8. Section "Recent activity" — 3–5 ListRows + "See all".
9. Section "For you / offers" — StoryRings or a media-card carousel.
10. TabBar.

Rules: first viewport shows 1–4 fully. Everything is tappable to its detail. Pull to
refresh. Personalise order by usage; never show more than one promotional block above
the fold.

### 3.2 List / feed (transactions, orders, notes, messages)
TopBar `large` with title + search/filter icons → filter Chip row (sticky) →
grouped list with sticky overline date headers ("TODAY", "YESTERDAY", "12 NOV") →
infinite scroll with skeleton rows → EmptyState when no results (with "Clear filters").
Card grids (notes, products) use a 2-column masonry of colored/media cards.

### 3.3 Detail (transaction, product, item)
TopBar `standard` or `transparent` over a hero → hero block (icon/logo tile 56,
title, big amount or image, status Tag) → primary actions as QuickActions or one
button → details Card of label–value rows (label `textMuted` left, value right,
copy icon where useful) → Timeline for status → related items → secondary/destructive
actions at the very end ("Report a problem").

### 3.4 Form (single step)
TopBar `standard` → `h2` question as title ("What's your **phone number**?") +
one-line reason → 1–5 fields (16 gap) → helper/legal text → pinned primary button
(disabled until valid, shows what is missing on tap). One topic per screen; long
forms become flows.

### 3.5 Flow step (transfer, checkout, application)
TopBar `modal` (close) + StepProgress → `h2` title with bold keyword → the single
input for this step (recipient picker / AmountField / option cards / RulerSlider) →
live summary of consequences (fee, total, arrival time) → pinned primary button with
trailing arrow. Typical transfer: Recipient → Amount → Review → Auth → Success.

### 3.6 Review / confirm
Title "Review and **confirm**" → summary Card (from, to, amount large, fee, total,
when) with "Edit" links per row → notes/toggles ("Save as beneficiary") →
SlideToConfirm or button with the exact amount → biometric/PIN sheet.

### 3.7 Success / result
SuccessScreen (see components). Failure variant: same layout, warning motif, what
happened + money status ("You have not been charged") + "Try again" + "Get help".
Pending variant: Timeline showing what happens next and when.

### 3.8 Auth (welcome, sign in, OTP, PIN, biometric)
- Welcome: full-bleed brand motif or photo with scrim, logo, `display` headline in
  2–3 lines ("Easy, stylish / and **smart**"), primary "Create account", secondary
  "Log in".
- Sign in: one field per screen (phone/email → OTP/PIN), biometric prompt offered
  after first success. Returning users see "Welcome back, **Amina**" + avatar + PIN
  dots/biometric immediately.
- OTP: OTPField, auto-read, resend timer, "Change number" link.
- Errors are specific and forgiving; lockouts explain the wait and offer recovery.

### 3.9 Onboarding / first run
Max 3 value screens (media-card or motif illustration, `display` headline, one
sentence, PageIndicator, "Skip" ghost top-right, "Next" at the bottom) — or skip them
and let the user in. Ask permissions in context, one at a time, with a pre-permission
screen explaining the benefit. Account setup uses the Flow step blueprint with a
progress Timeline ("3 steps left"). Device pairing: one step per screen, live
visual of the device state, a clear cue at every step.

### 3.10 Settings / profile
Header: avatar 80 with edit badge, name (`h3`), secondary line, optional tier/progress.
Then grouped ListRow cards with overline labels: ACCOUNT · SECURITY (biometric
switch, PIN, devices) · PREFERENCES (language, theme: System/Light/Dark, notifications)
· SUPPORT · LEGAL. "Log out" as the last row in `danger`; app version in `caption`
beneath.

### 3.11 Search
SearchField focused with keyboard up → recent searches (chips) + suggested
shortcuts → as-you-type results grouped by type (Actions, People, Transactions,
Help) → EmptyState with suggestions.

## 4. Flow patterns

- **Ask one thing at a time.** One decision per step keeps the keyboard, the
  button and the user's attention aligned.
- **Smart defaults.** Preselect the most likely option (last recipient, main
  account, usual amount chips).
- **Show consequences live.** Fees, totals, instalments, arrival time update as the
  user changes the amount or option.
- **Save progress.** Leaving a long flow keeps a draft and offers "Continue where
  you left off" on Home.
- **Authenticate late.** Ask for PIN/biometric at confirmation, not at the start.
- **Always close the loop.** Every flow ends with a result screen and a receipt or
  next step.
- **Voice / camera as first-class inputs** where they are faster than typing
  (scan to pay, speak a query): give them a prominent button, live feedback
  (waveform, scan progress) and a typed fallback.

## 5. Responsive and platform notes

- Small phones (≤ 360 wide): side padding stays 20, `display`/`numeralXL` drop one
  step, 4-up grids stay 4-up with smaller labels, never horizontal overflow.
- Large phones: more content, not larger content. Keep primary actions low.
- Tablets / foldables: two-pane (list + detail) or centred 600 column.
- Landscape: lock to portrait unless media, maps or charts benefit.
- iOS: honour swipe-back, Dynamic Island / notch safe areas, large-title collapse
  feel. Android: honour system back (predictive back), edge-to-edge with gesture-nav
  insets, and don't place swipe targets on the screen edges.
- Keep the visual design identical across platforms (brand first); keep *behaviours*
  native (scroll physics, back, pickers, share, haptics).
