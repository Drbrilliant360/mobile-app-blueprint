# Icons

## One family per app

Mixing icon families is the fastest way to look unfinished. Pick one and use only it.

| Family | Style | Flutter | React Native | Notes |
|---|---|---|---|---|
| **Phosphor** (default) | Line, 6 weights incl. fill and duotone | `phosphor_flutter` | `phosphor-react-native` | Regular for default, Fill for active tab, Duotone for feature tiles |
| **Lucide** | Line, adjustable stroke | `lucide_icons_flutter` | `lucide-react-native` | Clean and neutral; set stroke 1.5 |
| **Iconsax / Solar** | Line + bold pairs, friendlier | `iconsax_flutter` / `solar_icons` | `iconsax-react-native` | Rounder, closer to the fintech look in the reference apps |

Do not use the platform default sets (Material Icons, SF Symbols) as the main family
in a cross-platform app — they make the app look stock and differ between platforms.
They are fine for system affordances inside native pickers.

## Style rules

- **Outline, 1.5 stroke at 24**, round caps and joins. Scale stroke with size
  (16 → 1.25, 32 → 2) so weight looks constant.
- **Filled variant only to mean "selected"**: active tab, favourited heart, checked.
- Color: `text` for actionable, `textMuted` for decorative/secondary, `brand` for the
  active one, semantic colors only for status. Never multi-color UI icons.
- Optical alignment: icons sit on a 24 box with ~2 padding; nudge arrows/play
  triangles 1 toward their visual centre.
- Mirror directional icons (back, forward, send) in right-to-left languages; never
  mirror clocks, checkmarks or logos.

## Sizes

| Size | Use |
|---|---|
| 16 | Inline with caption text, trend badges, input helper icons |
| 20 | Buttons (`sm`/`md`), chips, list trailing chevrons |
| 24 | Default: top bar, tab bar, list leading, buttons (`lg`) |
| 32 | Feature tiles, empty-state tile, scanner controls |
| 48–72 | Illustration-level only (empty states) — prefer duotone or the motif |

Touch target stays 48 regardless of glyph size.

## Containers

Icons on the canvas usually sit in a container — this is a signature of the
reference work and gives a consistent tap target.

| Container | Spec | Use |
|---|---|---|
| `circle-tonal` | 48 circle, `surfaceRaised` | Top bar buttons, back, quick actions |
| `circle-outline` | 48 circle, 1 `borderStrong` | Back/close on plain canvas, secondary actions |
| `tile-soft` | 40 squircle `rSm`, `brandSoft` fill, icon `onBrandSoft` | List leading, service tiles, settings rows |
| `tile-brand` | 48–56 squircle `rMd`, `brand` gradient, icon `onBrand` | Feature launcher tiles (one style per app) |
| `glass` | 48 circle, `glass` + blur | Over photos, camera, maps |
| `logo` | 40 squircle `rSm`, white or black fill | Third-party brand marks (merchants, stocks, banks) |

Category coding (transactions, budgets): keep the icon line style, vary only the
soft container hue from `chart1…chart5`.

## Standard vocabulary

Use the same glyph for the same meaning in every app. Names are Phosphor's; pick
the nearest equivalent in other families.

| Meaning | Icon | | Meaning | Icon |
|---|---|---|---|---|
| Home | `house` | | Search | `magnifying-glass` |
| Back | `caret-left` (or `arrow-left`) | | Close | `x` |
| Forward / continue | `arrow-right` | | More | `dots-three` |
| Menu / apps | `squares-four` | | Filter | `sliders-horizontal` |
| Notifications | `bell` | | Settings | `gear-six` |
| Profile | `user` | | Help / support | `chat-circle` / `headset` |
| Add | `plus` | | Edit | `pencil-simple` |
| Delete | `trash` | | Share | `share-network` / `export` |
| Copy | `copy` | | Download | `download-simple` |
| Show / hide | `eye` / `eye-slash` | | Lock / secure | `lock-simple` / `shield-check` |
| Biometric | `fingerprint` / `scan-smiley` | | Scan QR | `qr-code` / `scan` |
| Send / transfer | `arrow-up-right` / `arrows-left-right` | | Receive / request | `arrow-down-left` |
| Top up | `plus-circle` | | Withdraw | `arrow-line-up` |
| Pay bills | `receipt` | | Wallet / account | `wallet` |
| Card | `credit-card` | | Bank | `bank` |
| Savings / goal | `piggy-bank` / `target` | | Invest / analytics | `chart-line-up` / `chart-bar` |
| Loan | `hand-coins` | | Rewards | `gift` / `star` |
| Calendar | `calendar-blank` | | Time / history | `clock-counter-clockwise` |
| Location | `map-pin` | | Phone / airtime | `device-mobile` / `phone` |
| Camera | `camera` | | Image | `image` |
| Mic / voice | `microphone` | | Bluetooth / device | `bluetooth` |
| Favourite | `heart` | | Info | `info` |
| Success | `check-circle` | | Warning | `warning` |
| Error | `x-circle` | | Offline | `wifi-slash` |
| Trend up / down | `trend-up` / `trend-down` | | External link | `arrow-square-out` |
| Chevron (row) | `caret-right` | | Expand | `caret-down` |

## Custom icons and illustrations

- Draw custom icons on the family's grid (24 box, 1.5 stroke, round joins) and add
  them to the same icon component so they share sizing and color.
- App icon: the brand mark on a solid or subtle-gradient brand background, no text,
  tested at 48px and inside Android's adaptive-icon circle and squircle masks.
- Illustrations (empty, success, onboarding) come from **one** style per app —
  the signature motif, duotone icons at 72, 3D renders, or line art. Not a mix.
- Third-party logos keep their own colors inside the `logo` container; never
  recolor someone else's mark.

## Accessibility

- Icon-only buttons always have an accessibility label describing the action
  ("Hide balance"), not the glyph ("eye").
- Decorative icons are hidden from screen readers.
- Icons that carry status always have a text or shape difference, not only color.
