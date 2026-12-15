---
name: mobile-app-blueprint
description: A complete blueprint for designing and building any mobile app, in any category (finance, commerce, health, delivery, social, education, productivity, IoT) — design tokens, every component with its attributes and states, the icon system, screen layouts, navigation, motion, UX writing and accessibility, with Flutter and React Native (Expo) recipes. Distilled from the work of UXDA (financial UX), Ron Design Lab (mobile concepts) and Lué Studio (craft). Use this skill whenever the task touches a mobile app in any way — starting a new app, adding or restyling a screen, building a component (button, input, card, bottom sheet, tab bar, list row, chart...), choosing colors, fonts, spacing or icons, theming, dark mode, onboarding, dashboards, payment or transfer flows, reviewing or polishing mobile UI, or "make this look premium" — even if the user never names the blueprint. Applies to Flutter, React Native, Expo, SwiftUI, Jetpack Compose and mobile mockups in HTML or Figma.
---

# Mobile App Blueprint

One design system, many apps. Every app built with this blueprint shares the same
structure, component set and quality bar, and gets its **own identity** on top (brand
color, typeface, one signature motif). That split is the whole idea: structure is
reused so quality is repeatable; identity is unique so the app is not "one more
fintech template".

The three studios this is distilled from each contribute one thing:

| Source | What we take | In one line |
|---|---|---|
| **UXDA** (banking / fintech) | Strategy and structure | Start from the user's emotion and the product's value, give each product a distinct digital brand identity, and disclose complexity progressively. |
| **Ron Design Lab** (mobile concepts) | Visual language and ergonomics | Rewrite the workflow for one thumb, standing up, in a hurry: dark canvas, one vivid accent, big soft cards, oversized type, actions within thumb reach. |
| **Lué Studio** (craft) | The finish | Start from first principles, no templates, sweat the details; restraint in type and color, motion and material as identity. |

`references/principles.md` has what was actually observed in their work and why each
technique is in the blueprint. Read it when making a judgment call the rules below do
not cover.

## How to use this skill

Follow this order. Skipping step 1 is the most common way to end up with a generic app.

1. **Frame the product** (2 minutes, even for a single screen). Write down:
   who uses it and in what moment (standing in a queue? at a desk?), the one job of
   the screen, and the feeling it should leave (calm, in control, rewarded...).
   If the app has no identity yet, define one — see "Identity" below.
2. **Get tokens.** If the project has no token file yet, generate one:
   ```bash
   python3 <skill>/scripts/make_theme.py --name "AppName" --brand "#19C2A0" --out ./design
   ```
   This writes `tokens.json`, `tokens.ts`, `app_tokens.dart` and `preview.html`
   (light and dark, contrast-checked). If the project already has tokens, use them and
   only fill gaps. Never hard-code a color, size, radius or duration in a screen —
   everything comes from tokens, which is what makes re-theming an app a one-file change.
3. **Pick the screen blueprint** from `references/screens-and-navigation.md`
   (home/dashboard, list, detail, form, flow step, confirmation, auth, onboarding,
   settings, search, empty). Start from its anatomy rather than a blank screen.
4. **Compose from the component catalogue** in `references/components.md`. Every
   component lists its anatomy, sizes, variants and required states. If a needed
   component is not in the catalogue, build it from the same tokens and the same state
   list, then say so in your summary.
5. **Icons** come from one family only — rules in `references/icons.md`.
6. **Wire every state**: loading, empty, error, offline, success, disabled, pressed —
   `references/states-and-content.md`. A screen with only the happy path is unfinished.
7. **Add motion and haptics** from `references/motion.md`. Motion explains what
   changed; it is not decoration.
8. **Implement with the stack recipe**: `references/flutter.md` or
   `references/react-native.md`. For SwiftUI / Compose / HTML mockups, apply the same
   tokens and component specs directly.
9. **Run the ship checklist** at the bottom of this file and report the result.

Read only the reference files the task needs. A single component needs
`components.md` + the stack file; a new app needs all of them.

## The non-negotiables

These are the rules that make the output recognisably "ours". Each has a reason;
if a case truly breaks the reason, break the rule and say why.

