# Components — anatomy, attributes, variants, states

Every component below is specified the same way so nothing is forgotten:
**Anatomy** (parts) · **Attributes** (the props it exposes) · **Variants / sizes** ·
**States** · **Rules**. Token names refer to `foundations.md`.

Every interactive component supports these states unless stated otherwise:
`default`, `pressed`, `focused` (2px `focus` ring, 2px offset), `disabled`
(40% opacity), and exposes `accessibilityLabel`, `testID`, and a `haptic` flag.

## Contents
1. Actions — Button, IconButton, FAB / FloatingPill, SlideToConfirm, Link
2. Selection — Chip, SegmentedControl, Checkbox, Radio, Switch, Stepper, Slider, RulerSlider
3. Input — TextField, AmountField, SearchField, OTPField, PasswordField, Select, DatePicker, TextArea
4. Containers — Card, ListRow, Section, Divider, Accordion, Tile
5. Navigation — TopBar, TabBar, Tabs, PageIndicator, StepProgress
6. Overlays — BottomSheet, Dialog, Toast, ActionSheet, Menu, Tooltip / Coachmark
7. Data display — BalanceHero, QuickActions, StatTile, TrendBadge, ProgressRing, ProgressBar, Chart, Avatar, AvatarStack, Badge, Tag, Timeline, StoryRing, PaymentCard
8. Feedback — Skeleton, Spinner, EmptyState, ErrorState, Banner, InlineMessage, SuccessScreen, PullToRefresh
9. Media — Image, Carousel, ScannerFrame, MapSnippet

---

## 1. Actions

### Button
- **Anatomy:** container · label · optional leading icon · optional trailing icon · spinner (loading).
- **Attributes:** `variant`, `size`, `label`, `leadingIcon`, `trailingIcon`, `loading`, `disabled`, `fullWidth`, `onPress`.
- **Variants:**
  | Variant | Fill | Text | Border | Use |
  |---|---|---|---|---|
  | `primary` | `brand` | `onBrand` | – | The one main action |
  | `secondary` | `surfaceRaised` | `text` | `border` | Alternative action |
  | `outline` | transparent | `text` | `borderStrong` | Low-emphasis, on cards |
  | `ghost` | transparent | `brand` (light) / `text` | – | Tertiary, "Skip", "More details" |
  | `destructive` | `danger` | white | – | Delete, remove, block |
  | `inverse` | `text` | `bg` | – | Black/white CTA on tinted or photo backgrounds |
- **Sizes:** `lg` 56 high / `title` text / radius `rMd` / padding 24 — default for screen CTAs; `md` 48 / `label`; `sm` 40 / `label` / padding 16 — inside cards and rows.
- **States:** pressed = scale 0.98 + `brandPressed` (or 8% overlay); loading = label replaced by spinner, width frozen, not pressable; disabled.
- **Rules:** Label is a verb + object, sentence case, max 3 words ("Send money"). For payments include the amount ("Pay TZS 20,000"). One primary per screen. Two buttons side by side: secondary left, primary right; stacked: primary on top. A trailing arrow icon marks "continue to next step".

### IconButton
- **Anatomy:** circular (or squircle `rMd`) container · icon 24.
- **Attributes:** `icon`, `variant` (`plain`, `tonal` = `surfaceRaised` fill, `outline` = `borderStrong`, `brand`, `glass`), `size` (40/48/56), `badge`, `accessibilityLabel` (required).
- **Rules:** Top-bar actions and back buttons are `tonal` or `outline` circles (the reference apps never use bare glyphs on the canvas). Use `glass` over imagery.

### FAB and FloatingPill
- **FAB:** 56 circle, `brand` or `inverse`, icon 24, elevation `e2`, bottom-right 20 from edges, above the tab bar. One per screen. Hide on scroll down, show on scroll up.
- **FloatingPill:** a pill container (`glass` or `surfaceRaised`, height 64, radius `rPill`, padding 4) holding 2–3 circular actions (e.g. ＋ and mic; prev and next). The primary one is filled (`inverse` or `brand`), others `tonal`. Centred, 16 above the safe area. Use for single-purpose tools instead of a tab bar.

### SlideToConfirm
- **Anatomy:** track (56 high, `rPill`, `brand` or `surfaceRaised`) · thumb (48 circle with arrow icon) · label centred ("Slide to confirm") · success check.
- **Attributes:** `label`, `onConfirm`, `loading`, `disabled`, `resetOnFail`.
- **States:** dragging (label fades with progress), threshold at 85% → snaps to end, haptic success, thumb turns into spinner then check; released early → springs back.
- **Rules:** Only for money movement or irreversible actions. Must have an accessible alternative: activating it with a screen reader or switch triggers a confirm dialog.

