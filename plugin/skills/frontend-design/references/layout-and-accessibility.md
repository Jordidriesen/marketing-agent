# Layout, surfaces and accessibility

> **Values.** Any number in this file is a craft default for a project whose design system and brand kit
> state nothing. Where either states a value, that value wins, and nothing here is quoted as the
> brand's intent. Standards (WCAG criteria, platform behaviour) are not design values and stay.

**Contents**

- Layout
- Surfaces and icons
- Dashboards, product previews and charts
- Accessibility: cite the criterion
- Reporting a review


Additions to `interface-checklist.md` for `frontend-design`. Adapted and rewritten from
jakubkrehel's [better-layout, better-accessibility and better-ui](https://github.com/jakubkrehel/skills)
(MIT), plus selected rules adapted from [dembrandt-skills](https://github.com/dembrandt/dembrandt-skills)
(MIT, Copyright (c) 2026 Dembrandt): repeated components, separators, edges and elevation. This file only holds what the checklist does not already say; it does not repeat its focus,
form, hit-area, alt-text or reduced-motion basics. `interface-checklist.md` stays a pinned copy of
the upstream Vercel guidelines and is not edited.

**Precedence.** The brand kit, then the project's own spacing scale and tokens. The numbers below
apply only where the project has none. A layout finding needs a failure you can show (a clip, an
overlap, a broken mirror, a misread group), not just a different value.

---

## Layout

- **Group with space, not lines.** Space first, background shapes second, separator lines last and
  only where space cannot carry the structure. The gap between groups is at least twice the gap
  inside one (8 px inside means 16 px or more between).
- **Controls look like controls.** Every interactive element has a background shape, border,
  underline or a consistent zone such as a toolbar. A control styled like the static text beside
  it does not read as one.
- **Align to shared edges.** Pick a few alignment edges and put everything on them. One spacing
  step per level of nesting (16 px is a useful default).
- **Order by importance, and keep DOM order.** The most important content sits near the top and
  the leading edge; within a row, identifying content leads and metadata and actions trail. Visual
  order matches source order: no reordering with `order`, `row-reverse` or grid placement.
- **One primary action per view.** Secondary actions go behind a menu past three. Prefer a short
  view that links deeper over one long view that shows everything. (Colour of the primary action:
  `type-and-colour.md`.)
- **Hint at hidden content.** Anything off-screen or collapsed has a visible cue: the next item
  peeking 16 to 32 px past the scroll edge, or a disclosure control.
- **Borderless controls need clearance.** Without a density system, 12 px between adjacent bordered
  or filled controls and 24 px between the visible glyphs of borderless text or icon controls.
  Hit areas never overlap.
- **Inset full-width buttons** from the layout margins (about 16 px on mobile) unless they follow
  platform chrome and account for safe areas.
- **Content bleeds, controls float.** Backgrounds and media run to the viewport edge; controls and
  text stay inside margins and safe areas. `env(safe-area-inset-*)` is zero unless the viewport
  meta has `viewport-fit=cover`. Content scrolls beneath sticky chrome, so set
  `scroll-padding-block-start` to the sticky header height.
- **Hold structure until it breaks.** Breakpoints come from the content, not device presets. Keep
  the expanded layout until it stops fitting, then collapse. Prefer container queries for
  component-level adaptation and test the smallest and largest sizes first.
- **Logical properties for anything that mirrors.** `margin-inline-start`, `padding-inline-end`,
  `inset-inline-start`, `text-align: start`. Physical left and right only for physical geometry
  such as safe-area insets. Relevant here only if a market needs right-to-left; do not add
  mirroring work to an NL, FR, DE or ES site that will not use it.
- **Plan for growth, because translation grows.** Short strings grow proportionally more, so a
  one-word button label is the riskiest text on the page (Dutch and German run long). Size text
  containers with `min-height` and `max-width`, never a fixed `width` or `height`, and let rows
  wrap. Test with one long-string locale. Never park a critical action where resize, zoom or
  scroll can clip it.

### Separators, regions and cause and effect

- **The need for a line grows with distance.** Tightly packed rows separate themselves; the same
  rows at full width or with tall padding need a stripe or hairline or the eye loses its place.
  Pick the lightest device that bridges the gap, in this order: space, a subtle fill, a hairline,
  a boxed region. Set it per size, so a wide table may carry row lines while its compact sidebar
  version drops them. Removing a line means adding space; budget it rather than just deleting.
- **A borderless region needs air.** A card with no border or fill reads as one unit only through
  generous inner padding and a clear gap to its neighbours. Borderless is fine; cramped and
  borderless collapses into one blur.
- **Cause and effect stay close.** What a click produces appears next to the click. A left menu
  that opens content starting at the far right makes the eye cross the screen every time. Anchor
  content to the leading edge of its pane, put the title level with the selected row, and do it
  the same way on every view.

### Repeated components: a fixed slot model

Cards, list rows, KPI tiles, search results and pricing columns are patterns, and the value of a
pattern is rhythm. Treat each as a slot model, not a free container, so content of any length
gives instances that look identical.

- **Every slot has a fixed position,** filled or not. **One slot absorbs the variance** (usually
  the description); all others are fixed or clamped.
- **Pin the anchor** (price, CTA, status, trend) to the same edge in every instance:
  `margin-top: auto` in a column, `margin-left: auto` in a row. Let the grid or flex track stretch
  siblings to equal height; never hard-code a `height` to force it.
- **Reserve or overlay optional slots** (badge, discount, verified tick) so they never push the
  slots after them. Reserve for inline metadata (`min-height` on the row); overlay for markers on
  media (absolute position).
- **Media gets a fixed `aspect-ratio`.** Constrain one image dimension, never both, and protect
  the image from grid or flex stretch. Measure the asset before blaming CSS: padding baked into
  the file moves the ink off-centre.
- **Label and value lists** use a fixed-width label column (grid or table), not a flex row with a
  separator glyph. Values then start on one line.
- **Clamp, then give the full value back.** Multi-line slots clamp to a line count, single-line
  values take an ellipsis with `min-width: 0` on the flex row. The full text stays reachable
  (`title`, a tooltip, or a "read more"). Generated lists with fixed-width columns (navigation,
  table of contents) give every row its full label as `title`, decoded, so `&amp;` never shows.
- **Write to length first.** Give authors a target (for example titles up to 60 characters,
  snippets up to 120) so clamping is a safety net, not the norm, then check the slots against the
  longest-translating locale.
- **A cell that swaps controls by state** (button, then input, then link) keeps one fixed width
  and stretches whatever it holds. A control area keeps one height across states, so the canvas
  beside it never resizes.

### Layout review table

| Pattern | Fix |
|---|---|
| Grid track `1fr` or flex child holding long text or a wide table, overflowing | `minmax(0, 1fr)` on the track, `min-width: 0` on the flex child |
| `width: 100vw` | `width: 100%` (100vw includes the scrollbar) |
| `height: 100vh` on a full-height mobile section | `min-height: 100dvh` |
| Fixed `height` on a box holding text | `min-height`, or `max-height` with `overflow-y: auto` |
| `@media (max-width)` inside a reusable component | `@container` on the parent |
| `container-type: inline-size` on a shrink-to-fit element with no width | Give it a definite width |
| `env(safe-area-inset-*)` with no `viewport-fit=cover` | Add it, or the inset is 0 |
| `float: left` on UI that mirrors | `float: inline-start` |
| Sticky header with no `scroll-padding-block-start` | Set it to the header height |
| Fixed-width button | Content width with `min-width` |

---

## Surfaces and icons

- **Concentric radii.** Where nested surfaces share an even inset, outer radius = inner radius +
  padding + any border width. Past about 24 px of padding, or with asymmetric padding, treat the
  layers as separate surfaces and keep each one's radius token. (Shape lock: `taste.md`
  section 4.)
