# Flutter recipe

How to wire the blueprint into a Flutter app. Token classes (`AppColors`,
`AppSpace`, `AppRadius`, `AppSize`, `AppType`, `AppDuration`, `AppEasing`) come from
the generated `app_tokens.dart`.

## Project structure

```
lib/
  main.dart
  app/                 app.dart (MaterialApp, router, theme mode), router.dart
  design/
    app_tokens.dart    GENERATED — never edit; regenerate with make_theme.py
    theme.dart         ThemeData built from tokens + context extensions
    components/        one file per component, names from components.md
      app_button.dart  app_icon_button.dart  app_card.dart  list_row.dart
      app_text_field.dart  amount_field.dart  chip.dart  segmented_control.dart
      bottom_sheet.dart  top_bar.dart  tab_bar.dart  balance_hero.dart
      quick_actions.dart  skeleton.dart  empty_state.dart  toast.dart  ...
    motif/             the app's signature motif widget(s)
  features/
    home/  transfer/  cards/  profile/ ...   (each: screens/, widgets/, state/)
  l10n/                .arb files — all strings from day one
assets/  fonts/  images/  lottie/
design/                tokens.json, identity.md, preview.html
```

Suggested packages (keep the list short): `go_router`, `flutter_riverpod` (or
bloc), `phosphor_flutter` (icons), `google_fonts` or bundled font files, `intl`,
`flutter_animate` (small animations), `shimmer` or a custom skeleton,
`fl_chart`, `local_auth`, `flutter_svg`.

## Theme wiring

Expose the palette through a `ThemeExtension` so widgets read roles, not Material
slots, and so light/dark switching animates.

```dart
// design/theme.dart
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'app_tokens.dart';

class AppPalette extends ThemeExtension<AppPalette> {
  const AppPalette(this.c);
  final AppColors c;
  @override
  AppPalette copyWith({AppColors? c}) => AppPalette(c ?? this.c);
  @override
  AppPalette lerp(ThemeExtension<AppPalette>? other, double t) =>
      t < 0.5 ? this : (other as AppPalette? ?? this);
}

extension AppThemeX on BuildContext {
  AppColors get colors => Theme.of(this).extension<AppPalette>()!.c;
  bool get reduceMotion => MediaQuery.of(this).disableAnimations;
  double get screenPadding => MediaQuery.sizeOf(this).width >= AppSize.wideBreakpoint
      ? AppSize.screenPaddingWide : AppSize.screenPadding;
}

ThemeData buildTheme(Brightness b) {
  final c = b == Brightness.dark ? AppColors.dark : AppColors.light;
  return ThemeData(
    useMaterial3: true,
    brightness: b,
    fontFamily: AppType.fontFamily,
    scaffoldBackgroundColor: c.bg,
    splashFactory: NoSplash.splashFactory,      // we use our own press feedback
    highlightColor: Colors.transparent,
    colorScheme: ColorScheme.fromSeed(seedColor: c.brand, brightness: b).copyWith(
      primary: c.brand, onPrimary: c.onBrand, surface: c.surface,
      onSurface: c.text, error: c.danger, outline: c.borderStrong),
    textTheme: TextTheme(
      displaySmall: AppType.display, headlineLarge: AppType.h1,
      headlineSmall: AppType.h2, titleLarge: AppType.h3, titleMedium: AppType.title,
      bodyLarge: AppType.body, bodyMedium: AppType.bodySm,
      labelLarge: AppType.label, bodySmall: AppType.caption,
    ).apply(bodyColor: c.text, displayColor: c.text),
    dividerTheme: DividerThemeData(color: c.border, thickness: 1, space: 1),
    appBarTheme: AppBarTheme(
      backgroundColor: Colors.transparent, elevation: 0, scrolledUnderElevation: 0,
      systemOverlayStyle: b == Brightness.dark
          ? SystemUiOverlayStyle.light : SystemUiOverlayStyle.dark),
    extensions: [AppPalette(c)],
  );
}
```

```dart
// app/app.dart
MaterialApp.router(
  theme: buildTheme(Brightness.light),
  darkTheme: buildTheme(Brightness.dark),
  themeMode: themeMode,          // user setting: system / light / dark
  routerConfig: router,
  builder: (context, child) => MediaQuery.withClampedTextScaling(
    maxScaleFactor: 1.3, child: child!),   // layouts are built to hold 130%
);
```

Edge-to-edge: call `SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge)`
and pad with `MediaQuery.viewPaddingOf(context)` / `SafeArea`.

## Component recipes

### Press feedback (used by every tappable)