### Link
Inline text in `brand` (light theme: darkened to meet 4.5:1), `label` weight 500, no underline except inside paragraphs. Touch area padded to 48 high.

## 2. Selection

### Chip
- **Anatomy:** pill container · optional leading icon/avatar · label · optional count badge · optional trailing ✕.
- **Attributes:** `kind` (`filter` multi-select, `choice` single-select, `input` removable, `action`), `selected`, `count`, `icon`, `onPress`, `onRemove`.
- **Style:** height 36, padding 16 (12 with icon), `label` text. Unselected: transparent + `borderStrong`, `textMuted`. Selected: `brand` fill + `onBrand` (strong) **or** `brandSoft` + `onBrandSoft` (quiet) — pick one style per app.
- **Rules:** Filter rows scroll horizontally, first chip "All", the row bleeds to the screen edge (content inset 20). Choice grids (e.g. tenure: 7 / 14 / 21 / 28 days) wrap in 3 columns with 8 gaps.

### SegmentedControl
- **Anatomy:** track (`surfaceSunken`, `rPill`, padding 4, height 44) · 2–4 equal segments · sliding thumb (`brand` or `surfaceRaised`).
- **Attributes:** `segments[]`, `value`, `onChange`.
- **Rules:** Thumb slides with spring; labels never truncate — if they don't fit, use Tabs. Switches the view in place (Overview / Services / Details).

### Checkbox · Radio · Switch
- **Checkbox:** 24, radius `rXs`, 1.5 `borderStrong`; checked = `brand` fill + check in `onBrand` (draws in 160ms). `indeterminate` supported.
- **Radio:** 24 circle; selected = 1.5 `brand` ring + 12 dot. For 2–5 rich options prefer **selectable cards** (whole card is the radio, selected card gets `brand` 1.5 border + check badge).
- **Switch:** 52×32 track, 28 thumb; off = `surfaceSunken` + `borderStrong`, on = `brand`. Takes effect immediately — never needs a Save button. Label on the left, switch on the right of a ListRow.
- All three: the whole row is the touch target.

### Stepper (quantity)
- **Anatomy:** − button · value (`numeralLg`) with optional unit caption beneath · + button. Buttons are 48 `tonal` squircles.
- **Attributes:** `value`, `min`, `max`, `step`, `unit`, `onChange`.
- **Rules:** Long-press auto-repeats; disable the button at the bound; value animates with a vertical roll.

### Slider and RulerSlider
- **Slider:** track 6 high (`surfaceSunken`), active part `brand`, thumb 28 circle `surface` with `e1` (grows to 32 when dragged), optional value bubble.
- **RulerSlider** (amounts, instalments, sizes): a row of tick marks (1 wide, 12 high; every 5th 20 high), a fixed centre indicator in `brand`, value shown large above, min/max captions at the ends. Haptic tick on each step.
- **Attributes:** `value`, `min`, `max`, `step`, `formatValue`, `onChange`, `onChangeEnd`.
- **Rules:** Always pair with a typed input for precise entry. Show derived values live beneath (monthly instalment, fee, total).

## 3. Input

### TextField
- **Anatomy:** label (above, `label`, `textMuted`) · container (56 high, `surface`, `rMd`, 1 `border`) · leading icon · text (`body`) · placeholder (`textSubtle`) · trailing icon / clear / unit · helper or error text (`caption`) · optional counter.
- **Attributes:** `label`, `value`, `placeholder`, `helper`, `error`, `leadingIcon`, `trailing`, `keyboardType`, `autoComplete`, `returnKey`, `maxLength`, `secure`, `disabled`, `readOnly`.
- **States:** default · focused (1.5 `brand` border) · filled · error (1.5 `danger` border, error text with icon replaces helper) · success (optional check) · disabled · read-only (no border, `surfaceSunken`).
- **Rules:** Label is always visible — never placeholder-only. Right keyboard for the data (numeric, email, phone). Validate on blur, not on every keystroke; clear the error as soon as the user edits. "Next" moves focus; the last field's return key submits. Autofill hints set for name, email, phone, OTP, address.

### AmountField
- **Anatomy:** currency code/symbol (muted) · amount in `numeralXL`, centred or left · secondary line (available balance, converted value) · optional quick-amount chips (10k, 20k, 50k) · custom numeric keypad (optional) or system number pad.
- **Rules:** Formats thousands as you type; limits decimals by currency; shows "Min"/"Max"/insufficient-balance inline in `danger` and disables the CTA. The amount stays visible above the keyboard.

