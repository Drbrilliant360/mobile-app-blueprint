# React Native / Expo recipe

How to wire the blueprint into a React Native app (Expo, TypeScript). Tokens come
from the generated `tokens.ts`.

## Project structure

```
app/                         expo-router routes
  _layout.tsx                providers: theme, safe area, gesture handler, query
  (tabs)/_layout.tsx         custom TabBar
  (tabs)/index.tsx           home
  transfer/                  modal flow (presentation: 'modal')
src/
  design/
    tokens.ts                GENERATED — never edit; regenerate with make_theme.py
    theme.tsx                ThemeProvider, useTheme(), text styles
    components/              one file per component, names from components.md
      Button.tsx  IconButton.tsx  Card.tsx  ListRow.tsx  TextField.tsx
      AmountField.tsx  Chip.tsx  SegmentedControl.tsx  Sheet.tsx  TopBar.tsx
      TabBar.tsx  BalanceHero.tsx  QuickActions.tsx  Skeleton.tsx
      EmptyState.tsx  Toast.tsx  Headline.tsx  Amount.tsx ...
    motif/                   the app's signature motif
  features/                  home/ transfer/ cards/ profile/ (screens, hooks, api)
  i18n/                      locale JSON — all strings from day one
assets/  fonts/  images/
design/                      tokens.json, identity.md, preview.html
```

Suggested packages: `expo-router`, `react-native-reanimated`,
`react-native-gesture-handler`, `react-native-safe-area-context`,
`@gorhom/bottom-sheet`, `phosphor-react-native` (icons), `expo-font`,
`expo-haptics`, `expo-blur`, `expo-local-authentication`, `react-native-svg`,
`@shopify/flash-list`, `i18next` + `expo-localization`, a chart library built on
SVG/Skia.

## Theme wiring

```tsx
// src/design/theme.tsx
import React, { createContext, useContext, useMemo } from 'react';
import { TextStyle, useColorScheme, useWindowDimensions } from 'react-native';
import { tokens, Palette, ThemeMode, TypeRole, defaultMode } from './tokens';

type Theme = {
  mode: ThemeMode;
  colors: Palette;
  space: typeof tokens.space;
  radius: typeof tokens.radius;
  size: typeof tokens.size;
  duration: typeof tokens.duration;
  type: Record<TypeRole, TextStyle>;
  screenPadding: number;
};

const fontFor = (w: number) =>           // map weights to loaded font files
  w >= 600 ? 'Inter-SemiBold' : w >= 500 ? 'Inter-Medium' : 'Inter-Regular';

const type = Object.fromEntries(
  Object.entries(tokens.type).map(([k, t]) => [k, {
    fontFamily: fontFor(t.weight), fontSize: t.size, lineHeight: t.lineHeight,
    letterSpacing: t.letterSpacing, fontVariant: ['tabular-nums'],
    textTransform: t.uppercase ? 'uppercase' : 'none',
  } as TextStyle]),
) as Record<TypeRole, TextStyle>;

const Ctx = createContext<Theme | null>(null);

export function ThemeProvider({ preference = 'system', children }:
  { preference?: 'system' | ThemeMode; children: React.ReactNode }) {
  const system = useColorScheme();
  const { width } = useWindowDimensions();
  const mode: ThemeMode = preference === 'system' ? (system ?? defaultMode) : preference;
  const value = useMemo<Theme>(() => ({
    mode, colors: tokens.color[mode], space: tokens.space, radius: tokens.radius,
    size: tokens.size, duration: tokens.duration, type,
    screenPadding: width >= tokens.size.wideBreakpoint
      ? tokens.size.screenPaddingWide : tokens.size.screenPadding,
  }), [mode, width]);
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export const useTheme = () => {
  const t = useContext(Ctx);
  if (!t) throw new Error('useTheme must be used inside ThemeProvider');
  return t;
};
```

Wrap the app in `GestureHandlerRootView` → `SafeAreaProvider` → `ThemeProvider`
→ `BottomSheetModalProvider`. Set `StatusBar` style from `mode`. Load fonts with
`expo-font` before hiding the splash screen. Cap text scaling on `Text` and
`TextInput` with `maxFontSizeMultiplier={1.3}` (set once in a wrapped `AppText`).

## Component recipes

### Press feedback