- **Optical alignment.** Where geometric centring looks off, nudge by eye: 2 px less padding on a
  button's icon side, a play triangle shifted toward its point. Fix asymmetric glyphs in the SVG
  itself.
- **Shadows for elevation, borders for structure.** Where a border exists only to create depth,
  use layered transparent shadows. Keep borders on dividers, separators, table cells, selected
  states and form inputs (an input boundary needs 3:1 non-text contrast). Forced-colours mode
  removes every `box-shadow`, so keep `border: 1px solid transparent` under a shadow ring so an
  edge still draws.
- **A defined edge.** A white card on a near-white ground loses its edge to a soft shadow alone;
  add a 1 px hairline (a grey darker than the shadow's core tone) so border defines and shadow
  lifts. A card whose background shifts on hover needs the same edge, or the shift reads as a
  stray fill: on a flat borderless card, hover with a border or shadow change, not a fill.
- **A thick accent edge and a radius never share a side.** Borders miter, so a 4 px accent on an 8
  px radius tapers and peels away before the corner ends. Use a filled bar or wash that the
  container's radius clips cleanly, or keep that box square.
- **One radius token for every button variant.** Different radii on primary and secondary imply a
  semantic difference that does not exist; the radius is a brand decision, set once.
- **Text shadow is a last nudge,** never a contrast fix: opacity below 0.30, blur 2 to 4 px,
  offset `0 1px` or `0 0`, and only on unpredictable imagery or colours already close to passing.
- **Outline content images** with a 1 px inset outline in pure black or white at 10 percent
  (`oklch(0 0 0 / 0.1)` light, `oklch(1 0 0 / 0.1)` dark), never a tinted neutral or the accent,
  or a coloured fringe shows on the image edge. Skip transparent artwork such as logos.
- **One SVG, recoloured by state.** Icons use `currentColor` and take hover, selected and disabled
  from CSS, never from separate assets. One icon library per surface. Outline is the default
  variant, fill marks the active state. Icon stroke tracks text weight (roughly 1.5 px beside
  weight 400 up to 2.5 px beside 700).
- **Cross-fade a contextual icon swap** (play to pause, copy to copied) on an infrequent state
  change: scale up from small, opacity 0 to 1 and blur to none, with the small-blur and small-element duration tokens, no bounce. A tab icon or
  a row action revealed on hover is high-frequency and does not animate (`motion.md`).

| Pattern | Fix |
|---|---|
| Padded parent and child with the same radius | Outer = inner + padding |
| Card CTAs or prices at different heights across a row | Flexible description slot, `margin-top: auto` on the footer |
| Badge present on some cards and the title shifts | Reserve the row or overlay the badge |
| Different `border-radius` on primary and secondary buttons | One button radius token |
| Heavy coloured left border on a rounded box | Filled accent bar clipped by the radius, or a square box |
| `box-shadow: 0 0 0 1px` ring with no border beside it | `border: 1px solid transparent` |
| Image outline in a palette grey or hex colour | Pure black or white at 10 percent |
| `fill="#..."` or `stroke="#..."` inside an icon SVG | `currentColor` |

---

## Dashboards, product previews and charts

For app screens, dashboards and the product preview inside a hero or feature section. Adapted and
rewritten from Damir Sokolovsky's [unslop](https://github.com/heydamir/unslop) (CC BY 4.0, see
`../LICENSE-unslop.txt`). The brand kit's tokens win wherever they set a value.