### SearchField
56 high (48 in a top bar), `surfaceSunken`, `rPill` or `rMd`, leading search icon, placeholder says what can be found ("Search services, accounts, FAQs"), clear ✕ when filled, optional trailing filter/scan icon. Shows recent searches and suggestions when empty; results update as you type with 250ms debounce.

### OTPField
4–6 boxes, 48×56, `rMd`, gap 8, `numeralLg`; active box has `brand` border; auto-advances, supports paste and SMS autofill, auto-submits on last digit; error shakes the row once and clears. "Resend code in 0:30" timer beneath.

### PasswordField / PIN
TextField with show/hide eye; strength shown as 4 segments + plain-language rule list that ticks off. PIN: 4–6 dots + custom keypad with biometric key.

### Select / Picker
Looks like a TextField with a chevron-down; opens a **BottomSheet** list (searchable when > 8 options), selected row has a check. Never a native dropdown popover for more than 5 items. Country / currency pickers show flag + name + code.

### DatePicker
Field opens a sheet with a month calendar (range selection supported), quick presets as chips ("Today", "Last 7 days", "This month"). Birthdays use three wheels or typed fields, not a calendar.

### TextArea
Min 112 high, grows to 5 lines then scrolls, counter bottom-right.

## 4. Containers

### Card
- **Anatomy:** container (`surface`, `rLg`, padding 20) · optional header (title + action) · body · optional footer.
- **Attributes:** `variant`, `onPress`, `accentEdge`, `padding`, `selected`.
- **Variants:**
  - `plain` — default grouping.
  - `outlined` — transparent + `border`, for cards on `surface`.
  - `tinted` — `brandSoft` or a semantic soft color; for one highlighted item.
  - `brand` — `brand` fill, `onBrand` text; max one per screen (the highlighted reminder / CTA card).
  - `hero` — `rXl`, gradient or motif background, holds the BalanceHero.
  - `media` — full-bleed image with scrim and text on top, `rXl`.
  - `glass` — translucent with blur, only over imagery.
  - `accentEdge` — 3-wide colored bar on the leading edge to code a product type.
- **States:** pressable cards scale to 0.98 and show a chevron or arrow affordance.
- **Rules:** Don't nest more than one level (a card may contain a sunken well or small tiles). Horizontal card carousels show ~15% of the next card as a peek.

### ListRow
- **Anatomy:** leading (icon tile 40 / avatar 40 / logo) · title (`title`) · subtitle (`bodySm`, `textMuted`) · trailing (value + sub-value, chevron, switch, badge, or button).
- **Attributes:** `title`, `subtitle`, `leading`, `trailing`, `onPress`, `selected`, `destructive`, `swipeActions`.
- **Sizes:** 56 single line, 72 two-line; horizontal padding 16–20; leading→text 12.
- **Rules:** Rows live inside a Card group (`surface`, `rLg`) separated by inset dividers, or as separate 12-gap cards for rich rows. Trailing amounts right-align in tabular figures; positive amounts `success` with "+". Swipe actions always have a visible equivalent in the detail screen.

### Section
Overline label (or `h3` title) + optional "See all" link on the right, 12 gap, then content. 32 between sections.

### Divider
1 `border`; inset to align with row text (not full-bleed) inside groups.

### Accordion
Row with chevron that rotates 180°; content expands with height + fade (240ms). Used for FAQs and "More details".

### Tile (services grid)
Square-ish card (`surface`, `rLg`, padding 16): icon tile on top, 1–2 line label (`label`), optional "New" badge. Grids are 2-, 3- or 4-up with 12 gaps. In 4-up launchers the tile is just a 56 circle/squircle icon with a 2-line `caption` label.

## 5. Navigation