```tsx
// src/design/components/Pressable.tsx
import React from 'react';
import { Pressable as RNPressable, PressableProps, StyleProp, ViewStyle } from 'react-native';
import Animated, { useAnimatedStyle, useSharedValue, withSpring, withTiming } from 'react-native-reanimated';
import * as Haptics from 'expo-haptics';
import { tokens } from '../tokens';

const APressable = Animated.createAnimatedComponent(RNPressable);

export function Pressable({ haptic, style, onPress, disabled, children, ...rest }:
  PressableProps & { haptic?: boolean; style?: StyleProp<ViewStyle> }) {
  const s = useSharedValue(1);
  const a = useAnimatedStyle(() => ({ transform: [{ scale: s.value }] }));
  return (
    <APressable
      accessibilityRole="button" accessibilityState={{ disabled: !!disabled }}
      hitSlop={8} disabled={disabled}
      onPressIn={() => { s.value = withTiming(0.98, { duration: tokens.duration.instant }); }}
      onPressOut={() => { s.value = withSpring(1, tokens.spring.spring); }}
      onPress={(e) => { if (haptic) Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light); onPress?.(e); }}
      style={[a, disabled && { opacity: tokens.opacity.disabled }, style]} {...rest}>
      {children}
    </APressable>
  );
}
```

### Button

```tsx
import React from 'react';
import { ActivityIndicator, Text, View } from 'react-native';
import { useTheme } from '../theme';
import { Pressable } from './Pressable';

type Variant = 'primary' | 'secondary' | 'outline' | 'ghost' | 'destructive' | 'inverse';
type Props = {
  label: string; onPress?: () => void; variant?: Variant; size?: 'sm' | 'md' | 'lg';
  leading?: React.ReactNode; trailing?: React.ReactNode;
  loading?: boolean; disabled?: boolean; fullWidth?: boolean;
};

export function Button({ label, onPress, variant = 'primary', size = 'lg', leading, trailing,
  loading, disabled, fullWidth = true }: Props) {
  const { colors: c, radius, size: sz, space, type } = useTheme();
  const v = {
    primary: { bg: c.brand, fg: c.onBrand, border: undefined },
    secondary: { bg: c.surfaceRaised, fg: c.text, border: c.border },
    outline: { bg: 'transparent', fg: c.text, border: c.borderStrong },
    ghost: { bg: 'transparent', fg: c.brandText, border: undefined },
    destructive: { bg: c.danger, fg: '#FFFFFF', border: undefined },
    inverse: { bg: c.text, fg: c.bg, border: undefined },
  }[variant];
  const height = { sm: sz.buttonSm, md: sz.buttonMd, lg: sz.buttonLg }[size];
  return (
    <Pressable haptic={variant === 'primary'} onPress={onPress} disabled={disabled || loading}
      accessibilityLabel={label} accessibilityState={{ busy: !!loading, disabled: !!disabled }}
      style={{
        height, alignSelf: fullWidth ? 'stretch' : 'flex-start', flexDirection: 'row',
        alignItems: 'center', justifyContent: 'center', gap: space.s2,
        paddingHorizontal: size === 'sm' ? space.s4 : space.s6, borderRadius: radius.rMd,
        backgroundColor: v.bg, borderWidth: v.border ? 1 : 0, borderColor: v.border,
      }}>
      {loading ? <ActivityIndicator color={v.fg} /> : (
        <>
          {leading}
          <Text numberOfLines={1} maxFontSizeMultiplier={1.3}
            style={[size === 'lg' ? type.title : type.label, { color: v.fg }]}>{label}</Text>
          {trailing}
        </>
      )}
    </Pressable>
  );
}
```

### Signature headline and Amount

```tsx
/** <Headline>Your *Challenges*</Headline> → one bold keyword */
export function Headline({ children, role = 'h1' }: { children: string; role?: 'display' | 'h1' | 'h2' }) {
  const { colors, type } = useTheme();
  return (
    <Text accessibilityRole="header" maxFontSizeMultiplier={1.3} style={[type[role], { color: colors.text }]}>
      {children.split('*').map((p, i) =>
        i % 2 ? <Text key={i} style={{ fontFamily: 'Inter-SemiBold' }}>{p}</Text> : p)}
    </Text>
  );
}

export function Amount({ value, currency, masked, decimals = 2, locale }:
  { value: number; currency: string; masked?: boolean; decimals?: number; locale?: string }) {
  const { colors, type } = useTheme();
  const f = new Intl.NumberFormat(locale, { minimumFractionDigits: decimals, maximumFractionDigits: decimals }).format(value);
  const cut = decimals > 0 ? f.length - decimals - 1 : f.length;
  return (
    <Text accessible accessibilityLabel={masked ? 'Balance hidden' : `${f} ${currency}`}
      numberOfLines={1} adjustsFontSizeToFit minimumFontScale={0.64}
      style={[type.numeralXL, { color: colors.text }]}>
      {masked ? '••••••' : (
        <>
          {f.slice(0, cut)}
          <Text style={{ fontSize: type.numeralXL.fontSize! * 0.55, color: colors.textSubtle, fontFamily: 'Inter-Regular', letterSpacing: 0 }}>
            {f.slice(cut)} {currency}
          </Text>
        </>
      )}
    </Text>
  );
}
```