- **Quiet chrome, rich moments.** Surfaces, borders, navigation and text stay in the neutral ramp
  and the one accent. Colour, material and detail go into one or two moments of content: the main
  chart, a rendered object the product deals with (a payment card, a receipt, a schedule), real
  product imagery. A dashboard whose background reads as a hue has gone too far; landing pages may
  tint their surfaces further.
- **Real app proportions.** The shell fills the viewport: the sidebar width and the content cap
  come from the design system, with fluid content between them. Never shrink an app into a narrow centred column. A
  preview drawn as a window keeps visible desktop proportions inside its frame.
- **Navigation is the densest part.** Row height and gap come from the design system; icons in one
  column, labels on one line. A section label sits closer to its own items than to the section
  above. Measure the sidebar after every spacing change; it
  is where spacing breaks most often.
- **One main chart.** It is clearly the largest data element, drawn with care. Anything else that
  shows data is smaller and different in kind (a ranked list with thin bars, a short table), never
  a second chart of the same size.
- **One accent per chart.** The current period, the tracked line or the plan that grew gets the
  accent; everything else sits in neutral steps of the ramp. Several hues only when series must be
  told apart, and even then one leads. Muted grid, muted labels (mono where the kit has one),
  sentence-case axis labels.
- **Chart type follows the data.** A trend is a line, a comparison is bars, a share is one stacked
  bar or a list with bars, a single goal is a progress bar.
