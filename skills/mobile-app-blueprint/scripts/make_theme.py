#!/usr/bin/env python3
"""Generate the Mobile App Blueprint token set from one brand color.

    python3 make_theme.py --name "Pesa" --brand "#19C2A0" --out ./design

Writes into --out:
    tokens.json      canonical tokens (light + dark color roles, type, space, ...)
    tokens.ts        for React Native / Expo
    app_tokens.dart  for Flutter
    preview.html     phone mockups of the blueprint in both themes

Colors are built in OKLCH so light/dark steps are perceptually even, and every
text/background pair is checked against WCAG contrast. Exit code 1 if a required
pair fails. No third-party packages needed.
"""
import argparse
import json
import math
import os
import sys

# ---------------------------------------------------------------- color math


def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6:
        raise ValueError(f"not a hex color: {h}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02X}" for c in rgb)


def rgb_to_oklch(rgb):
    r, g, b = (_lin(c) for c in rgb)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (x ** (1 / 3) for x in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def _oklch_to_rgb_raw(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bl = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return tuple(_gam(c) if c > 0 else 0.0 for c in (r, g, bl)), (r, g, bl)


def oklch(L, C, H):
    """OKLCH -> hex, reducing chroma until the color fits sRGB."""
    for _ in range(40):
        rgb, lin = _oklch_to_rgb_raw(L, C, H)
        if all(-0.0005 <= c <= 1.0005 for c in lin):
            return rgb_to_hex(rgb)
        C *= 0.93
    return rgb_to_hex(_oklch_to_rgb_raw(L, 0, H)[0])


def luminance(h):
    r, g, b = (_lin(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def best_on(bg, dark="#0B0B0C", light="#FFFFFF"):
    return dark if contrast(dark, bg) >= contrast(light, bg) else light


def with_alpha(h, a):
    return h + f"{round(a * 255):02X}"


# ------------------------------------------------------------- palette build


def fit_text(L, C, H, bg, target, step):
    """Move lightness by `step` until contrast with bg reaches target."""
    col = oklch(L, C, H)
    for _ in range(60):
        if contrast(col, bg) >= target or not (0.02 < L < 0.99):
            break
        L += step
        col = oklch(L, C, H)
    return col


def build_palette(brand_hex, mode):
    bL, bC, bH = rgb_to_oklch(hex_to_rgb(brand_hex))
    n = min(bC, 0.012)  # neutral tint
    dark = mode == "dark"
    if dark:
        bg, surface = oklch(0.135, n, bH), oklch(0.185, n, bH)
        raised, sunken = oklch(0.225, n, bH), oklch(0.105, n, bH)
        border, border_strong = oklch(0.27, n, bH), oklch(0.40, n, bH)
        text = oklch(0.97, n * 0.5, bH)
        muted = fit_text(0.74, n, bH, raised, 4.5, 0.01)
        subtle = fit_text(0.58, n, bH, raised, 3.0, 0.01)
        brand = oklch(max(bL, 0.66), bC, bH)
        if contrast(brand, bg) < 3:
            brand = fit_text(max(bL, 0.66), bC, bH, bg, 3.0, 0.02)
        pressed = oklch(rgb_to_oklch(hex_to_rgb(brand))[0] - 0.07, bC, bH)
        soft, on_soft = oklch(0.27, bC * 0.45, bH), fit_text(0.86, bC * 0.7, bH, oklch(0.27, bC * 0.45, bH), 4.5, 0.01)
        sem_L, sem_soft_L, sem_on = 0.76, 0.27, 0.87
    else:
        bg, surface = oklch(0.972, n * 0.6, bH), "#FFFFFF"
        raised, sunken = "#FFFFFF", oklch(0.945, n * 0.7, bH)
        border, border_strong = oklch(0.91, n, bH), oklch(0.80, n, bH)
        text = oklch(0.19, n, bH)
        muted = fit_text(0.47, n, bH, bg, 4.5, -0.01)
        subtle = fit_text(0.60, n, bH, bg, 3.0, -0.01)
        # Keep the brand as given: a pale brand fill (yellow, mint) is still a clear
        # control because it carries dark onBrand content; brandText covers text use.
        brand = oklch(bL, bC, bH)
        pressed = oklch(rgb_to_oklch(hex_to_rgb(brand))[0] - 0.07, bC, bH)
        soft, on_soft = oklch(0.945, bC * 0.28, bH), fit_text(0.42, bC, bH, oklch(0.945, bC * 0.28, bH), 4.5, -0.01)
        sem_L, sem_soft_L, sem_on = 0.55, 0.95, 0.38

    p = {
        "bg": bg, "surface": surface, "surfaceRaised": raised, "surfaceSunken": sunken,
        "border": border, "borderStrong": border_strong,
        "text": text, "textMuted": muted, "textSubtle": subtle,
        "brand": brand, "brandPressed": pressed, "onBrand": best_on(brand),
        "brandSoft": soft, "onBrandSoft": on_soft,
    }
    # brand used as text/link must be readable on the canvas
    step = 0.01 if dark else -0.01
    p["brandText"] = fit_text(rgb_to_oklch(hex_to_rgb(brand))[0], bC, bH, surface if dark else bg, 4.5, step)

    for name, hue in (("success", 155), ("warning", 75), ("danger", 25), ("info", 250)):
        cap = name[0].upper() + name[1:]
        base = oklch(sem_L if name != "warning" or dark else 0.62, 0.17, hue)
        soft_c = oklch(sem_soft_L, 0.05 if dark else 0.04, hue)
        p[name] = base
        p[f"{name}Soft"] = soft_c
        p[f"on{cap}Soft"] = fit_text(sem_on, 0.13, hue, soft_c, 4.5, 0.01 if dark else -0.01)

    p["scrim"] = with_alpha("#000000", 0.56)
    p["glass"] = with_alpha(raised if dark else "#FFFFFF", 0.72)
    p["focus"] = p["brandText"]
    for i, shift in enumerate((0, 150, 60, 210, 300), start=1):
        p[f"chart{i}"] = brand if i == 1 else oklch(0.72 if dark else 0.62, max(bC * 0.8, 0.11), (bH + shift) % 360)
    return p


CHECKS = [  # (foreground, background, minimum ratio)
    ("text", "bg", 7.0), ("text", "surface", 7.0), ("text", "surfaceRaised", 7.0),
    ("textMuted", "bg", 4.5), ("textMuted", "surface", 4.5), ("textMuted", "surfaceRaised", 4.5),
    ("textSubtle", "bg", 3.0), ("textSubtle", "surface", 3.0),
    ("onBrand", "brand", 4.5), ("onBrandSoft", "brandSoft", 4.5),
    ("brandText", "bg", 4.5), ("brandText", "surface", 4.5),
    ("brand", "bg", 3.0),
    ("onSuccessSoft", "successSoft", 4.5), ("onWarningSoft", "warningSoft", 4.5),
    ("onDangerSoft", "dangerSoft", 4.5), ("onInfoSoft", "infoSoft", 4.5),
    ("danger", "bg", 3.0), ("success", "bg", 3.0),
]

# -------------------------------------------------------------- static tokens

SPACE = {"s0": 0, "s1": 4, "s2": 8, "s3": 12, "s4": 16, "s5": 20, "s6": 24,
         "s8": 32, "s10": 40, "s12": 48, "s16": 64}
RADIUS = {"rXs": 8, "rSm": 12, "rMd": 16, "rLg": 24, "rXl": 32, "rPill": 999}
# name: (size, lineHeight, weight, letterSpacing em, uppercase)
TYPE = {
    "display": (40, 44, 400, -0.02, False), "h1": (32, 38, 400, -0.015, False),
    "h2": (24, 30, 400, -0.01, False), "h3": (20, 26, 600, -0.005, False),
    "title": (17, 24, 600, 0, False), "body": (16, 24, 400, 0, False),
    "bodySm": (14, 20, 400, 0, False), "label": (14, 18, 500, 0.01, False),
    "caption": (12, 16, 400, 0.01, False), "overline": (11, 14, 600, 0.08, True),
    "numeralXL": (44, 48, 500, -0.02, False), "numeralLg": (28, 32, 600, -0.01, False),
}
SIZE = {"touchMin": 48, "buttonSm": 40, "buttonMd": 48, "buttonLg": 56, "input": 56,
        "iconSm": 16, "iconMd": 20, "icon": 24, "iconLg": 32,
        "iconButtonSm": 40, "iconButton": 48, "iconButtonLg": 56,
        "topBar": 56, "tabBar": 64, "centerAction": 56, "rowSingle": 56, "rowDouble": 72,
        "chip": 36, "avatarSm": 32, "avatar": 40, "avatarLg": 56, "avatarXl": 80,
        "screenPadding": 20, "screenPaddingWide": 24, "wideBreakpoint": 412, "maxContent": 600}
DURATION = {"instant": 100, "fast": 160, "base": 240, "slow": 360, "hero": 520}
EASING = {"standard": [0.2, 0, 0, 1], "enter": [0, 0, 0, 1], "exit": [0.3, 0, 1, 1]}
SPRING = {"spring": {"damping": 18, "stiffness": 220, "mass": 1},
          "springSoft": {"damping": 22, "stiffness": 140, "mass": 1}}
OPACITY = {"disabled": 0.4, "pressedOverlay": 0.08, "scrim": 0.56}

# ------------------------------------------------------------------ emitters


def emit_ts(t):
    body = json.dumps({k: v for k, v in t.items() if k != "meta"}, indent=2)
    return (
        "// GENERATED by mobile-app-blueprint/scripts/make_theme.py — do not edit by hand.\n"
        f"// {t['meta']['name']} · brand {t['meta']['brand']}\n\n"
        f"export const tokens = {body} as const;\n\n"
        "export type ThemeMode = keyof typeof tokens.color;\n"
        "export type ColorRole = keyof typeof tokens.color.dark;\n"
        "export type Palette = Record<ColorRole, string>;\n"
        "export type TypeRole = keyof typeof tokens.type;\n"
        f"export const defaultMode: ThemeMode = '{t['meta']['defaultMode']}';\n"
    )


def _dart_color(h):
    h = h.lstrip("#")
    return f"Color(0x{(h[6:8] if len(h) == 8 else 'FF')}{h[:6]})"


def emit_dart(t):
    roles = list(t["color"]["dark"].keys())
    out = ["// GENERATED by mobile-app-blueprint/scripts/make_theme.py — do not edit by hand.",
           f"// {t['meta']['name']} · brand {t['meta']['brand']}",
           "import 'package:flutter/widgets.dart';", "",
           "@immutable", "class AppColors {",
           "  const AppColors({" + ", ".join(f"required this.{r}" for r in roles) + "});"]
    out += [f"  final Color {r};" for r in roles]
    for mode in ("dark", "light"):
        out.append(f"\n  static const {mode} = AppColors(")
        out += [f"    {r}: {_dart_color(t['color'][mode][r])}," for r in roles]
        out.append("  );")
    out.append("}\n")

    def consts(cls, data, fmt):
        lines = [f"abstract final class {cls} {{"]
        lines += [f"  static const {fmt(k, v)};" for k, v in data.items()]
        return lines + ["}", ""]

    out += consts("AppSpace", t["space"], lambda k, v: f"double {k} = {float(v)}")
    out += consts("AppRadius", t["radius"], lambda k, v: f"double {k} = {float(v)}")
    out += consts("AppSize", t["size"], lambda k, v: f"double {k} = {float(v)}")
    out += consts("AppDuration", t["duration"], lambda k, v: f"Duration {k} = Duration(milliseconds: {v})")
    out += consts("AppEasing", t["easing"], lambda k, v: f"Cubic {k} = Cubic({', '.join(str(float(x)) for x in v)})")
    out += consts("AppOpacity", t["opacity"], lambda k, v: f"double {k} = {v}")
    out.append("/// Color is applied by the widget; these carry size, height, weight, tracking.")
    out.append("abstract final class AppType {")
    out.append(f"  static const String fontFamily = '{t['meta']['fontFamily']}';")
    for k, v in t["type"].items():
        out.append(
            f"  static const TextStyle {k} = TextStyle(fontFamily: fontFamily, fontSize: {float(v['size'])}, "
            f"height: {round(v['lineHeight'] / v['size'], 3)}, fontWeight: FontWeight.w{v['weight']}, "
            f"letterSpacing: {round(v['letterSpacing'], 2)}, fontFeatures: [FontFeature.tabularFigures()]);")
    out += ["}", "", f"const AppColors kDefaultColors = AppColors.{t['meta']['defaultMode']};", ""]
    return "\n".join(out)


ICONS = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "bell": '<path d="M6 9a6 6 0 0112 0c0 6 2.5 7 2.5 7h-17S6 15 6 9z"/><path d="M10 20a2 2 0 004 0"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "send": '<path d="M7 17L17 7M8 7h9v9"/>',
    "receive": '<path d="M17 7L7 17M16 17H7V8"/>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6"/>',
    "home": '<path d="M4 11l8-7 8 7v8a1 1 0 01-1 1h-4v-6h-6v6H5a1 1 0 01-1-1z"/>',
    "card": '<rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 10h18"/>',
    "swap": '<path d="M7 8h12l-3-3M17 16H5l3 3"/>',
    "gift": '<rect x="4" y="10" width="16" height="10" rx="2"/><path d="M3 7h18v3H3zM12 7v13"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-5 8-5s6.5 1 8 5"/>',
    "left": '<path d="M14 6l-6 6 6 6"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "right": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "trend": '<path d="M4 16l5-5 4 4 7-8M15 7h5v5"/>',
    "chart": '<path d="M5 20V10M12 20V4M19 20v-7"/>',
    "phone": '<rect x="7" y="3" width="10" height="18" rx="2.5"/><path d="M11 18h2"/>',
    "bolt": '<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',
}


def ico(name, size=24):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


def _phones(name):
    qa = "".join(
        f'<div class="qa"><div class="ib {"brandfill" if i == 0 else ""}">{ico(n)}</div><span>{l}</span></div>'
        for i, (n, l) in enumerate([("plus", "Top up"), ("send", "Send"), ("receive", "Request"), ("receipt", "Bills")]))
    rows = "".join(
        f'<div class="row"><div class="tile">{ico(i, 20)}</div><div class="rt"><b>{t}</b><span>{s}</span></div>'
        f'<div class="rv {c}"><b>{v}</b><span>{d}</span></div></div>'
        for i, t, s, v, d, c in [
            ("phone", "Airtime bundle", "Vodacom · Today, 14:20", "−5,000", "TZS", ""),
            ("receive", "Neema Mollel", "Received · Yesterday", "+120,000", "TZS", "pos"),
            ("bolt", "LUKU electricity", "Bill · 12 Dec", "−30,000", "TZS", "")])
    tabs = "".join(
        f'<div class="tab {"on" if a else ""}">{ico(i)}<span>{l}</span></div>' if i else
        f'<div class="tab ctr"><div class="cta">{ico("swap")}</div></div>'
        for i, l, a in [("home", "Home", 1), ("card", "Cards", 0), (None, "", 0), ("gift", "Rewards", 0), ("user", "Profile", 0)])
    ticks = "".join(f'<i class="{"big" if k % 5 == 0 else ""}"></i>' for k in range(41))
    home = f'''
<div class="phone"><div class="screen">
  <div class="motif"></div>
  <div class="top"><div class="av">AM</div><div class="sp"></div><div class="ib">{ico("search")}</div><div class="ib">{ico("bell")}</div></div>
  <div class="h2">Good morning, <b>Amina</b></div>
  <div class="hero">
    <div class="lbl">Total balance <span class="eye">{ico("eye", 16)}</span></div>
    <div class="num">1,284,500<small>.00 TZS</small></div>
    <div class="trend">{ico("trend", 14)} +42,300 this week</div>
  </div>
  <div class="qas">{qa}</div>
  <div class="nudge"><div class="tile soft">{ico("chart", 20)}</div><div class="rt"><b>Safe to spend today</b><span>TZS 38,000 keeps you on budget</span></div>{ico("right", 20)}</div>
  <div class="over">Recent activity <a>See all</a></div>
  <div class="group">{rows}</div>
  <div class="tabbar">{tabs}</div>
</div></div>'''
    flow = f'''
<div class="phone"><div class="screen">
  <div class="top"><div class="ib out">{ico("x")}</div><div class="tt">Send money</div><div class="ib ghost"></div></div>
  <div class="steps"><i class="on"></i><i class="on"></i><i></i><i></i></div>
  <div class="h1">How much do you<br>want to <b>send</b>?</div>
  <div class="rcp"><div class="av sm">NM</div><div class="rt"><b>Neema Mollel</b><span>M-Pesa · 0754 ••• 218</span></div><a>Change</a></div>
  <div class="amt"><small>TZS</small>50,000</div>
  <div class="ruler">{ticks}<em></em></div>
  <div class="chips"><span class="chip">10,000</span><span class="chip">20,000</span><span class="chip on">50,000</span><span class="chip">100,000</span></div>
  <div class="sum"><div><span>Fee</span><b>TZS 500</b></div><div><span>Arrives</span><b>Instantly</b></div><div><span>Total</span><b>TZS 50,500</b></div></div>
  <div class="slide"><div class="knob">{ico("right")}</div><span>Slide to send TZS 50,500</span></div>
</div></div>'''
    kit = f'''
<div class="phone"><div class="screen tall">
  <div class="top"><div class="ib out">{ico("left")}</div><div class="tt">Components</div><div class="ib ghost"></div></div>
  <div class="h1">Your <b>toolkit</b></div>
  <div class="seg"><span class="on">Overview</span><span>Services</span><span>Details</span></div>
  <div class="over">Buttons</div>
  <button class="btn pri">Continue {ico("right", 20)}</button>
  <div class="two"><button class="btn sec">Secondary</button><button class="btn outl">Outline</button></div>
  <div class="over">Input</div>
  <label class="fl">Phone number</label><div class="field focus"><span class="mut">+255</span> 754 000 218</div>
  <div class="field err">neema@</div><div class="errt">Enter a full email address</div>
  <div class="over">Selection</div>
  <div class="chips"><span class="chip on">All <i>23</i></span><span class="chip">Income</span><span class="chip">Bills</span></div>
  <div class="ctl"><div class="stepper"><div class="sq">−</div><div class="val">8<small>hours</small></div><div class="sq">+</div></div><div class="sw on"><i></i></div><div class="sw"><i></i></div><div class="cb">{ico("check", 16)}</div></div>
  <div class="over">Cards and status</div>
  <div class="two"><div class="stat"><span class="ov">SAVED</span><b>68%</b><div class="bar"><i></i></div></div><div class="stat brandc"><span class="ov">GOAL</span><b>2.4M</b><span>of 3.5M TZS</span></div></div>
  <div class="tags"><span class="tag ok">Completed</span><span class="tag warn">Pending</span><span class="tag bad">Failed</span><span class="tag inf">New</span></div>
  <div class="toast">{ico("check", 20)} Transfer sent <a>Undo</a></div>
</div></div>'''
    return home + flow + kit


CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:__FONT__,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:#101012;color:#eee;padding:40px 32px;font-feature-settings:"tnum"}
h1.pg{font-weight:400;font-size:28px;letter-spacing:-.01em}h1.pg b{font-weight:600}
p.pg{color:#9a9aa2;margin:6px 0 28px;font-size:14px}
h2.pg{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#9a9aa2;margin:32px 0 16px;font-weight:600}
.rowp{display:flex;gap:28px;flex-wrap:wrap;align-items:flex-start}
.sw8{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:8px}
.sw8 div{width:112px;height:64px;border-radius:12px;padding:8px;font-size:10px;display:flex;flex-direction:column;justify-content:flex-end;border:1px solid #ffffff22}
.phone{width:376px;border-radius:44px;padding:8px;background:#000;border:1px solid #333;flex:none}
.screen{position:relative;height:780px;border-radius:36px;overflow:hidden;background:var(--bg);color:var(--text);padding:20px 20px 0;display:flex;flex-direction:column;font-size:16px;line-height:24px}
.screen>*{flex-shrink:0}.screen.tall{height:auto;min-height:780px;padding-bottom:4px}
.screen b{font-weight:600}.screen a{color:var(--brandText);font-size:14px;font-weight:500}
.motif{position:absolute;inset:0 0 auto 0;height:340px;background:radial-gradient(120% 90% at 80% -10%,var(--brand) 0%,transparent 62%);opacity:.38;pointer-events:none}
.motif:after{content:"";position:absolute;right:-70px;top:-70px;width:300px;height:300px;border-radius:50%;border:1px solid var(--brand);box-shadow:0 0 0 36px transparent,0 0 0 37px var(--brand),0 0 0 80px transparent,0 0 0 81px var(--brand);opacity:.5}
.top{display:flex;align-items:center;gap:8px;height:56px;position:relative;flex:none}.sp{flex:1}
.tt{flex:1;text-align:center;font-size:17px;font-weight:600}
.ib{width:48px;height:48px;border-radius:50%;background:var(--surfaceRaised);display:grid;place-items:center;flex:none}
.ib.out{background:transparent;border:1px solid var(--borderStrong)}.ib.ghost{background:transparent}
.ib.brandfill{background:var(--brand);color:var(--onBrand)}
.av{width:40px;height:40px;border-radius:50%;background:var(--brandSoft);color:var(--onBrandSoft);display:grid;place-items:center;font-size:14px;font-weight:600;flex:none}
.h2{font-size:24px;line-height:30px;letter-spacing:-.01em;margin-top:8px;position:relative}
.h1{font-size:32px;line-height:38px;letter-spacing:-.015em;margin:16px 0 20px}
.hero{position:relative;margin-top:20px}
.lbl{font-size:14px;color:var(--textMuted);display:flex;gap:8px;align-items:center}
.num{font-size:44px;line-height:48px;font-weight:500;letter-spacing:-.02em;margin-top:4px}
.num small{font-size:22px;color:var(--textSubtle);font-weight:400;letter-spacing:0}
.trend{display:inline-flex;gap:4px;align-items:center;height:24px;padding:0 8px;border-radius:999px;background:var(--successSoft);color:var(--onSuccessSoft);font-size:12px;font-weight:600;margin-top:12px}
.qas{display:flex;justify-content:space-between;margin:24px 4px 0;position:relative}
.qa{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:12px;line-height:16px;color:var(--textMuted)}
.qa .ib{width:56px;height:56px}
.nudge{display:flex;align-items:center;gap:12px;margin-top:24px;padding:16px;border-radius:24px;background:var(--surface);border:1px solid var(--border);color:var(--textMuted)}
.tile{width:40px;height:40px;border-radius:12px;background:var(--surfaceRaised);display:grid;place-items:center;flex:none;color:var(--text)}
.tile.soft{background:var(--brandSoft);color:var(--onBrandSoft)}
.rt{flex:1;min-width:0;display:flex;flex-direction:column}.rt b{font-size:15px;line-height:22px;color:var(--text)}.rt span{font-size:13px;line-height:18px;color:var(--textMuted)}
.over{font-size:11px;line-height:14px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--textSubtle);margin:24px 0 12px;display:flex;justify-content:space-between}
.over a{text-transform:none;letter-spacing:0;font-size:13px}
.group{background:var(--surface);border-radius:24px;padding:4px 16px}
.row{display:flex;align-items:center;gap:12px;min-height:64px}.row+.row{border-top:1px solid var(--border)}
.rv{text-align:right;display:flex;flex-direction:column}.rv b{font-size:15px;line-height:22px}.rv span{font-size:12px;line-height:16px;color:var(--textSubtle)}.rv.pos b{color:var(--success)}
.tabbar{position:absolute;left:12px;right:12px;bottom:12px;height:64px;border-radius:32px;background:var(--glass);backdrop-filter:blur(22px);border:1px solid var(--border);display:flex;align-items:center;justify-content:space-around;padding:0 8px}
.tab{display:flex;flex-direction:column;align-items:center;gap:2px;font-size:11px;line-height:14px;color:var(--textMuted);width:56px}.tab.on{color:var(--brandText)}.tab.on span{color:var(--text)}
.cta{width:56px;height:56px;border-radius:50%;background:var(--brand);color:var(--onBrand);display:grid;place-items:center;margin-top:-28px;border:4px solid var(--bg)}
.steps{display:flex;gap:6px;margin-top:4px}.steps i{flex:1;height:4px;border-radius:4px;background:var(--surfaceRaised)}.steps i.on{background:var(--brand)}
.rcp{display:flex;align-items:center;gap:12px;padding:12px 16px;border-radius:24px;background:var(--surface)}.av.sm{width:40px;height:40px}
.amt{text-align:center;font-size:52px;line-height:56px;font-weight:500;letter-spacing:-.02em;margin-top:28px}.amt small{font-size:20px;color:var(--textSubtle);font-weight:400;margin-right:8px;letter-spacing:0}
.ruler{position:relative;display:flex;justify-content:space-between;align-items:flex-end;height:28px;margin:16px 0 20px}
.ruler i{width:1px;height:10px;background:var(--borderStrong)}.ruler i.big{height:18px;background:var(--textSubtle)}
.ruler em{position:absolute;left:50%;bottom:0;width:3px;height:28px;border-radius:2px;background:var(--brand);transform:translateX(-50%)}
.chips{display:flex;gap:8px;flex-wrap:nowrap}
.chip{height:36px;padding:0 14px;border-radius:999px;border:1px solid var(--borderStrong);color:var(--textMuted);font-size:14px;font-weight:500;display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.chip.on{background:var(--brandSoft);border-color:transparent;color:var(--onBrandSoft)}.chip i{font-style:normal;font-size:11px;background:var(--bg);color:var(--text);border-radius:999px;padding:0 6px;line-height:18px}
.sum{margin-top:20px;padding:4px 16px;border-radius:24px;background:var(--surface)}
.sum div{display:flex;justify-content:space-between;height:44px;align-items:center;font-size:14px}.sum div+div{border-top:1px solid var(--border)}.sum span{color:var(--textMuted)}
.slide{margin-top:auto;margin-bottom:24px;height:56px;border-radius:999px;background:var(--brand);color:var(--onBrand);display:flex;align-items:center;padding:4px;font-size:15px;font-weight:600;position:relative;flex:none}
.slide span{flex:1;text-align:center;padding-right:24px}.knob{width:48px;height:48px;border-radius:50%;background:var(--onBrand);color:var(--brand);display:grid;place-items:center}
.seg{display:flex;background:var(--surfaceSunken);border-radius:999px;padding:4px;height:44px;font-size:14px;font-weight:500}
.seg span{flex:1;display:grid;place-items:center;border-radius:999px;color:var(--textMuted)}.seg span.on{background:var(--brand);color:var(--onBrand)}
.btn{font:inherit;height:48px;border-radius:16px;border:0;font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:8px;width:100%}
.btn.pri{background:var(--brand);color:var(--onBrand);height:56px}.btn.sec{background:var(--surfaceRaised);color:var(--text);border:1px solid var(--border)}.btn.outl{background:transparent;color:var(--text);border:1px solid var(--borderStrong)}
.two{display:flex;gap:12px;margin-top:12px}.two>*{flex:1}
.fl{font-size:14px;font-weight:500;color:var(--textMuted);margin-bottom:8px;display:block}
.field{height:52px;border-radius:16px;background:var(--surface);border:1px solid var(--border);display:flex;align-items:center;padding:0 16px;gap:8px}
.field.focus{border:1.5px solid var(--brand)}.field.err{border:1.5px solid var(--danger);margin-top:8px}.mut{color:var(--textSubtle)}
.errt{font-size:12px;line-height:16px;color:var(--danger);margin-top:4px}
.ctl{display:flex;align-items:center;gap:14px;margin-top:12px}
.stepper{display:flex;align-items:center;gap:12px}.sq{width:44px;height:44px;border-radius:14px;background:var(--surfaceRaised);display:grid;place-items:center;font-size:20px}
.val{font-size:24px;font-weight:600;line-height:24px;text-align:center}.val small{display:block;font-size:11px;font-weight:400;color:var(--textMuted);line-height:14px}
.sw{width:52px;height:32px;border-radius:999px;background:var(--surfaceSunken);border:1px solid var(--borderStrong);padding:2px;flex:none}.sw i{display:block;width:26px;height:26px;border-radius:50%;background:var(--textSubtle)}
.sw.on{background:var(--brand);border-color:transparent}.sw.on i{background:var(--onBrand);margin-left:20px}
.cb{width:24px;height:24px;border-radius:8px;background:var(--brand);color:var(--onBrand);display:grid;place-items:center}
.stat{background:var(--surface);border-radius:24px;padding:16px;display:flex;flex-direction:column;gap:4px;font-size:12px;color:var(--textMuted)}
.stat b{font-size:28px;line-height:32px;color:var(--text)}.ov{font-size:11px;font-weight:600;letter-spacing:.08em}
.stat.brandc{background:var(--brand);color:var(--onBrand)}.stat.brandc b{color:var(--onBrand)}
.bar{height:6px;border-radius:6px;background:var(--surfaceSunken);margin-top:6px}.bar i{display:block;width:68%;height:6px;border-radius:6px;background:var(--brand)}
.tags{display:flex;gap:8px;margin-top:12px}.tag{height:24px;padding:0 8px;border-radius:8px;font-size:12px;font-weight:600;display:inline-flex;align-items:center}
.tag.ok{background:var(--successSoft);color:var(--onSuccessSoft)}.tag.warn{background:var(--warningSoft);color:var(--onWarningSoft)}.tag.bad{background:var(--dangerSoft);color:var(--onDangerSoft)}.tag.inf{background:var(--infoSoft);color:var(--onInfoSoft)}
.toast{margin-top:24px;margin-bottom:20px;background:var(--text);color:var(--bg);border-radius:16px;padding:14px 16px;display:flex;align-items:center;gap:10px;font-size:14px;font-weight:500;flex:none}.toast a{margin-left:auto;color:var(--bg);text-decoration:underline}
'''


def emit_preview(t):
    def vars_(mode):
        return ";".join(f"--{k}:{v}" for k, v in t["color"][mode].items())

    def swatches(mode):
        pal = t["color"][mode]
        keys = ["bg", "surface", "surfaceRaised", "surfaceSunken", "border", "borderStrong", "text", "textMuted",
                "textSubtle", "brand", "brandPressed", "brandSoft", "success", "warning", "danger", "info",
                "chart2", "chart3", "chart4", "chart5"]
        return '<div class="sw8">' + "".join(
            f'<div style="background:{pal[k]};color:{best_on(pal[k][:7])}">{k}<br>{pal[k][:7]}</div>' for k in keys) + "</div>"

    m = t["meta"]
    order = [m["defaultMode"], "light" if m["defaultMode"] == "dark" else "dark"]
    body = "".join(
        f'<h2 class="pg">{mode} theme</h2>{swatches(mode)}<div class="rowp" style="{vars_(mode)}">{_phones(m["name"])}</div>'
        for mode in order)
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{m["name"]} — blueprint preview</title><style>{CSS.replace("__FONT__", json.dumps(m["fontFamily"]))}</style></head><body>'
            f'<h1 class="pg">{m["name"]} · <b>blueprint preview</b></h1>'
            f'<p class="pg">Brand {m["brand"]} · default theme: {m["defaultMode"]} · font: {m["fontFamily"]} (falls back to the system font here). '
            f'Home, a flow step and the component kit, generated from tokens.json.</p>{body}</body></html>')


# ---------------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--name", required=True, help="App name")
    ap.add_argument("--brand", required=True, help="Brand color as hex, e.g. #19C2A0")
    ap.add_argument("--out", default="./design", help="Output directory")
    ap.add_argument("--default-mode", choices=["dark", "light"], default="dark")
    ap.add_argument("--font", default="Inter", help="Font family name used in generated code")
    a = ap.parse_args()

    try:
        brand = rgb_to_hex(hex_to_rgb(a.brand))
    except ValueError as e:
        sys.exit(f"error: {e}")
    if rgb_to_oklch(hex_to_rgb(brand))[1] < 0.04:
        print("note: the brand color is nearly grey; the app will rely on neutrals. Consider a more saturated hue.")

    tokens = {
        "meta": {"name": a.name, "brand": brand, "defaultMode": a.default_mode, "fontFamily": a.font,
                 "generator": "mobile-app-blueprint/make_theme.py"},
        "color": {"dark": build_palette(brand, "dark"), "light": build_palette(brand, "light")},
        "space": SPACE, "radius": RADIUS, "size": SIZE,
        "type": {k: {"size": s, "lineHeight": lh, "weight": w, "letterSpacing": round(s * ls, 2), "uppercase": up}
                 for k, (s, lh, w, ls, up) in TYPE.items()},
        "duration": DURATION, "easing": EASING, "spring": SPRING, "opacity": OPACITY,
    }

    failed = 0
    for mode in ("dark", "light"):
        pal = tokens["color"][mode]
        print(f"\n{mode} theme — contrast")
        for fg, bg, need in CHECKS:
            if mode == "light" and (fg, bg) == ("brand", "bg"):
                continue  # see build_palette: pale fills are allowed in light theme
            r = contrast(pal[fg][:7], pal[bg][:7])
            ok = r >= need
            failed += not ok
            print(f"  {'ok  ' if ok else 'FAIL'} {fg:>14} on {bg:<14} {r:5.2f}  (min {need})")

    os.makedirs(a.out, exist_ok=True)
    files = {"tokens.json": json.dumps(tokens, indent=2) + "\n", "tokens.ts": emit_ts(tokens),
             "app_tokens.dart": emit_dart(tokens), "preview.html": emit_preview(tokens)}
    for fn, content in files.items():
        with open(os.path.join(a.out, fn), "w", encoding="utf-8") as f:
            f.write(content)
    print(f"\nwrote {', '.join(files)} to {a.out}")
    if failed:
        sys.exit(f"{failed} contrast check(s) failed — adjust the brand color or fix the listed roles by hand.")


if __name__ == "__main__":
    main()
