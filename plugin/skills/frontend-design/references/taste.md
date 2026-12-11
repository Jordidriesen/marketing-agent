# Taste: direction, settings and AI tells

**Contents**

- 1. Read the brief before designing
- 2. Three settings
- 3. Defaults to reach past
- 4. Locks: one of each per page
- 5. Layout discipline
- 6. Images
- 7. Content and data: placeholders, never inventions
- 8. AI tells to remove in review
- 9. Pre-flight check (build mode)
- 10. Critique dimensions (review mode and self-check)


Design direction for `frontend-design`. Adapted from Leonxlnx's
[taste-skill](https://github.com/Leonxlnx/taste-skill) (MIT), cut down to what applies to this
library's work (landing pages, marketing sites, WordPress block themes, HTML artifacts) and
rewired so the brand kit always wins.

**Precedence, before anything below.** Every rule in this file is a default for when the brand
hasn't decided. A loaded brand kit's `references/design.md` (or `visual-identity.md`) outranks all
of it: if the brand uses a cream background, a serif, a dark theme or a particular accent, that is
the brand, not an AI tell. Several of the "generic" palettes and fonts listed here are some real
brand's identity. Apply these rules to the choices the brand leaves open.

**Scope.** Landing pages, marketing sites, portfolios, blog and editorial layouts, redesigns. Not
dashboards, data tables, multi-step forms or app UI: say so and use only the parts that apply.

---

## 1. Read the brief before designing

Read these signals first:

1. **Page kind:** landing (B2B, consumer, agency, event), portfolio, editorial or blog, redesign.
2. **Vibe words** the user used: "minimal", "calm", "premium", "playful", "serious B2B",
   "editorial", "brutalist".
3. **References:** URLs, screenshots, named products or competitors.
4. **Audience:** a procurement panel, a design-conscious consumer, a local customer looking for a
   contractor. The audience picks the aesthetic, not taste.
5. **Existing brand assets:** logo, colours, type, photography. Starting material, never optional.
6. **Quiet constraints:** accessibility-first audiences, public sector, regulated industries,
   trust-first commerce. These override aesthetic preference.

Then state one line before building:

> Reading this as: *page kind* for *audience*, with a *vibe* language, built on *stack*.

If the read genuinely forks (for example calm editorial versus experimental agency), ask one
question. If it doesn't, state the read and proceed.

---

## 2. Three settings

Set three values from 1 to 10 after the design read, and let them drive layout, motion and density.

| Setting | 1 to 3 | 4 to 7 | 8 to 10 |
|---|---|---|---|
| **Variance** (layout) | Symmetrical grid, equal padding, centred | Offsets and overlaps, mixed image ratios, left-aligned headers | Asymmetric grids, masonry, large empty zones |
| **Motion** | Hover and active states only | CSS transitions, staggered entrances, `transform` and `opacity` | Scroll-driven reveals, pinned sections, choreography |
| **Density** | Gallery: generous section gaps | Standard site spacing | Packed data: hairline separators, tabular figures |

Starting points:

| Brief | Variance | Motion | Density |
|---|---|---|---|
| Minimal, calm, editorial | 5 to 6 | 3 to 4 | 2 to 3 |
| Premium consumer | 7 to 8 | 5 to 7 | 3 to 4 |
| Agency, experimental | 9 to 10 | 8 to 10 | 3 to 4 |
| B2B landing page | 6 to 7 | 4 to 6 | 4 to 5 |
| Trust-first, public sector, local services | 3 to 4 | 2 to 3 | 4 to 5 |
| Redesign, preserve | match the existing site | +1 | match |
| Redesign, overhaul | +2 | +2 | match |

Rules that go with them:

- Above variance 4, asymmetric layouts collapse to a single column at the design system's
  narrow breakpoint. Declare that fallback per section.
- **Motion claimed, motion shown.** Above motion 4, the page has to move (entrances, reveals,
  hover feedback). If working motion doesn't fit the scope, drop to 3 and ship a clean static page.
- **Motion must be motivated:** hierarchy, sequence, feedback or a state change. "It looked cool"
  is not a reason.
- Anything above motion 3 honours `prefers-reduced-motion`; loops, parallax and pinned scroll
  collapse to static.

**Two further reads, stated with the design read.** Adapted from ConardLi's
[web-design-engineer](https://github.com/ConardLi/garden-skills) (MIT). They are decisions, not
scores to decorate the plan:

- **Asset dependence (1 to 10):** how much the page needs real material (photography, product
  UI, customer logos) to work. High means do not start until the assets exist or are marked as
  placeholders (section 6). A contractor's portfolio page sits near 9; a type-led editorial page
  near 3.
- **Brand fidelity (1 to 10):** how strictly the existing identity is preserved. With a loaded
  brand kit this is 9 or 10 by default; the kit outranks everything. Lower values apply only to a
  brand with no kit or one the client has asked to evolve.

**Brand assets outrank brand tokens.** A brand is recognised by its logo first, then product
imagery or real interface screenshots, and only then by colour and type. Hex codes alone are the
cheapest part of an identity. Use the supplied logo file as is; if no real logo can be found, stop
and ask rather than setting the brand name in a coloured box. Never substitute CSS silhouettes or
hand-drawn SVG for real product imagery on branded work. Name the asset sources (kit, press kit,
site) in the plan.

---

## 3. Defaults to reach past

Unless the brief or the brand asks for them:

- Purple-to-blue "AI gradient" heroes, neon glows, gradient text on large headings.
- Centred hero over a dark mesh; three equal feature cards in a row.
- Inter as the safe default face; a serif chosen only because the brief says "premium" or
  "creative". If a serif is justified, emphasise within one family (italic or bold of the same
  face) rather than dropping a different font into a headline.
- The warm cream, brass and espresso palette as the reflex for anything premium.
- Pure `#000000`; oversaturated accents; more than one accent colour on a page.
- Cards everywhere. Use a card only when elevation means something; otherwise group with space,
  a rule or a background tint. Tint shadows towards the background hue.
- Custom cursors.

---

## 4. Locks: one of each per page

- **Theme lock.** One theme for the whole page. No single section flipping from light to dark
  mid-scroll unless it is a deliberate, one-off composition. Dark mode is built when the brand or
  the brief calls for it; when it is built, tokens are defined for both modes and tested.
- **Colour lock.** One accent, used identically everywhere. No blue button in section seven of an
  orange page.
- **Shape lock.** One corner-radius system (sharp, soft or pill), or a documented rule such as
  "buttons pill, cards 16px, inputs 8px" applied everywhere.
- **CTA lock.** One label per intent. "Get in touch", "Contact us" and "Let's talk" on one page is
  three labels for one action: pick one.

---

## 5. Layout discipline

- **Hero fits the first viewport:** headline at most 2 lines on desktop, subtext at most about
  20 words, CTA visible without scrolling. If it doesn't fit, reduce the type scale or cut copy.
- **Hero holds at most four text elements:** an optional eyebrow, the headline, the subtext,
  one primary and at most one secondary CTA. Trust logos, pricing teasers and feature bullets go
  in the section below.
- **Navigation on one line at desktop**, at the design system's navigation height.
- **Eyebrows are rationed:** at most one small uppercase label per three sections. The headline
  usually does the job alone.
- **No layout family twice.** A page with eight sections uses at least four different layouts.
  At most two image-and-text zigzag sections in a row.
- **Bento grids:** exactly as many cells as there is content, no empty tile; at least two or three
  cells with real visual variation.
- **Long lists:** more than five items get a better component (grouped columns, cards, tabs,
  horizontal scroll) instead of a long list with a rule under every row.
- **Content first:** posts, docs, dashboards and tools open straight into their content, with no
  marketing hero.
- **Choices are controls:** picking one of a few options uses a segmented control, tabs, radios or a
  select, not a row of buttons.
- **Content density:** short headline, one short paragraph, one visual or one CTA per section
  by default. Testimonials at most three lines, attributed with name and role.
- Use `min-height: 100dvh` rather than `100vh` for full-height sections.

---

## 6. Images

- Follow the brand kit's imagery rules first. For the personal brand that means real photos over
  stock; for a contractor it means real projects, never a generated image presented as their
  work.
- Without real assets, leave clearly labelled placeholder slots (for example
  `<!-- placeholder: hero photo of a finished floor, 1600x1200 -->`) and list them at the end for
  the user. Neutral placeholder services are fine for mock-ups that are labelled as such.
- Generated imagery is for mood, texture and illustration, and only when the user is told it is
  generated. Never generate an image that could pass as the client's real product, team,
  customer or project.
- No fake product screenshots built from styled divs. Use a real screenshot, a real component,
  or editorial photography.
- **Product illustration is the one exception**, and only when the plan names it and the user
  agrees: a simplified, plainly illustrative view of the brand's own product (a hero beside copy,
  a feature card, a short cursor demo), built from its real tokens, icons, chrome and words, with
  placeholder bars where words don't carry the story. It shows only what the product really does
  and what the page already claims. Never a screen or feature that does not exist, never a
  competitor's product, never invented customers or figures. When the stageshow skill is
  installed, build it with stageshow (see `SKILL.md`, Companion skills); otherwise follow
  `layout-and-accessibility.md`, Dashboards, product previews and charts.
- No guessed or hotlinked image URLs, and no path to a local file that has not been checked.
- Logo walls: real logos only, with permission to show them, nothing printed underneath.

---

## 7. Content and data: placeholders, never inventions

- **Live pages never carry invented figures, quotes, customers, dates or credentials.** Every
  number, testimonial and logo traces to the brief, the brand kit or a source the user gave. If
  the page needs a figure that doesn't exist yet, leave a marked gap and say so; `brand-review`
  will flag invented claims anyway.
- **Mock-ups and prototypes** may use sample content, but it must be visibly marked as sample
  (a comment, "Example" label, or the user's explicit go-ahead) so it can't ship by accident.
- Avoid the obvious placeholders ("John Doe", "Acme", lorem ipsum) in mock-ups: they read as
  unfinished. Use plausible, local sample names marked as samples.
- Copy in the layout comes from the approved piece (`web-content-pipeline`),
  not invented here. Before shipping, re-read every visible string: anything broken, vague or
  cute-but-meaningless gets rewritten plainly or sent back.
- No em dashes anywhere visible: headlines, labels, buttons, captions, alt text, quotes.

---

## 8. AI tells to remove in review

Flag these when reviewing, and avoid them when building, unless the brief asks for them:

- Version labels in a marketing hero ("V0.6", "BETA") outside a real launch.
- Section-number eyebrows ("001 · Capabilities", "06 / how it works") and "01 / 4" counters on
  images.
- Middle dots as the separator for everything; decorative status dots on nav items and lists.
- Poetic micro-labels ("Field notes", "Quietly trusted by", "Currently on the bench").
- Decorative text strips across the bottom of the hero ("BRAND. MOTION. SPATIAL.").
- Scroll cues ("Scroll to explore") and locale or weather strips that aren't relevant.
- Tags or pills overlaid on photos; fake photo-credit captions.
- Version footers ("v1.4.2", "last sync 4s ago") on marketing pages.
- Split section headers with a tiny explainer paragraph floating top-right.
- Progress bars with filled grey tracks used as comparison visuals on a landing page.
- Generic step labels ("Stage 1", "Phase 01") instead of the step itself ("Install").

Also from Impeccable's public pattern gallery (impeccable.style/slop), described here in this
library's own words; check the gallery for the current list:

- Glass, blur and glow used as decoration on surfaces that carry no layered content.
- Cards nested inside cards; a coloured stripe down one side of a card that makes it read as an
  alert; a hairline border and a wide soft shadow both defining the same card.
- A rounded icon tile stacked above every feature heading in a grid of equal cards.
- The "hero metric": one huge number, a small label and a row of stats, used as the opening by
  habit rather than because the number is the story.
- A pulsing dot on a status that never changes; a blinking cursor on text nobody can type in.
- Decorative grid-line or striped backgrounds outside maps, canvases or measurement tasks.
- Crude hand-drawn or placeholder-style illustrations, and torn or jagged image masks.
- Text or images half hidden under a near-opaque overlay.

Also from Damir Sokolovsky's [unslop](https://github.com/heydamir/unslop) signs list (CC BY 4.0, see
`../LICENSE-unslop.txt`), rewritten here; a brand kit that sets one of these on purpose wins:

- Emoji as nav icons, label decoration, status or inside counts (`18 👤`); a sparkle for anything
  AI; `PRO`, `New ✨` or `Beta 🚀` badges everywhere.
- A pill badge above the hero headline (`✨ Introducing X 2.0`) that is not real news.
- Uppercase labels with wide tracking (`PAID THIS MONTH`) where the kit does not ask for them;
  headings at 800 or 900; negative letter spacing on small text.
- Many near-identical tints of one hue for text, instead of three text roles from one ramp.
- Glowing pills for counts, plans, shortcuts or status; glass cards with a white inner highlight
  and a coloured shadow.
- Unsourced social proof (`Trusted by 10,000+ teams`, avatar dots, five stars): ask whether it is
  real, then make it quiet and specific or remove it.
- A logo as a gradient tile with a sparkle, or a glossy orb as the mark.
- Glossy 3D blobs, nebulas, robots, glowing brains or circuit lines as the visual for anything AI;
  text or fake buttons baked into an image.
- `animate-pulse`, breathing glows or floating loops on things that are not live; `hover:scale`
  on cards.
- **The template check.** After the clean-up, swap the product name for a competitor's. If the
  screen still fits, the direction is not doing its job: push it harder in the copy, the visual
  and one signature detail (`redesign-protocol.md`, Direction).

---

## 9. Pre-flight check (build mode)

- [ ] Design read stated; settings chosen and reasoned.
- [ ] Brand kit loaded; every colour, font and radius traces to it or to a stated decision.
- [ ] Theme, colour, shape and CTA locks hold across every section.
- [ ] Hero fits the first viewport; at most four text elements; nav on one line.
- [ ] No layout family repeated; eyebrows rationed; no empty bento cells.
- [ ] Every CTA, form field, label and placeholder passes contrast (4.5:1 body, 3:1 large text).
- [ ] No CTA label wraps on desktop.
- [ ] Motion motivated, reduced-motion handled, nothing animates `top`, `left`, `width` or
      `height`.
- [ ] Images real, or placeholders labelled and listed. Nothing generated that could pass as
      the client's real work.
- [ ] No invented figures, quotes, customers or dates on anything that could go live.
- [ ] No em dashes in visible text.
- [ ] The interface checklist's non-negotiables pass (`interface-checklist.md`).
- [ ] No open Floor gate; Reflex gates fixed or waived; Finish gates answered (`gates.md`).

---

## 10. Critique dimensions (review mode and self-check)

Adapted from web-design-engineer's critique (MIT). Judge the design, not the person who made it.
No numeric scores are needed; for each dimension say what holds and what to fix, most severe
first, then give up to three quick wins.

| Dimension | Question |
|---|---|
| Direction | Does every detail trace back to the stated design read and the brand, or has it drifted into a generic mix? |
| Hierarchy | Does the eye go where intended? Does the squint test pass? Is the heading to body size ratio clear? |
| Craft | Is spacing on a consistent scale, are colours limited to the token set, are type families two or fewer, is alignment exact? |
| Function | Does each element earn its place? If it were removed, would the page get worse? If not, cut it. |
| Originality | Is there at least one decision only this brand would make, or is it a template? |

Type, colour, motion and layout checks sit in `type-and-colour.md`, `motion.md` and
`layout-and-accessibility.md`.