- **Stat cards are numbers.** A label, a figure and a change with what it compares to (`+12% vs
  last month`). No sparklines, tallies, mini bars or icons added to fill them. A card may hold a
  real-looking object only when it is the very thing its number counts.
- **Vary the sizes.** A row of equal cards with the same content reads as a template. Give the
  grid a rhythm: three or four compact stats above one wide chart, or a wide chart beside a
  narrow list.
- **Mock data looks real.** Plausible names and figures in one format across the screen
  (`€48,210` next to `€124,860`, not `€124,860.40`), with tabular figures. Never `[X]`,
  `123,456` or lorem ipsum in a preview. Showing what the page already claims is not inventing a
  feature; inventing a feature, a customer or a figure is (`taste.md` section 7).
- **The active state** is a small surface step with a hairline highlight, not a gradient or a
  glow. Counts and meta are quiet text, not glowing pills; shortcuts are small keycaps.
- **Mobile simplifies, never zooms.** A dense preview drops rows and columns at phone width; no
  text in it goes below 11 px.

| Pattern | Fix |
|---|---|
| Rainbow, glowing or pill-shaped bars in one series | One accent on the bar that matters, neutral steps for the rest |
| Every chart in shades of the accent | Neutral steps, accent on one thing |
| Sparkline or mini bar in every stat card | The number, its label and its change |
| Two charts of the same size side by side | One main chart and a smaller list or table |
| `+12%!!` or a change with no reference | `+12% vs last month` |
| Greeting headline (`Welcome back, Sam! 👋`) | The page or period as the title (`October 2026`) |

---

## Accessibility: cite the criterion

A finding cites a WCAG 2.2 Level A or AA criterion by number, or a concrete task an
assistive-technology user cannot complete. Anything else (AAA criteria, ARIA practice conventions,
the one-`<h1>` outline, the 44 px and 40 px target sizes) is a recommendation and never `HIGH`.

| Criterion | Rule |
|---|---|
| 1.4.1 Use of colour | Status needs a redundant cue (icon, text or underline) |
| 1.4.3 Contrast (AA) | Text 4.5:1; large text (24 px, or 18.67 px bold) 3:1 |
| 1.4.4 Resize text | Text survives 200 percent resize |
| 1.4.10 Reflow | Reflows at 320 px width with no horizontal scrolling |
| 1.4.11 Non-text contrast | UI boundaries, states and meaningful graphics 3:1 |
| 2.2.2 Pause, stop, hide | Anything moving or updating over 5 seconds has a pause control |
| 2.4.11 Focus not obscured | A focused element is never fully hidden behind sticky chrome |
| 2.5.7 Dragging movements | Every drag has a single-pointer alternative |
| 2.5.8 Target size (AA) | At least 24 by 24 CSS px, or an exception; aim for 44 px on touch |

### Beyond the checklist

- **Native first.** Do not use ARIA when a native element exists; when unsure, remove ARIA rather
  than add it. A real link supports Cmd, Ctrl and middle click.
- **Disabled means unavailable.** Use native `disabled` for genuinely unavailable controls.
  `aria-disabled="true"` only when the control must stay focusable; then block pointer, keyboard
  and form behaviour in code and style the state. A tooltip on a natively disabled control never
  shows, so put the text beside it.
- **Keyboard order.** Only `tabindex="0"` (join the order) and `tabindex="-1"` (programmatic
  focus); never a positive value. Composite widgets use roving tabindex.
- **Dialogs.** Prefer `<dialog>` opened with `showModal()`. A custom overlay sets `inert` on the
  background plus `role="dialog"` and `aria-modal="true"`. Either way, move focus in on open and
  return it to the trigger on close.
