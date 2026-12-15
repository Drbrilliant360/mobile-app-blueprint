# Motion and haptics

Motion has three jobs: show where something came from, confirm that a tap
registered, and give the app its character. If an animation does none of these,
remove it.

## Tokens

| Duration | ms | Use |
|---|---|---|
| `instant` | 100 | Press feedback, toggles, color changes |
| `fast` | 160 | Small elements entering/leaving: chips, checkmarks, tooltips |
| `base` | 240 | Default: fades, expand/collapse, tab content, sheet dismiss |
| `slow` | 360 | Screen pushes, sheet/dialog open, card expand |
| `hero` | 520 | Number count-up, progress ring fill, success animation, signature transition |

| Easing | Curve | Use |
|---|---|---|
| `standard` | cubic-bezier(0.2, 0, 0, 1) | Things moving on screen |
| `enter` | cubic-bezier(0, 0, 0, 1) | Things arriving (decelerate) |
| `exit` | cubic-bezier(0.3, 0, 1, 1) | Things leaving (accelerate), 20% shorter than enter |
| `spring` | damping 18, stiffness 220, mass 1 | Draggables, thumb of segmented control, press release, tab icon pop |
| `springSoft` | damping 22, stiffness 140 | Sheets, cards settling |

Exits are faster than entrances. Nothing in the UI takes longer than 600ms.

## Standard behaviours

| Element | Motion |
|---|---|
| Press (buttons, cards, rows) | Scale to 0.98 over `instant`, spring back; light haptic on primary buttons |
| Push navigation | New screen slides in from the trailing edge with a slight fade of the old (`slow`, `standard`); platform default is fine |
| Modal flow | Rises from the bottom (`slow`, `enter`); previous screen scales to 0.96 and dims |
| Bottom sheet | Slides up with `springSoft`; scrim fades `base`; follows the finger on drag |
| Dialog | Fade + scale 0.94 → 1 (`base`) |
| Toast | Slides up 16 + fade (`base`); exits by fade |
| List first load | Items fade + rise 12, staggered 30ms, max 8 items animated |
| Tab switch | Cross-fade content (`fast`); active icon pops with `spring` |
| Segmented control | Thumb slides with `spring`; labels cross-fade color |
| Accordion | Height + fade (`base`); chevron rotates |
| Skeleton → content | Cross-fade (`base`) |
| Number change | Count-up on first load (`hero`); digit roll on updates (`base`) |
| Progress ring / bar / chart | Draws from zero on appear (`hero`, `enter`) |
| Checkbox / success check | Stroke draws (`fast`), slight overshoot |
| Error on field | One horizontal shake (3 cycles, 6px, 240ms) + error haptic |
| Hero image → detail | Shared-element transition (`slow`) when the same image/card appears on both screens |
| Large-title top bar | Title scales/moves into the bar tied to scroll position (not timed) |
| FAB / floating pill | Hides on scroll down, returns on scroll up (`base`) |
| Card stack (payment cards) | Fan out on tap with `spring`, 3–6° rotation per card |
| Pull to refresh | Indicator tied to pull distance; haptic at threshold |

## The signature transition

Each app gets one distinctive motion moment tied to its motif — used on app open,
success and at most one hero interaction. Examples in the spirit of the reference
work: the logo line drawing itself behind the header; a colored wave that reacts
to voice; a balance ring that fills as the amount counts up; cards that tilt with
the gyroscope. Build it once as a reusable component; keep it under 1.2s and
skippable by any tap.

## Haptics

| Token | Platform call (iOS / Android) | Use |
|---|---|---|
| `selection` | selectionChanged / `CLOCK_TICK` | Picker ticks, ruler slider steps, tab change, segmented change |
| `light` | impact light / `KEYBOARD_TAP` | Primary button press, toggle, pull-to-refresh threshold |
| `medium` | impact medium / `CONTEXT_CLICK` | Slide-to-confirm reaching the end, long-press menu, drag pick-up |
| `success` | notification success / `CONFIRM` | Payment sent, scan captured, goal reached |
| `warning` | notification warning | Approaching a limit, risky choice |
| `error` | notification error / `REJECT` | Validation failure, declined action |

Use haptics for moments, not for every tap; never during scrolling; respect the
system haptics setting.

## Sound

Off by default. If the brand uses sound (payment success chime), keep it under
600ms, respect silent mode, and offer a setting.

## Reduce motion

When the OS "reduce motion" setting is on: replace slides/scales with fades
(≤ 200ms), disable parallax, auto-play, count-ups and the signature transition
(show its end state), keep haptics.

## Loading choreography

1. 0–200ms: nothing (avoid flashes).
2. 200ms+: skeleton in the final layout.
3. Content arrives: cross-fade, then stagger in secondary items.
4. Over 5s: add a line of text explaining the wait; over 10s: offer cancel/retry.