**Layout**
- Screen side padding is 20 (24 on screens ≥ 412dp wide). All spacing is on the
  4-point scale: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64. Uneven spacing is the first
  thing that makes an app look amateur.
- One primary action per screen, in the bottom third where the thumb rests. Primary
  buttons are full-width, 56 high, pinned above the safe area in flows.
- Touch targets are at least 48×48, with 8 between adjacent targets, even when the
  visible glyph is 20.
- Group related content in cards; never leave data floating on the canvas. Related
  data that lives in separate ungrouped blocks forces users to hold the relationships
  in their head (Ron Design Lab measured this as their biggest engagement fix).
- Respect safe areas, the keyboard (inputs and the primary button must stay visible
  when it opens), and both small (360×640) and large (430×932) phones.

**Shape and surface**
- Big, soft corners: cards 24, sheets 32 on top corners, inputs and buttons 16,
  chips and segmented controls fully pill. Sharp corners read as legacy software;
  soft shapes read as approachable (UXDA's deliberate differentiator for BKT).
- Depth comes from surface tone steps (`bg` → `surface` → `surfaceRaised`), hairline
  borders and blur — not heavy drop shadows. In dark mode use no shadows at all.
- Dark is a first-class theme, designed on its own, never an inverted light theme.
  Both themes ship from day one.

**Color**
- 90% neutrals, one brand color, used for the single most important thing on each
  screen (primary action, active tab, key number trend). A second accent is allowed
  only for data visualisation.
- Semantic colors (success, warning, danger, info) are never used as decoration and
  never as the only signal — pair with an icon or text.
- Text contrast: 4.5:1 for body, 3:1 for large text and icons. `make_theme.py`
  checks this; do not bypass it.

**Type**
- One family, two weights do most of the work: Regular (400) for almost everything,
  SemiBold (600) for emphasis. Headlines are large and light with **one bold keyword**
  ("Your **Challenges**", "Scan **right foot**") — this is the signature headline style.
- Numbers that matter (balances, totals, scores) are the biggest thing on the screen,
  use tabular figures, and de-emphasise decimals and currency (smaller and muted:
  `950`<sub>`.00 AED`</sub>).
- Section micro-labels are 11–12, uppercase, +8% tracking, muted (`SHARES`,
  `RECENT NEWS`, `FOR YOU`).
- Body never below 14; captions never below 12. Support the OS text-size setting up
  to 130% without clipping.

**Content**
- Plain, warm, human language. "Send money", not "Initiate funds transfer".
  Speak to the user by name where it is natural ("Hi, Zayed. How can we help?").
- Progressive disclosure: show the 3–5 things needed now; the rest is one tap away.
  If a control does not serve the current task, it is not on the current screen.
- Money, dates and names are localised (currency position, thousands separators,
  right-to-left if the language needs it). Design with real, local content —
  local names, places and imagery — never lorem ipsum.

**Behaviour**
- Every tap gets feedback within 100 ms (pressed state + haptic where appropriate).
- Never block the whole screen with a spinner when a skeleton or optimistic update
  will do.
- Destructive or irreversible actions (pay, delete, transfer) use a deliberate
  gesture or a review step: slide-to-confirm, or a summary sheet with the exact
  amount on the button ("Pay TZS 20,000").
- Sensitive values can be hidden with one tap (the eye toggle on balances) and are
  hidden in the app switcher.

## Identity — what changes per app

Decide these five things once per app and record them in `design/identity.md`.
This is UXDA's "digital brand identity" idea made small enough to do in ten minutes.

1. **Brand color** — one hue. Fed to `make_theme.py`.
2. **Default theme** — dark-first (bold, premium, focus; most of the reference work)
   or light-first (friendly, everyday, daylight use). Both still ship.
3. **Typeface** — one geometric or neo-grotesque sans with tabular figures. Good free
   choices: Inter, Manrope, Plus Jakarta Sans, Outfit, Sora, DM Sans. Optional: a
   display serif for marketing/onboarding headlines only.
4. **Signature motif** — exactly one recurring graphic device that makes the app
   recognisable with the logo covered: a line drawn from the logo shape running
   behind headers (Liv X), a warm gradient glow rising from the top of the screen
   (NMB), a wave/line-art data shape (Ron's voice assistant), tilted stacked cards,
   a mascot. Use it on the home header, onboarding, empty states and success
   screens — nowhere else.
5. **Voice** — three adjectives (e.g. "calm, direct, encouraging") and one example
   each of a button label, an error and a success message.

## Any kind of app

The reference work leans on finance, but the blueprint is category-neutral. Every
app has one key number or object, a few frequent actions and a feed of recent
things — map them onto the same structure:

| Blueprint part | Finance | Commerce / delivery | Health / fitness | Education | Social / content | IoT / device |
|---|---|---|---|---|---|---|
| Hero (BalanceHero) | Balance | Active order + ETA | Today's score / steps | Course progress | Featured post / story | Device status |
| QuickActions | Send, Top up, Bills | Reorder, Track, Scan | Log, Start workout | Continue, Practice | Post, Go live | Power, Mode, Schedule |
| Centre tab action | Transfer | Cart / Scan | Log / Record | Learn | Create | Control |
| Insight card | Safe to spend | Savings, offers | Trend vs last week | Streak | Reach | Usage, battery |
| Recent list | Transactions | Orders | Activities | Lessons | Notifications | Events |
| Review + confirm | Pay | Checkout | Book session | Enrol | Publish | Apply settings |

Rename components to fit the domain in copy, never in code (`BalanceHero` stays the
hero component even when it shows steps or an order).

## Component quick map

Full specs in `references/components.md`. Use these names in code so every app
shares vocabulary.

| Group | Components |
|---|---|
| Actions | Button (primary, secondary, ghost, destructive), IconButton, FAB / paired floating pill, SlideToConfirm, Link |
| Selection | Chip (filter, choice, input), SegmentedControl, Checkbox, Radio, Switch, Stepper, Slider / RulerSlider |
| Input | TextField, AmountField, SearchField, OTPField, PasswordField, Select / Picker, DatePicker, TextArea |
| Containers | Card (plain, tinted, hero, media), ListRow, Section, Divider, Accordion |
| Navigation | TabBar (with optional raised centre action), TopBar, Tabs, BackButton, Stepper/Progress dots, Drawer (avoid) |
| Overlays | BottomSheet, Dialog, Toast / Snackbar, Tooltip / Coachmark, ActionSheet, Popover menu |
| Data display | BalanceHero, StatTile, Trend badge, ProgressRing, ProgressBar, Chart (line, bar, donut), Avatar / AvatarStack, Badge, Tag, Timeline, StoryRing |
| Feedback | Skeleton, Spinner, EmptyState, ErrorState, Banner, InlineMessage, SuccessScreen, PullToRefresh |
| Media | Image (with scrim), Carousel / pager, PaymentCard visual, QR / scanner frame, Map snippet |

## Ship checklist

Before calling a screen done, check and report each line as pass / fail / n.a.:

1. Only tokens used — no raw hex, px, or ms values in screen code.
2. Light and dark both look intentional.
3. One clear primary action in the thumb zone; all targets ≥ 48.
4. Loading, empty, error and offline states exist.
5. Text scales to 130% without clipping; contrast passes.
6. Every interactive element has a pressed state and an accessibility label.
7. Keyboard does not cover the focused input or the primary button.
8. Numbers, currency and dates are formatted for the locale.
9. Motion uses token durations and respects "reduce motion".
10. The signature motif and brand color appear, and appear sparingly.
11. Real content, real names, no placeholder text.
12. Tested at 360×640 and 430×932.

## Reference files

- `references/principles.md` — what the three studios do and why it is in the blueprint
- `references/foundations.md` — color roles, type scale, spacing, radius, elevation, sizes
- `references/components.md` — every component: anatomy, attributes, variants, states
- `references/icons.md` — icon family, sizes, containers, the standard icon vocabulary
- `references/screens-and-navigation.md` — screen blueprints, navigation model, flows
- `references/states-and-content.md` — states, UX writing, accessibility, localisation
- `references/motion.md` — durations, easing, transitions, haptics, micro-interactions
- `references/flutter.md` — Flutter project structure, theme wiring, component recipes
- `references/react-native.md` — React Native / Expo structure, theme wiring, recipes
- `scripts/make_theme.py` — brand color → full token set + code + visual preview
