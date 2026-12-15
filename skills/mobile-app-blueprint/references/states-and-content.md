# States, content, accessibility, localisation

## Contents
1. The state matrix
2. UX writing
3. Accessibility
4. Localisation and formatting
5. Trust, privacy and security cues
6. Performance budget

---

## 1. The state matrix

Design and build each of these for every screen that loads or changes data.

| State | What to show | Component |
|---|---|---|
| **First load** | Layout-shaped placeholders after 200ms | Skeleton |
| **Loaded** | Content | – |
| **Refreshing** | Old content stays, small indicator | PullToRefresh |
| **Empty (first use)** | What will live here + how to start | EmptyState + primary action |
| **Empty (no results)** | "No matches for 'x'" + clear filters | EmptyState |
| **Partial** | What loaded, inline retry for what didn't | InlineMessage / small card |
| **Error** | Plain cause + recovery | ErrorState |
| **Offline** | Cached content + banner; disable actions that need network, with reason | Banner `offline` |
| **Submitting** | Button shows spinner, form locked | Button `loading` |
| **Success** | Confirmation proportional to the action | Toast (small) / SuccessScreen (big) |
| **Permission denied** | Why it helps + "Open settings" | EmptyState |
| **Restricted / locked** | What is needed to unlock (verify identity, upgrade) | Banner or sheet |
| **Session expired** | Re-auth sheet that returns to the same place | BottomSheet |

Interactive element states: default · pressed · focused · selected · disabled ·
loading · error. Disabled controls should say why when tapped (toast or inline
text), not sit there silently.

Confirmation weight: reversible action → do it + toast with Undo. Costly or
irreversible → review step + deliberate confirm. Never ask "Are you sure?" for
things that can be undone.

## 2. UX writing

Voice: plain, warm, direct. Write the way a helpful person at the counter talks.

| Do | Don't |
|---|---|
| Send money | Initiate funds transfer |
| We couldn't reach the server. Check your connection and try again. | Error 503: Service unavailable |
| You don't have enough in this account. Available: TZS 12,400 | Insufficient funds |
| Hi Amina, how can we help? | Welcome to the support module |
| Done | OK / Submit |
| Your card is frozen. Unfreeze it any time. | Card status: BLOCKED |

Rules:
- **Sentence case** everywhere (buttons, titles, tabs). Uppercase only for overline
  micro-labels.
- Buttons: verb first, say what happens ("Add card", "Pay TZS 20,000"). Never "Yes"/"No" —
  use the actions ("Delete", "Keep").
- Titles: the user's goal, one bold keyword. Questions work well in flows
  ("How much do you want to **send**?").
- Errors: what happened → why (if known) → what to do. No blame ("That code didn't
  match" not "You entered a wrong code"). No jargon, no codes in the main line.
- Empty states: one line of promise + one action ("No goals yet. Start saving for
  something that matters.").
- Numbers: digits, not words. Dates: relative when recent ("Today, 14:20",
  "Yesterday"), absolute after a week.
- Helper text explains *why* you ask ("We'll text a code to confirm it's you").
- Length: titles ≤ 6 words, body ≤ 2 short sentences, button ≤ 3 words.
- Celebrate real achievements (goal reached, first transfer), not routine taps.
- Keep a glossary per app: one word per concept (don't alternate "top up",
  "deposit", "add money").

## 3. Accessibility

Treat these as build requirements, not polish.

- **Contrast:** text 4.5:1 (3:1 for ≥ 24 or bold ≥ 19, and for icons/controls).
- **Targets:** 48×48 minimum, 8 apart.
- **Text scaling:** layouts hold to 130% (ideally 200%): text wraps, rows grow,
  nothing clips; use min-heights, not fixed heights.
- **Screen readers:** every control has a role, a label and a state; group a ListRow
  into one focus stop that reads "Netflix, minus 15,000 shillings, yesterday";
  logical focus order; headings marked; announce async results ("Transfer sent").
- **Amounts** read as numbers with currency, masked values read "hidden".
- **Don't rely on color:** pair with icon/text/shape (trend arrows, error icons).
- **Motion:** honour reduce-motion — replace movement with fades, stop auto-play and
  parallax, keep durations ≤ 200ms.
- **Gestures:** every swipe, drag or long-press has a tap alternative
  (SlideToConfirm → confirm dialog for assistive tech).
- **Time limits:** OTP and session timers can be extended; warn before expiry.
- **Forms:** visible labels, errors tied to the field and announced, keyboard type
  and autofill set.
- **Haptics and sound** are supplements, never the only feedback.

## 4. Localisation and formatting

- All strings in resource files from the first commit; no concatenated sentences
  (use placeholders and plural rules).
- Allow for 40% text expansion; never fix widths around text.
- **Currency:** locale-aware formatting; show the ISO code or local symbol
  consistently ("TZS 20,000" or "20,000 TSh" — pick per market); 0 decimals for
  currencies that don't use them day-to-day; tabular figures.
- **Dates/time:** locale formats, 24h vs 12h by locale, user's time zone.
- **Phone numbers:** country picker with flag + code, formatted as typed.
- **Names:** one "Full name" field unless legal needs require splitting; support
  long and single-word names.
- **RTL:** mirror layout and directional icons; keep numbers left-to-right.
- **Local soul:** imagery, example names, places, payment methods (mobile money,
  local banks, USSD habits) and languages (e.g. Swahili + English with an in-app
  language switch) that match the market.
- **Low connectivity:** cache the last good state, queue actions where safe, keep
  payloads small, compress images, show what is saved vs. live.
- **Low-end devices:** avoid heavy blur and large Lottie files on devices below
  3GB RAM — fall back to solid surfaces.

## 5. Trust, privacy and security cues

- Show security where it matters, quietly: lock icon on payment steps, masked card
  numbers, "Only you can see this".
- Biometric / PIN for app open (optional), reveal of sensitive data, and every
  money movement.
- Hide sensitive content in the app switcher; auto-lock after inactivity; mask
  balances with one tap.
- Be transparent about fees, rates and timing *before* confirmation.
- Receipts for every transaction, shareable, with a reference number.
- Permissions asked in context with a reason; the app still works if declined.
- Easy route to a human: help entry on every error and result screen.
- Destructive account actions (close account, delete data) are available, clear,
  and reversible for a period where possible.

## 6. Performance budget

Perceived speed is part of the design.

- Cold start to interactive home ≤ 2s on a mid-range device; show the cached home
  immediately and refresh.
- Tap feedback ≤ 100ms; screen transition starts ≤ 150ms.
- 60fps scrolling; lists virtualised; images sized to their display size.
- Optimistic UI for reversible actions (favourite, toggle, categorise).
- Skeletons for anything over 300ms; progress with real percentage for anything
  over 5s (uploads, scans).