```dart
class Pressable extends StatefulWidget {
  const Pressable({super.key, required this.child, this.onTap, this.haptic = false, this.label});
  final Widget child; final VoidCallback? onTap; final bool haptic; final String? label;
  @override State<Pressable> createState() => _PressableState();
}
class _PressableState extends State<Pressable> {
  bool _down = false;
  @override
  Widget build(BuildContext context) {
    final enabled = widget.onTap != null;
    return Semantics(
      button: true, enabled: enabled, label: widget.label,
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTapDown: enabled ? (_) => setState(() => _down = true) : null,
        onTapCancel: () => setState(() => _down = false),
        onTapUp: (_) => setState(() => _down = false),
        onTap: enabled ? () { if (widget.haptic) HapticFeedback.lightImpact(); widget.onTap!(); } : null,
        child: AnimatedScale(
          scale: _down ? 0.98 : 1, duration: AppDuration.instant, curve: AppEasing.standard,
          child: AnimatedOpacity(
            opacity: enabled ? 1 : AppOpacity.disabled, duration: AppDuration.fast,
            child: widget.child)),
      ),
    );
  }
}
```

### Button

```dart
enum AppButtonVariant { primary, secondary, outline, ghost, destructive, inverse }
enum AppButtonSize { sm, md, lg }

class AppButton extends StatelessWidget {
  const AppButton(this.label, {super.key, this.onPressed, this.variant = AppButtonVariant.primary,
    this.size = AppButtonSize.lg, this.leading, this.trailing, this.loading = false, this.fullWidth = true});
  final String label; final VoidCallback? onPressed; final AppButtonVariant variant;
  final AppButtonSize size; final IconData? leading, trailing; final bool loading, fullWidth;

  @override
  Widget build(BuildContext context) {
    final c = context.colors;
    final (bg, fg, border) = switch (variant) {
      AppButtonVariant.primary => (c.brand, c.onBrand, null),
      AppButtonVariant.secondary => (c.surfaceRaised, c.text, c.border),
      AppButtonVariant.outline => (Colors.transparent, c.text, c.borderStrong),
      AppButtonVariant.ghost => (Colors.transparent, c.brandText, null),
      AppButtonVariant.destructive => (c.danger, Colors.white, null),
      AppButtonVariant.inverse => (c.text, c.bg, null),
    };
    final h = switch (size) { AppButtonSize.sm => AppSize.buttonSm, AppButtonSize.md => AppSize.buttonMd, _ => AppSize.buttonLg };
    final style = (size == AppButtonSize.lg ? AppType.title : AppType.label).copyWith(color: fg);
    return Pressable(
      haptic: variant == AppButtonVariant.primary,
      onTap: loading ? null : onPressed,
      child: Container(
        height: h, width: fullWidth ? double.infinity : null,
        padding: EdgeInsets.symmetric(horizontal: size == AppButtonSize.sm ? AppSpace.s4 : AppSpace.s6),
        decoration: BoxDecoration(color: bg, borderRadius: BorderRadius.circular(AppRadius.rMd),
          border: border == null ? null : Border.all(color: border)),
        child: Row(mainAxisSize: MainAxisSize.min, mainAxisAlignment: MainAxisAlignment.center, children: [
          if (loading) SizedBox.square(dimension: 20, child: CircularProgressIndicator(strokeWidth: 2, color: fg))
          else ...[
            if (leading != null) ...[Icon(leading, size: 20, color: fg), const SizedBox(width: AppSpace.s2)],
            Flexible(child: Text(label, style: style, maxLines: 1, overflow: TextOverflow.ellipsis)),
            if (trailing != null) ...[const SizedBox(width: AppSpace.s2), Icon(trailing, size: 20, color: fg)],
          ],
        ]),
      ),
    );
  }
}
```

### Signature headline (one bold keyword)

```dart
/// Headline('Your *Challenges*') → "Your" regular, "Challenges" semibold.
class Headline extends StatelessWidget {
  const Headline(this.text, {super.key, this.style = AppType.h1});
  final String text; final TextStyle style;
  @override
  Widget build(BuildContext context) {
    final parts = text.split('*');
    return Text.rich(TextSpan(children: [
      for (var i = 0; i < parts.length; i++)
        TextSpan(text: parts[i], style: i.isOdd ? const TextStyle(fontWeight: FontWeight.w600) : null),
    ]), style: style.copyWith(color: context.colors.text));
  }
}
```

### Amount with muted decimals

```dart
class Amount extends StatelessWidget {
  const Amount(this.value, {super.key, required this.currency, this.masked = false, this.style = AppType.numeralXL, this.decimals = 2});
  final num value; final String currency; final bool masked; final TextStyle style; final int decimals;
  @override
  Widget build(BuildContext context) {
    final c = context.colors;
    final f = NumberFormat.decimalPatternDigits(locale: Localizations.localeOf(context).toString(), decimalDigits: decimals).format(value); // package:intl
    final sep = decimals > 0 ? f.length - decimals - 1 : f.length;
    final small = style.copyWith(fontSize: style.fontSize! * 0.55, fontWeight: FontWeight.w400, color: c.textSubtle, letterSpacing: 0);
    return Semantics(
      label: masked ? 'Balance hidden' : '$f $currency', excludeSemantics: true,
      child: FittedBox(fit: BoxFit.scaleDown, alignment: AlignmentDirectional.centerStart,
        child: Text.rich(TextSpan(style: style.copyWith(color: c.text), children: masked
          ? [const TextSpan(text: '••••••')]
          : [TextSpan(text: f.substring(0, sep)), TextSpan(text: '${f.substring(sep)} $currency', style: small)]))),
    );
  }
}
```