- **Client-side route changes** reset nothing: update `document.title` and move focus to the new
  view's `<h1>` or `<main>`.
- **Errors that announce.** Validate on submit; never disable submit until the form is valid. Mark
  failing fields `aria-invalid="true"`, point `aria-describedby` at the inline error, focus the
  first invalid field.
- **Live regions.** `aria-describedby` for field-specific validation; a polite `role="status"` for
  non-urgent updates (toasts, result counts); `role="alert"` only for urgent errors not tied to a
  control. A repeated polite announcement needs a stable empty region rendered before its text
  updates. A toast carrying an action or an error stays until dismissed.
- **Accessible names.** Visible label text appears in the accessible name, so `aria-label` begins
  with it. `aria-hidden` never goes on a focusable element or an ancestor of one.
- **Alt text by purpose.** Decorative `alt=""`; informative describes the meaning; functional
  describes the action, not the picture.
- **Structure is navigation.** Headings that describe their sections, one visible primary
  `<main>`, a "Skip to content" link first when repeated chrome precedes it.
- **Zoom.** Never `maximum-scale=1` or `user-scalable=no`.
- **Focus rings.** A custom ring needs an explicit token and 3:1 against every adjacent colour,
  and preserves system colours in forced-colours mode.

| Pattern | Fix |
|---|---|
| `<div onClick>` or `<span onClick>` | `<button>`, or `<a href>` for navigation |
| `role="button"` or `role="tab"` with no key handler | Native element, or the full keyboard map |
| Positive `tabindex` | Fix the DOM order, use `0` |
| `disabled={!isValid}` on a submit button | Keep enabled, validate on submit |
| `aria-live="assertive"` on a success toast | `role="status"` |
| `aria-label` that omits the visible label text | Start the name with the visible text |
| `maximum-scale=1` or `user-scalable=no` | Remove it |
| Drag handler with no button alternative | Add a single-pointer path |

---

## Reporting a review

Structure adapted from jakubkrehel's
[make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) (MIT).

**Mode.** `full` unless the user asks for `quick`.

| Mode | Coverage | Findings |
|---|---|---|
| `quick` | The primary user path and its most-used states; `HIGH` and `MEDIUM` only | Up to 5 |
| `full` | The whole requested scope | Up to 15 |

**1. Scope and coverage.** State the mode, the exact scope, the stack and styling system, and any
boundary. Then one row per area, so nothing uninspected looks reviewed:

| Area | Evidence inspected | Result |
|---|---|---|
| Type and colour | Files, components, states or checks | Findings count, `Clear`, or `Not reviewed` and why |

Cover type and colour, layout and surfaces, icons, motion, accessibility and performance.

**2. Findings.** Group under the principle they break, most severe first, one row per root cause
listing every place it appears. Never pad to reach the cap. Always `HIGH`: a missing accessible
name, a missing focus indicator, a pointer path with no keyboard path, motion that ignores reduced
motion, clipping or overlap at 320 px or 200 percent zoom, content past a scroll edge with no cue,
and meaning carried by colour alone. `MEDIUM` is a noticeable usability or consistency problem;
`LOW` is isolated polish and appears in `full` mode only.

| Severity | Location | Before | After | Why (principle or criterion) |
|---|---|---|---|---|

Location is `path/to/file:line`, or the exact screen and component when there is no source.

**3. Considered but rejected.** One to three candidates in `quick`, two to five in `full`, each with
the reason it was left alone (for example: the shadow matches the shared surface token, so
changing one card would break consistency). Real candidates only; if there are fewer, say so.

**4. Verification and verdict.** List the commands or interactions run and what they showed. Walk
hover, focus, active, loading and empty; when motion is involved, replay it at 10 percent speed in
the browser's animation panel. Mark any check you could not run as `Not verified` (no browser, no
accessibility tree), and never approve coverage you did not inspect. Then the verdict: `Block` if
any `HIGH` remains, `Needs changes` if only `MEDIUM` or `LOW` remain, `Approve` only when nothing
actionable remains, with every unverified check listed beside it. With no findings, say "No
actionable interface findings", give the verification and the rejected candidates, and end with
`Approve`.
