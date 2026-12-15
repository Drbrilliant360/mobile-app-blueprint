# Mobile App Blueprint

A Claude skill that acts as a single blueprint for any mobile app, in any category:
design tokens, every component with its attributes and states, the icon system,
screen layouts, navigation, motion, UX writing and accessibility — with Flutter and
React Native (Expo) recipes.

The approach is distilled from studying three studios:

- **UXDA** — financial UX: value and emotion first, a distinct digital brand
  identity per product, progressive disclosure. Reviewed: their portfolio, the
  Liv X, Bineo and BKT case studies, their methodology article, and the Play Store
  listings of NMB Mkononi, Liv X and BKT Smart.
- **Ron Design Lab** — "App Mobile, Part 1": seven mobile concepts. Dark canvas,
  one vivid accent, big soft cards, oversized type, actions within thumb reach.
- **Lué Studio** — craft: first principles, restraint, motion and material as
  identity.

The skill teaches their techniques; it does not copy their screens or assets.

## What is inside

```
skills/mobile-app-blueprint/
  SKILL.md                         workflow, non-negotiable rules, ship checklist
  references/
    principles.md                  what each studio does and what we take from it
    foundations.md                 color roles, type, spacing, radius, elevation, sizes
    components.md                  ~60 components: anatomy, attributes, variants, states
    icons.md                       icon family, sizes, containers, standard vocabulary
    screens-and-navigation.md      11 screen blueprints, navigation model, flows
    states-and-content.md          states, UX writing, accessibility, localisation
    motion.md                      durations, easing, transitions, haptics
    flutter.md                     Flutter structure, theme wiring, component code
    react-native.md                React Native / Expo structure, theme, component code
  scripts/make_theme.py            brand color → tokens + code + visual preview
examples/pesa/                     sample output of make_theme.py
```

## Install

**Claude Code, as a plugin (easiest, gets updates)**

```
/plugin marketplace add Drbrilliant360/mobile-app-blueprint
```

```
/plugin install mobile-app-blueprint@mobile-app-blueprint
```

On Claude Code 2.1.275 or later this also works in one step:

```
/plugin install mobile-app-blueprint --marketplace Drbrilliant360/mobile-app-blueprint
```

**Claude Code, as a plain skill for all your projects**

```bash
git clone https://github.com/Drbrilliant360/mobile-app-blueprint.git
```

```bash
mkdir -p ~/.claude/skills && cp -r mobile-app-blueprint/skills/mobile-app-blueprint ~/.claude/skills/
```

**One project only** (also works in cloud sessions, because it travels with the repo) — run from the app's root:

```bash
mkdir -p .claude/skills && cp -r /path/to/mobile-app-blueprint/skills/mobile-app-blueprint .claude/skills/
```

**Claude apps** — upload `mobile-app-blueprint.skill` where you manage skills.

## Use

Ask for any mobile work ("build the home screen", "add a transfer flow", "make this
screen look premium") and the skill is picked up automatically. To start a new app's
design foundation yourself:

```bash
python3 skills/mobile-app-blueprint/scripts/make_theme.py --name "Pesa" --brand "#19C2A0" --out ./design
```

This writes `tokens.json`, `tokens.ts` (React Native), `app_tokens.dart` (Flutter)
and `preview.html` — phone mockups of the home screen, a flow step and the component
kit in dark and light, with every text/background pair contrast-checked. Options:
`--default-mode dark|light`, `--font "Manrope"`.

Open `examples/pesa/preview.html` in a browser to see what a generated theme looks like.

Call it by name with `/mobile-app-blueprint <what you want>` (as a plugin: `/mobile-app-blueprint:mobile-app-blueprint`).

## Per-app identity

The structure is shared; each app decides five things (see SKILL.md → Identity):
brand color, default theme, typeface, one signature motif, and voice.

## License

MIT — see `LICENSE`. The three studios' own designs and brand assets are theirs and are not included.