### Card and ListRow

```dart
class AppCard extends StatelessWidget {
  const AppCard({super.key, required this.child, this.onTap, this.color, this.padding = const EdgeInsets.all(AppSpace.s5), this.radius = AppRadius.rLg, this.outlined = false});
  final Widget child; final VoidCallback? onTap; final Color? color; final EdgeInsets padding; final double radius; final bool outlined;
  @override
  Widget build(BuildContext context) {
    final c = context.colors;
    final box = Container(padding: padding,
      decoration: BoxDecoration(color: color ?? (outlined ? null : c.surface),
        borderRadius: BorderRadius.circular(radius), border: outlined ? Border.all(color: c.border) : null),
      child: child);
    return onTap == null ? box : Pressable(onTap: onTap, child: box);
  }
}

class ListRow extends StatelessWidget {
  const ListRow({super.key, required this.title, this.subtitle, this.leading, this.trailing, this.onTap});
  final String title; final String? subtitle; final Widget? leading, trailing; final VoidCallback? onTap;
  @override
  Widget build(BuildContext context) {
    final c = context.colors;
    return Pressable(onTap: onTap, child: ConstrainedBox(
      constraints: BoxConstraints(minHeight: subtitle == null ? AppSize.rowSingle : AppSize.rowDouble),
      child: Row(children: [
        if (leading != null) ...[leading!, const SizedBox(width: AppSpace.s3)],
        Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisAlignment: MainAxisAlignment.center, children: [
          Text(title, style: AppType.title.copyWith(color: c.text), maxLines: 1, overflow: TextOverflow.ellipsis),
          if (subtitle != null) Text(subtitle!, style: AppType.bodySm.copyWith(color: c.textMuted), maxLines: 1, overflow: TextOverflow.ellipsis),
        ])),
        if (trailing != null) ...[const SizedBox(width: AppSpace.s3), trailing!],
      ])));
  }
}
```

### Bottom sheet

```dart
Future<T?> showAppSheet<T>(BuildContext context, {required WidgetBuilder builder, String? title}) {
  final c = context.colors;
  return showModalBottomSheet<T>(
    context: context, isScrollControlled: true, useSafeArea: true,
    backgroundColor: c.surfaceRaised, barrierColor: c.scrim, showDragHandle: true,
    shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(AppRadius.rXl))),
    builder: (ctx) => Padding(
      padding: EdgeInsets.fromLTRB(AppSpace.s5, 0, AppSpace.s5, AppSpace.s4 + MediaQuery.viewInsetsOf(ctx).bottom),
      child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
        if (title != null) Padding(padding: const EdgeInsets.only(bottom: AppSpace.s4), child: Headline(title, style: AppType.h2)),
        Flexible(child: builder(ctx)),
      ])));
}
```

### Screen scaffold with pinned primary action

```dart
class FlowScaffold extends StatelessWidget {
  const FlowScaffold({super.key, required this.title, required this.body, this.primary, this.topBar});
  final String title; final Widget body; final Widget? primary; final PreferredSizeWidget? topBar;
  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: topBar,
    body: SafeArea(child: Padding(
      padding: EdgeInsets.symmetric(horizontal: context.screenPadding),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        const SizedBox(height: AppSpace.s4),
        Headline(title),
        const SizedBox(height: AppSpace.s5),
        Expanded(child: SingleChildScrollView(child: body)),
        if (primary != null) Padding(padding: const EdgeInsets.symmetric(vertical: AppSpace.s4), child: primary),
      ]))),
  );   // Scaffold.resizeToAvoidBottomInset (default true) keeps the button above the keyboard
}
```

## Platform checklist (Flutter)

- Haptics: `HapticFeedback.selectionClick / lightImpact / mediumImpact`; for
  success/error patterns use the `haptic_feedback` package.
- Reduce motion: check `context.reduceMotion` and swap to fades.
- Blur: `BackdropFilter(filter: ImageFilter.blur(sigmaX: 22, sigmaY: 22))` clipped
  with `ClipRRect`; wrap in `RepaintBoundary`; solid fallback on low-end devices.
- Lists: `ListView.builder` / slivers; `SliverAppBar` or a custom sliver for the
  collapsing large title.
- Text scale is clamped to 1.3 in `app.dart`; use `minHeight` constraints, never
  fixed heights around text.
- Semantics: `Semantics(label:, button:, value:)`, `MergeSemantics` for rows,
  `ExcludeSemantics` for decoration, `SemanticsService.announce` for async results.
- Localisation: `flutter_localizations` + `intl`; `Directionality`-aware paddings
  (`EdgeInsetsDirectional`, `AlignmentDirectional`).
- Hide content in app switcher: `FLAG_SECURE` on Android (e.g.
  `flutter_windowmanager`), a privacy overlay on iOS `inactive` lifecycle.
- Golden tests for each component in light and dark at 360×640 and 430×932.
