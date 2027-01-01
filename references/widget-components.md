# MD3 Expressive Component Kit for `/lumi-widget`

Copy-ready, **zero-dependency** HTML/CSS/JS component recipes inspired by [next.md3.io](https://next.md3.io/). Pick only the primitives your topic needs — never bloat a widget with unused components.

All recipes assume the color, shape, and motion tokens defined in [widget-guidelines.md](./widget-guidelines.md) and use CSS logical properties for automatic RTL/LTR mirroring.

---

Read [the motion matrix](widget/DESIGN.md) first. Inline [motion.css](widget/motion.css) after these styles and [motion.js](widget/motion.js) after the controls. Use native buttons with class `.btn` or `.icon-btn`, optional `data-shape="square"`, and `aria-pressed` only for toggles. Keep the same DOM nodes across state changes.

| data-size | Height | Round | Square | Pressed |
|---|---:|---:|---:|---:|
| xs | 32 | 16 | 12 | 8 |
| s (default) | 40 | 20 | 12 | 8 |
| m | 56 | 28 | 16 | 12 |
| l | 96 | 48 | 28 | 16 |
| xl | 136 | 68 | 28 | 16 |

## 1. Connected Button Group *(Replaces Deprecated Segmented Button)*

Use for mode switching, single-choice toggles, or playback controls (`2px` gap, press widens the item 15% while adjacent items yield).

```html
<div class="m3-btn-group" role="group" aria-label="انتخاب حالت">
  <button class="m3-btn-group__item" aria-pressed="true" type="button">حالت اول</button>
  <button class="m3-btn-group__item" aria-pressed="false" type="button">حالت دوم</button>
  <button class="m3-btn-group__item" aria-pressed="false" type="button">حالت سوم</button>
</div>
```

```css
.m3-btn-group {
  display: inline-flex;
  gap: 2px;
  max-width: 100%;
}
.m3-btn-group__item {
  flex: 1 1 auto;
  min-height: 44px;
  padding-inline: 16px;
  border: 0;
  font-family: inherit; font-weight: 700; font-size: 0.9rem; line-height: 1;
  cursor: pointer;
  background: var(--md-sys-color-surface-container-high);
  color: var(--md-sys-color-on-surface-variant);

  transition: background-color var(--md-sys-motion-spring-default-effects-duration) var(--md-sys-motion-spring-default-effects),
      color var(--md-sys-motion-spring-default-effects-duration) var(--md-sys-motion-spring-default-effects);
}
.m3-btn-group__item:hover {
  background: color-mix(in srgb, var(--md-sys-color-on-surface) 8%, var(--md-sys-color-surface-container-high));
}
.m3-btn-group__item[aria-pressed="true"],
.m3-btn-group__item[aria-selected="true"] {
  background: var(--md-sys-color-primary);
  color: var(--md-sys-color-on-primary);
}
```

---

## 2. Split Button (Primary Action + Preset Menu)

Pair two standard button shapes with a `2px` gap. Great for «Run / Reset» paired with a preset selector.

```html
<div class="m3-split">
  <button class="m3-split__lead" type="button" id="runAction">اجرا</button>
  <button class="m3-split__trail" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="presetMenu" aria-label="پیش‌تنظیم‌ها">
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">
      <path d="M4 6l4 4 4-4" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
  </button>
  <div class="m3-menu" id="presetMenu" role="menu" hidden>
    <button class="m3-menu__item" role="menuitem" type="button">حالت کوچک</button>
    <button class="m3-menu__item" role="menuitem" type="button">حالت بزرگ</button>
  </div>
</div>
```

```css
.m3-split { position: relative; display: inline-flex; gap: 2px; }
.m3-split__lead, .m3-split__trail {
  min-height: 44px;
  border: 0;
  cursor: pointer;
  font-family: inherit; font-weight: 700; font-size: 0.9rem; line-height: 1;
  background: var(--md-sys-color-primary-container);
  color: var(--md-sys-color-on-primary-container);
  transition: background-color var(--md-sys-motion-spring-default-effects-duration) var(--md-sys-motion-spring-default-effects);
}
.m3-split__lead {
  padding-inline: 18px 14px;
}
.m3-split__trail {
  min-width: 44px;
}
.m3-menu {
  position: absolute; top: calc(100% + 6px); inset-inline-end: 0; z-index: 20;
  min-width: 180px; padding: 6px;
  border-radius: var(--md-sys-shape-corner-lg, 16px);
  background: var(--md-sys-color-surface-container-highest);
  border: 1px solid var(--md-sys-color-outline-variant);
  box-shadow: 0 8px 24px color-mix(in srgb, var(--md-sys-color-scrim, #10161F) 16%, transparent);
  display: grid; gap: 2px;
}
.m3-menu[hidden] { display: none; }
.m3-menu__item {
  text-align: start; border: 0; background: transparent; color: var(--md-sys-color-on-surface);
  padding: 10px 12px; border-radius: 10px; font-family: inherit; font-weight: 600; font-size: 0.88rem; line-height: 1.2; cursor: pointer;
}
.m3-menu__item:hover { background: color-mix(in srgb, var(--md-sys-color-on-surface) 8%, transparent); }
```

---

## 3. Expressive Thick Slider (`standard` & `centered`)

Thick rounded track (`18px`) with active fill driven by `--pct` (0–100%), vertical pill-bar handle (`6px × 38px` with gap halo), optional stop ticks, and live value bubble.

```html
<div class="m3-slider-wrap" style="--pct: 60%;">
  <div class="m3-slider-head">
    <label for="paramSlider">مقدار پارامتر</label>
    <output class="m3-value-pill bidi-ltr" for="paramSlider">60</output>
  </div>
  <input class="m3-slider" id="paramSlider" type="range" min="0" max="100" value="60">
</div>
```

```css
.m3-slider {
  -webkit-appearance: none; appearance: none;
  width: 100%; height: 20px; margin: 10px 0;
  border-radius: 9999px;
  background: linear-gradient(
    to inline-end,
    var(--md-sys-color-primary) 0%,
    var(--md-sys-color-primary) var(--pct, 50%),
    var(--md-sys-color-surface-container-highest) var(--pct, 50%),
    var(--md-sys-color-surface-container-highest) 100%
  );
  cursor: pointer;
}
/* Fallback for browsers without `to inline-end`: set background gradient direction via [dir] */
[dir="ltr"] .m3-slider {
  background: linear-gradient(to right, var(--md-sys-color-primary) var(--pct, 50%), var(--md-sys-color-surface-container-highest) var(--pct, 50%));
}
[dir="rtl"] .m3-slider {
  background: linear-gradient(to left, var(--md-sys-color-primary) var(--pct, 50%), var(--md-sys-color-surface-container-highest) var(--pct, 50%));
}
.m3-slider::-webkit-slider-thumb {
  -webkit-appearance: none; appearance: none;
  width: 8px; height: 38px;
  border-radius: 9999px;
  background: var(--md-sys-color-primary);
  box-shadow: 0 0 0 4px var(--md-sys-color-surface-container-low);
}

.m3-slider::-moz-range-thumb {
  width: 8px; height: 38px; border: 0; border-radius: 9999px;
  background: var(--md-sys-color-primary);
  box-shadow: 0 0 0 4px var(--md-sys-color-surface-container-low);
}
```

For a **Centered Slider** (e.g., `-100` to `+100`), fill between `50%` and `var(--pct)` using `min(50%, var(--pct))` and `max(50%, var(--pct))`.

---

## 4. Wavy Progress Indicator (Determinate Mastery / Step Bar)

Uses a lightweight inline SVG sine wave clipped to the active progress width, paired with a flat remaining track.

```html
<div class="m3-wavy" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="65" style="--progress: 65%;">
  <div class="m3-wavy__active">
    <svg viewBox="0 0 240 14" preserveAspectRatio="none" aria-hidden="true">
      <path d="M0 7 Q10 1 20 7 T40 7 T60 7 T80 7 T100 7 T120 7 T140 7 T160 7 T180 7 T200 7 T220 7 T240 7"
            fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
    </svg>
  </div>
  <div class="m3-wavy__track"></div>
</div>
```

```css
.m3-wavy { display: flex; align-items: center; gap: 6px; height: 14px; }
.m3-wavy__active {
  width: var(--progress, 50%); min-width: 14px; height: 14px; overflow: hidden;
  color: var(--md-sys-color-primary);
}
.m3-wavy__active svg { width: 240px; height: 14px; display: block; }
.m3-wavy__track {
  flex: 1; height: 4px; border-radius: 9999px;
  background: var(--md-sys-color-surface-container-highest);
}
```

---

## 5. Cards (`filled`, `elevated`, `outlined`)

```css
.m3-card {
  border-radius: var(--md-sys-shape-corner-xl, 28px);
  padding: 20px;
  display: grid;
  gap: 14px;
}
.m3-card--filled { background: var(--md-sys-color-surface-container-low); }
.m3-card--tonal { background: var(--md-sys-color-surface-container); }
.m3-card--outlined {
  background: var(--md-sys-color-surface-container-lowest);
  border: 1px solid var(--md-sys-color-outline-variant);
}
.m3-card--elevated {
  background: var(--md-sys-color-surface-container-low);
  box-shadow: 0 2px 10px color-mix(in srgb, var(--md-sys-color-scrim, #10161F) 10%, transparent);
}
```

---

## 6. Chips (`assist`, `filter`, `suggestion`)

Filter chips toggle `aria-pressed="true"`, morphing corner radius and showing a leading checkmark.

```css
.m3-chip {
  display: inline-flex; align-items: center; gap: 6px;
  min-height: 44px; padding-inline: 14px;
  border-radius: var(--md-sys-shape-corner-sm, 8px);
  border: 1px solid var(--md-sys-color-outline-variant);
  background: transparent; color: var(--md-sys-color-on-surface-variant);
  font-family: inherit; font-weight: 700; font-size: 0.84rem; line-height: 1; cursor: pointer;
  transition: background-color var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects),
      color var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects),
      border-color var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects);
}
.m3-chip:focus-visible {
  outline: 2px solid var(--md-sys-color-primary);
  outline-offset: 2px;
}
.m3-chip[aria-pressed="true"] {
  background: var(--md-sys-color-secondary-container);
  color: var(--md-sys-color-on-secondary-container);
  border-color: transparent;
  border-radius: 22px;
}
.m3-chip--assist {
  background: var(--md-sys-color-surface-container-high);
  border-color: transparent;
  color: var(--md-sys-color-on-surface);
  border-radius: 22px;
  cursor: default;
}
```

---

## 7. MD3 Expressive Switch (With Thumb Icon)

```html
<button class="m3-switch" role="switch" aria-checked="false" type="button">
  <span class="m3-switch__label">ورودی A</span>
  <span class="m3-switch__track" aria-hidden="true">
    <span class="m3-switch__thumb">
      <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">
        <path d="M3.5 8.5l3 3 6-7" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
    </span>
  </span>
</button>
```

```css
.m3-switch {
  display: inline-flex; align-items: center; justify-content: space-between; gap: 12px;
  border: 0; background: transparent; color: var(--md-sys-color-on-surface);
  font-family: inherit; font-weight: 700; font-size: 0.92rem; line-height: 1.2; cursor: pointer; min-height: 44px; padding: 0;
}
.m3-switch__track {
  width: 52px; height: 32px; padding: 4px; border-radius: 9999px;
  background: var(--md-sys-color-surface-container-highest);
  border: 2px solid var(--md-sys-color-outline);
  display: inline-flex; align-items: center;
  transition: background-color var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects),
      border-color var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects);
}
.m3-switch__thumb {
  width: 16px; height: 16px; border-radius: 9999px;
  background: var(--md-sys-color-outline);
  display: grid; place-items: center; font-size: 11px; color: transparent;
  transition: background-color var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects);
}
.m3-switch[aria-checked="true"] .m3-switch__track {
  background: var(--md-sys-color-primary); border-color: var(--md-sys-color-primary);
}
.m3-switch[aria-checked="true"] .m3-switch__thumb {
  width: 24px; height: 24px;
  background: var(--md-sys-color-on-primary);
  color: var(--md-sys-color-primary);
  transform: translateX(16px);
}
[dir="rtl"] .m3-switch[aria-checked="true"] .m3-switch__thumb { transform: translateX(-16px); }
.m3-switch:focus-visible {
  outline: 2px solid var(--md-sys-color-primary);
  outline-offset: 2px;
  border-radius: 8px;
}
.m3-switch__thumb svg { opacity: 0; transform: scale(0.5); transition: opacity var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects); }
.m3-switch[aria-checked="true"] .m3-switch__thumb svg { opacity: 1; transform: scale(1); }
```

---

## 8. Native `<dialog>` Sheet & Snackbar Toast

Use native `<dialog>` (`showModal()` / `close()`) for hints, derivations, or quick checks without cluttering the main canvas, and an ARIA live Snackbar for immediate feedback.

```css
.m3-dialog {
  max-width: min(520px, calc(100vw - 24px));
  width: 100%;
  border: 1px solid var(--md-sys-color-outline-variant);
  border-radius: var(--md-sys-shape-corner-xl, 28px);
  background: var(--md-sys-color-surface-container-high);
  color: var(--md-sys-color-on-surface);
  padding: 22px;
}
.m3-dialog::backdrop { background: color-mix(in srgb, var(--md-sys-color-scrim, #10161F) 44%, transparent); }

.m3-value-pill {
  font-variant-numeric: tabular-nums;
  font-family: var(--font-mono, ui-monospace, monospace);
}

.m3-snackbar {
  position: fixed; inset-block-end: 18px; inset-inline-start: 50%; transform: translateX(-50%) scale(0.95);
  min-width: 260px; max-width: min(520px, calc(100vw - 24px));
  padding: 12px 18px; border-radius: 14px;
  background: var(--md-sys-color-on-surface); color: var(--md-sys-color-surface);
  font-family: inherit; font-weight: 600; font-size: 0.9rem; line-height: 1.4; opacity: 0; pointer-events: none;
  transition: opacity var(--md-sys-motion-spring-fast-effects-duration) var(--md-sys-motion-spring-fast-effects),
      transform var(--md-sys-motion-spring-fast-spatial-duration) var(--md-sys-motion-spring-fast-spatial);
}
[dir="rtl"] .m3-value-pill {
  font-variant-numeric: tabular-nums;
  font-family: var(--font-mono, ui-monospace, monospace);
}

[dir="rtl"] .m3-snackbar { transform: translateX(50%) scale(0.95); }
.m3-snackbar.is-open { opacity: 1; transform: translateX(-50%) scale(1); pointer-events: auto; }
[dir="rtl"] .m3-snackbar.is-open { transform: translateX(50%) scale(1); }
```