### TopBar
- **Anatomy:** leading (back / close / avatar) · title (centre, `title`) or large title below (`h1`) · up to 2 trailing IconButtons.
- **Variants:**
  - `home` — avatar left; search, hide-balance, notifications right; greeting beneath ("Hello, **Maria**").
  - `standard` — back + centred title.
  - `large` — back row, then `h1` title that collapses into the bar on scroll.
  - `modal` — title centred, close ✕ right (flows opened as sheets/modals close, they don't go back).
  - `transparent` — over hero imagery; becomes `glass` once content scrolls under it.
- **Rules:** Back is always top-left and always works (plus system back gesture). Max two trailing actions; overflow goes into a Menu.

### TabBar
- **Anatomy:** container (`surfaceRaised` or `glass`, top border or floating with `rXl`) · 3–5 items (icon 24 + `caption` label) · optional raised centre action (56 circle, lifted 12 above the bar).
- **Attributes:** `items[]`, `activeKey`, `centerAction`, `badges`.
- **States:** active = `brand` icon (filled variant) + `text` label; inactive = `textMuted` outline icon. Selection pops the icon (scale 0.9 → 1.0 spring) with a light haptic.
- **Rules:** Labels always shown. Tabs are destinations, never actions — except the single centre action (Transfer / Scan / Create). Tapping the active tab scrolls to top / pops to root. Hide during focused flows (transfer, checkout, onboarding). Never more than 5; never a hamburger drawer as primary navigation.

### Tabs (in-page)
Scrollable text tabs (`label`), active = `text` + 2-high `brand` underline pill (or use SegmentedControl for 2–4). Content swipes horizontally between tabs.

### PageIndicator
Dots 6, active is a 20×6 pill in `brand` (or `text`); for carousels, onboarding and story pagers. Story-style: thin segmented bars at the top that fill over time.

### StepProgress
For multi-step flows: "Step 2 of 4" caption + 4-high segmented bar under the top bar. Never show more than 6 steps; group smaller steps.

## 6. Overlays

### BottomSheet
- **Anatomy:** scrim · container (`surfaceRaised`, top radius `rXl`) · handle 36×4 · optional title row with close ✕ · content · optional pinned footer button.
- **Attributes:** `snapPoints` (content-height / 50% / 92%), `dismissible`, `title`, `footer`.
- **Rules:** The default overlay for choices, details, pickers and confirmations on mobile — prefer it to dialogs. Drag down or tap scrim to dismiss (unless a destructive/in-progress step). Content scrolls inside at full height. Keyboard pushes the sheet up. One sheet at a time; a second level pushes inside the same sheet.

### Dialog
Centred, width = screen − 48, `rLg`, padding 24: optional icon/illustration, title (`h3`), body (`body`, `textMuted`), 1–2 buttons (stacked full-width). Only for blocking decisions and critical errors.

### Toast / Snackbar
Floating pill-card (`inverse` fill: `text` background with `bg` text; `rMd`; padding 16), icon + one line + optional action ("Undo"). Appears above the tab bar / pinned button, auto-dismisses in 4s (stays if it has an action until 8s), swipe to dismiss. One at a time, queued. Errors that need action are never toasts.

### ActionSheet / Menu
ActionSheet = BottomSheet of ListRows (icon + label), destructive last in `danger`, cancel not needed (swipe/scrim). Menu (popover) = `surfaceRaised`, `rMd`, `e3`, anchored to an overflow button, max 6 items.

### Tooltip / Coachmark
Small `inverse` bubble with arrow, one sentence, dismiss on tap anywhere. Coachmarks for first-run only, max 3 in sequence, always skippable.

## 7. Data display

### BalanceHero
- **Anatomy:** label ("Total balance", `bodySm`, `textMuted`) with info icon · amount (`numeralXL`, decimals + currency small and `textSubtle`) · mask toggle (eye) · TrendBadge or secondary line · optional account switcher (pager dots) · sits in a `hero` Card or directly on the header gradient.
- **Attributes:** `amount`, `currency`, `masked`, `onToggleMask`, `trend`, `accounts[]`.
- **Rules:** Masked shows "••••••" at the same size. Amount counts up on first load (520ms) and cross-fades on refresh. Tapping opens account details.

### QuickActions
Row of 3–5 items: 56 circle (`surfaceRaised` or `outline`, icon 24) + `caption` label beneath (Top up · Send · Request · Bills · More). Equal spacing across the width; if more than 5, the row scrolls and the 5th peeks. The most important may be `brand`-filled.

### StatTile
Card (`rLg`, padding 16–20): overline label · value (`numeralLg`) · TrendBadge or caption · optional mini chart / ProgressRing on the right. Tiles sit 2-up.

### TrendBadge
Pill, height 24, padding 8: arrow-up-right / arrow-down-right icon 14 + signed value (`caption`, 600). `successSoft`/`onSuccessSoft` up, `dangerSoft`/`onDangerSoft` down, neutral `surfaceSunken`.

### ProgressRing / ProgressBar
Ring: 48–120 diameter, stroke 6–8, track `surfaceSunken`, progress `brand` with round caps, centre shows value or icon (check when complete). Bar: 6 high, `rPill`. Both animate from 0 on appear (520ms, emphasized easing). Goals show "saved of target" text alongside — the shape is never the only readout.

### Chart
- **Line/area:** 2 stroke, round joins, `brand`; area fill gradient brand 24% → 0%; no vertical gridlines, 3 horizontal hairlines max, axis labels `caption` `textSubtle`; scrub with finger shows a vertical marker + value bubble and haptic ticks; period SegmentedControl beneath (1D 1W 1M 1Y All).
- **Bar:** bar width 12–16, radius 6 top (full pill for small), selected bar `brand`, others `brandSoft`/`surfaceRaised`; negative bars below a zero line.
- **Donut:** stroke 16–20, 2 gap between segments, max 5 segments + "Other", centre shows total; legend as ListRows beneath with amount and %.
- **Rules:** Use `chart1…chart5` only. Always provide a text summary and accessible data ("Spending is 12% lower than last month"). Empty chart = flat dashed line + message.

### Avatar / AvatarStack
Circle; image, or initials on `brandSoft`; sizes 24–80; optional status dot or edit badge. Stack overlaps 30%, 2 `bg`-colored ring between, "+N" counter last.

### Badge / Tag
Badge: 8 dot or 18-high pill with count (`danger` fill, white, 99+ max) on icons and tabs. Tag: 24 high, `rXs`, `caption` 600, soft semantic fill ("New", "Pending", "Completed").

### Timeline
Vertical line (1, `border`) with 12 nodes; node states: done (`success` check), current (`brand` ring, pulsing), upcoming (`borderStrong` hollow). Title + caption per step. For order/transfer tracking and KYC progress.

### StoryRing
64 circle image with 2 gradient/brand ring (unseen) or `border` ring (seen), `caption` label beneath (max 2 lines). Opens a full-screen story pager with segmented progress bars.

### PaymentCard
Aspect 1.586:1, `rLg`, brand gradient or photo artwork, logo top-left, network logo bottom-right, masked number "•••• 5920" in tabular figures, holder name uppercase `caption` tracking +8%. Actions beneath as QuickActions (Show details · Copy number · Freeze). Multiple cards: horizontal pager with peek, or a tilted stack that fans out on tap. Revealing details requires authentication and auto-hides after 30s.

## 8. Feedback

### Skeleton
Shapes matching the final layout (same radius), `surfaceRaised`/`surfaceSunken`, shimmer sweep 1.2s. Show after 200ms delay; cross-fade to content. Use for all content loads.

### Spinner
24 (inline/button) or 40 (centre). Only for actions in progress (inside the pressed button) or when layout is unknown.

### EmptyState
Illustration or icon tile 72 (uses the signature motif) · title (`h3`) · one-sentence body (`body`, `textMuted`) · primary action button. Explains what will appear here and how to start. Centred in the available space, slightly above middle.

### ErrorState
Same layout as EmptyState: what happened in plain words · what the user can do · "Try again" button · optional secondary "Contact support". Never show raw error codes as the message (put the code in small `caption` for support).

### Banner
Full-width inline card at the top of content: icon + text + optional action + dismiss. Kinds: `info`, `success`, `warning`, `danger`, `offline` (neutral, "You're offline — showing saved data"), `nudge` (brandSoft, e.g. "Categorize this transaction").

### InlineMessage
Icon 16 + `caption` text in the semantic color beneath a field or inside a card.

### SuccessScreen
Full screen: animated check or motif illustration (plays once) · title ("Money **sent**") · key facts card (amount, recipient, reference, date) · primary "Done" · secondary "Share receipt" / "Send another". Success haptic on arrival.

### PullToRefresh
Custom indicator using the brand motif or a simple ring; light haptic at the trigger threshold; content stays visible while refreshing.

## 9. Media

### Image
Always has a fixed aspect ratio box (16:9, 4:3, 1:1, 3:4), radius per container, `surfaceSunken` placeholder with blurred low-res preview, fade-in 240ms, fallback icon on error. Text over images needs the gradient scrim.

### Carousel
Paged horizontally with snap, PageIndicator beneath, 12 gap, peek of the next item, optional auto-advance (pauses on touch, off with reduce-motion).

### ScannerFrame (QR, card, document, body scan)
Full-bleed camera, dark scrim with a rounded cut-out (`rLg`) and corner brackets in `brand`, one-line instruction at the top ("Move camera **closer**"), live progress (percentage or ring), torch and gallery IconButtons (`glass`), manual-entry fallback link. Haptic + check on capture.

### MapSnippet
Static map tile in a `rLg` card with a brand pin, title and "Open" — taps through to a full map; never an interactive map inside a scrolling list.