### Card and ListRow

```tsx
export function Card({ children, onPress, tone = 'plain', padding }:
  { children: React.ReactNode; onPress?: () => void; tone?: 'plain' | 'outlined' | 'tinted' | 'brand'; padding?: number }) {
  const { colors: c, radius, space } = useTheme();
  const style = {
    padding: padding ?? space.s5, borderRadius: radius.rLg,
    backgroundColor: { plain: c.surface, outlined: 'transparent', tinted: c.brandSoft, brand: c.brand }[tone],
    borderWidth: tone === 'outlined' ? 1 : 0, borderColor: c.border,
  } as const;
  return onPress ? <Pressable onPress={onPress} style={style}>{children}</Pressable> : <View style={style}>{children}</View>;
}

export function ListRow({ title, subtitle, leading, trailing, onPress }:
  { title: string; subtitle?: string; leading?: React.ReactNode; trailing?: React.ReactNode; onPress?: () => void }) {
  const { colors: c, size, space, type } = useTheme();
  return (
    <Pressable onPress={onPress} disabled={!onPress}
      style={{ minHeight: subtitle ? size.rowDouble : size.rowSingle, flexDirection: 'row', alignItems: 'center', gap: space.s3, opacity: 1 }}>
      {leading}
      <View style={{ flex: 1 }}>
        <Text numberOfLines={1} style={[type.title, { color: c.text }]}>{title}</Text>
        {subtitle ? <Text numberOfLines={1} style={[type.bodySm, { color: c.textMuted }]}>{subtitle}</Text> : null}
      </View>
      {trailing}
    </Pressable>
  );
}
```

### Bottom sheet

Use `@gorhom/bottom-sheet`'s `BottomSheetModal` with: `enableDynamicSizing`,
`backgroundStyle={{ backgroundColor: colors.surfaceRaised, borderTopLeftRadius: radius.rXl, borderTopRightRadius: radius.rXl }}`,
`handleIndicatorStyle={{ backgroundColor: colors.borderStrong, width: 36, height: 4 }}`,
a `BottomSheetBackdrop` with `opacity={tokens.opacity.scrim}` and
`pressBehavior="close"`, `keyboardBehavior="interactive"`, and content padded
`space.s5` horizontally plus the bottom safe-area inset.

### Flow screen with pinned primary action

```tsx
export function FlowScreen({ title, children, primary }:
  { title: string; children: React.ReactNode; primary?: React.ReactNode }) {
  const { colors, space, screenPadding } = useTheme();
  const insets = useSafeAreaInsets();
  return (
    <KeyboardAvoidingView behavior={Platform.OS === 'ios' ? 'padding' : undefined}
      style={{ flex: 1, backgroundColor: colors.bg }}>
      <ScrollView keyboardShouldPersistTaps="handled"
        contentContainerStyle={{ paddingHorizontal: screenPadding, paddingTop: space.s4, gap: space.s5 }}>
        <Headline>{title}</Headline>
        {children}
      </ScrollView>
      {primary ? (
        <View style={{ paddingHorizontal: screenPadding, paddingTop: space.s3, paddingBottom: insets.bottom + space.s4 }}>
          {primary}
        </View>
      ) : null}
    </KeyboardAvoidingView>
  );
}
```

## Platform checklist (React Native)

- Animations run on the UI thread with Reanimated; durations and springs from
  `tokens.duration` / `tokens.spring`; easing via
  `Easing.bezier(...tokens.easing.standard)`.
- Reduce motion: `useReducedMotion()` from Reanimated → swap to fades.
- Haptics: `expo-haptics` — `selectionAsync`, `impactAsync(Light|Medium)`,
  `notificationAsync(Success|Warning|Error)`.
- Blur: `expo-blur` `BlurView` (intensity ~40) with `colors.glass` overlay; solid
  fallback on low-end Android.
- Lists: `FlashList` with `estimatedItemSize`; sticky section headers for dates.
- Accessibility: `accessibilityRole`, `accessibilityLabel`, `accessibilityState`,
  `accessible` to merge a row; `AccessibilityInfo.announceForAccessibility` for
  async results; `importantForAccessibility="no"` on decoration.
- Android edge-to-edge and predictive back enabled; iOS swipe-back kept
  (`gestureEnabled`).
- RTL: use `start`/`end` style props (`paddingStart`, `marginEnd`) and
  `I18nManager`.
- Hide content in app switcher: `expo-screen-capture` (`preventScreenCaptureAsync`)
  on sensitive screens plus a privacy overlay on `AppState` `inactive`.
- No inline hex/px: an ESLint rule (`react-native/no-color-literals`,
  `no-inline-styles` where practical) keeps screens on tokens.
