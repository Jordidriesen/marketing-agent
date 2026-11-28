# Motion

> **Values.** This file states no duration, easing curve, distance, scale, stagger step or delay. They live
> in the brand kit's `design.md` (Motion section) or the project's design system, by role, and the work
> reads them from there. A role with no token is a gap: ask for it or report `Not verified`, never fill it
> in. What stays in this file is method, rules and standards: WCAG criteria, measured platform limits and
> perception thresholds are not design values.

**Contents**

- 1. Decide whether it animates
- 2. Easing and duration
- 3. Build rules
- 4. Choreography
- 5. Entrances and exits
- 6. Reduced motion and touch
- 7. Performance
- 8. Cohesion
- 9. Waiting
- 10. Reviewing motion

Motion rules for `frontend-design`, scoped to marketing pages, landing pages and WordPress sites.
Adapted and rewritten from Emil Kowalski's [skills](https://github.com/emilkowalski/skills) (MIT:
`emil-design-eng`, `find-animation-opportunities`, `choreograph`, `review-animations` and
`animation-performance`) and jakubkrehel's [better-ui](https://github.com/jakubkrehel/skills) (MIT).
Their fixed numbers were left out on purpose, as were gestures, springs, drag and product-app
interaction.

**Precedence.** The brand kit and `taste.md` come first. The motion setting in `taste.md` section 2
decides how much a page moves; this file decides whether and how each movement is built; the Motion
tokens supply the values.

**Implementation.** GSAP is the default for JavaScript-driven motion: `gsap-animation` builds what this
file decides. Simple hover, press and state changes stay in CSS. When the `transitions-dev` skill is
installed, its snippets can build a CSS transition once this file has decided it moves; check its values
against the tokens, which win.

---

## 1. Decide whether it animates

Run every candidate through four questions, in order. Record the answers.

1. **Frequency.** How often does a visitor meet it?

| How often the user sees it | Decision |
|---|---|
| Every interaction, or keyboard-initiated (nav hover, row hover, tab switch, shortcuts) | No motion, or a change of `opacity` or `background-color` at the fastest token. Keyboard-initiated actions never animate |
| Several times per visit (menus, accordions, dropdowns) | Short, standard transition |
| Once per visit (hero entrance, section reveal, first load) | Can carry expression |
| Rare moments (success state, empty state, celebration) | Can add delight. This is the only tier where delight is a purpose |

2. **Purpose.** Name one: spatial continuity (where it came from or went), a state change made legible,
   feedback to a press, preventing a jarring change (content that teleports in or out), explanation
   (how something works), or delight on a rare moment. "It looks cool" on something seen often is not a
   purpose.
3. **Budget.** Can it stay inside the duration token for its role? If it only works slow and showy, it
   fails.
4. **Function.** Data the visitor is reading or acting on does not move for style. A decorative effect on
   a marketing page is fine; on a price table or a form it hinders.

Every animated state change also leaves a static cue (colour, icon or label); motion is never the only
feedback.

**Finding opportunities.** When asked where a page could use motion, sweep for: pressable elements with
no pressed state, content that teleports in or out, panels with no link to their trigger, a group that
appears all at once on a page seen occasionally, rare high-emotion moments rendered flat. Gate each
candidate, cap the list at five to seven for a whole site (fewer for one page), order it by leverage, and
list up to five candidates you rejected with the question that killed each. An empty list is a good
result. This is also the restraint check: a page with too much motion is fixed by deleting, so run the
sweep in reverse (every fade-in on every section, a delay on every tooltip in a group) before adding.

## 2. Easing and duration

| Case | Easing role |
|---|---|
| Entering or exiting | `ease-out` (starts fast, feels responsive) |
| Moving or morphing on screen | `ease-in-out` |
| Hover or colour change | `ease` |
| Constant motion (marquee, progress) | `linear` |
| Default | `ease-out` |

Never `ease-in` for interface motion: it starts slow, and the first moment is the one the visitor is
watching. The built-in CSS curves are weak, so the brand defines its own curves as tokens (a strong
`ease-out`, a strong `ease-in-out`, and any named curve the brand wants), and the work uses those names.

Durations are tokens by role, not numbers in code:

| Role | Token to read |
|---|---|
| Press feedback | press duration |
| Tooltips, small popovers | small overlay duration |
| Dropdowns, accordions | menu duration |
| Modals, drawers | large overlay duration |
| Page-level entrance, once | entrance duration |
| Exit | exit duration (shorter than the matching entrance) |

Interface transitions stay inside the brand's own budget for small elements, and the budget is a token
too. Speed changes perceived performance more than the clock does: a quicker menu feels more responsive
than a slower one, and a loader that moves faster makes the wait feel shorter. No token for a role
means the role is a gap to report.

## 3. Build rules

- **Transitions, not keyframes, for anything the visitor can trigger repeatedly or reverse.**
  Transitions retarget mid-flight; keyframes restart from zero. Keyframes are for sequences that
  run once (a hero entrance).
- **Name the properties.** `transition: transform var(--motion-press) var(--ease-out), opacity ...`,
  with the project's own token names. Never `transition: all`.
- **Animate `transform` and `opacity` only.** Never `top`, `left`, `width`, `height`, `margin` or
  `padding`. Documented exceptions: `clip-path` for a hold or wipe, and a measured-height accordion.
- **Never animate from `scale(0)`.** Start just under full size, with `opacity: 0`, using the token.
  Nothing in the real world appears from nothing.
- **Press feedback:** `:active` scales the pressable element by the press-scale token, one value
  site-wide, with the press duration and `ease-out`. A disabled control never scales
  (`:not(:disabled):active`).
- **Origin-aware popovers** scale from their trigger (`transform-origin`). Modals stay centred.
- **Enter with `@starting-style`** where browser support allows; otherwise a `data-mounted`
  attribute set after first paint.
- **Blur to hide a rough crossfade:** a small `filter: blur()` while two states overlap reads as one
  object. Use the blur token, keep it small, and sparingly in Safari (see section 7).
- **Skip state animations on first render.** The default state of a toggle or tab does not animate
  in on load. An intentional hero entrance does.
- **`will-change` only after you see first-frame stutter,** naming the property (`transform`,
  `opacity`), never `all`.
- **Theme switch:** disable transitions for the swap, force a style flush and restore them next
  frame, or every colour transition fires at once and the switch smears.
- **Asymmetric timing.** Slow where the visitor is deciding (a press, a hold, a destructive confirm),
  fast where the system is responding (release, snap back). Symmetric timing on a press and release is
  a finding.

## 4. Choreography

Several elements that move on the same event are choreographed, not each tuned alone. Agents add: every
child gets a delay, the panel slides and then its items trickle in. The better move is to cut moving
parts and run the rest together.

**Cast first.** List everything that moves on the event and give each a role before any timing:

| Role | What it is | Treatment |
|---|---|---|
| Lead | The one thing the visitor must notice (title, new view, the item acted on) | Moves first, travels most, stays longest |
| Support | Content that follows (subtitle, actions, the rest of a list) | Follows with shorter, smaller motion |
| Decoration | Pills, badges, background accents, dividers | Fades only, or nothing |
| Static | Everything else, including containers whose content animates | Does not animate |

If two elements both want to be the lead, that is a hierarchy problem and motion cannot fix it: say so.

**Relate each pair.** Together (same visual object or moment, same start and timing family), overlap
(order carries meaning and both can be seen at once: a stagger), sequence (the second starts as the
first finishes, only where showing both would look broken or where there is cause and effect), or carry
(animate the parent and let its children come along). Order without meaning is just delay, so default to
together.

**Hard rules.**

1. **One entrance per container.** If the panel enters, its content is already there. Never animate a
   parent's entrance and stagger its children.
2. **No stagger on frequent or keyboard-triggered UI.** Menu rows, tab content and list rows seen many
   times a day appear together, or not animated.
3. **No uniform stagger.** Equal delay, distance, duration and easing makes a metronome. Vary the
   treatment by importance: the lead travels furthest, support less, decoration fades in place, and gaps
   shrink as the group goes on.
4. **Order follows importance and reading direction, not DOM order.** Title and first paragraph that read
   as one unit start together.
5. **Never block interaction.** Everything visible is clickable; a delayed item must not hold back a
   button the visitor is already reaching for. Total stagger stays inside the entrance token.
6. **Survive interruption.** Re-triggering mid-sequence stops the in-flight animation first; sequences do
   not replay out of order or stack. Wait for a reset to finish before chaining the next run.
7. **Exits are simultaneous, shorter and simpler.** No reverse stagger when something closes. An exit
   matches its entry (slid in from the right, leaves to the right). An element that leaves stops taking
   up space at once, so siblings close the gap while it fades.

**Sync secondary motion to the moment it belongs to** (the click, the impact, the settle), not to a delay
that happens to look right. Sub-animations of one component share a timing family and an easing family so
it reads as one object. Scale the duration with the size of the change where a size can vary, and tune
by hand where there are only a few states.

**Write the timeline before coding.** One row per moving element, in start order, with its role, start,
duration, motion and relationship. Start and duration cells name tokens, not numbers:

| Element | Role | Starts | Duration | Motion | Relationship |
|---|---|---|---|---|---|
| Title | Lead | 0 | entrance token | fade and rise (rise token) | none |
| Subtitle | Support | stagger token x1 | entrance token | fade and shorter rise | overlaps title |
| Pill | Decoration | 0 | small token | fade only | together with title |

Then list up to five elements you deliberately left still, each with the reason. A group whose best
choreography is none says so. Check the 50th visit: if you would skip it, cut it.

## 5. Entrances and exits

- Stagger an entrance only where sequence carries hierarchy (title, description, actions). Split
  content into semantic chunks, one stagger-token step apart, each moving by the rise token with
  `opacity`. Keep the total short and never block interaction.
- Exits are shorter and smaller than entrances: the exit token, a small fixed offset and `opacity`,
  not the full container height. Slide fully out only where the destination means something (a drawer
  closing). Remove instantly where motion adds nothing.
- Direction follows the visitor's mental model: forward enters from the side the content comes from,
  back reverses it. Pass the direction to the exit so a leaving element does not animate the old way.
- Everything meant to be read is visible at rest. Nothing parked at `opacity: 0` waiting on a
  scroll trigger that may not fire (see the hero rule in `interface-checklist.md`).

## 6. Reduced motion and touch

- Movement, scale and blur run only under `@media (prefers-reduced-motion: no-preference)`. Under
  reduced motion, replace them with an `opacity` crossfade rather than removing the element
  instantly. Reduced does not mean zero: keep fades and colour changes that aid comprehension. A
  choreographed group collapses: drop the delays and the movement, keep the opacity, and let it appear
  together. If the sequence is the explanation (a step-by-step illustration), jump between its frames.
- Parallax, autoplay and looping decoration are off under reduced motion.
- Anything moving, blinking or updating on its own for more than 5 seconds needs a visible pause
  control (WCAG 2.2.2).
- Hover-only styling sits behind `@media (hover: hover) and (pointer: fine)`, otherwise `:hover`
  latches after a tap on touch and reads as a stuck selected state. Set
  `-webkit-tap-highlight-color: transparent` where the control draws its own pressed state.
- Scrollable dialogs, drawers and menus get `overscroll-behavior: contain`.
- An idle attention loop waits before its first run, repeats rarely, stops while the visitor interacts
  and resumes only after the interaction's reset has finished.

## 7. Performance

Motion has to land every frame, or it does not register. Name the cause before changing code, and never
conclude "it is fine" from a fast machine: the bar is a mid-range phone, and a high refresh rate halves
the per-frame budget.

| Symptom | Fix |
|---|---|
| Stutter | Animate `transform` and `opacity`, not `width`, `height`, `top` or `margin` |
| Choppy shadow animation | `filter: drop-shadow()` (composited in Chrome; measure elsewhere), or fade a pre-drawn shadow layer |
| Jank only during navigation or loading | Move the motion to CSS or the Web Animations API, which can run off the main thread. JavaScript-driven motion, GSAP included, always runs on the main thread |
| Hand-rolled animation drops frames in a framework | Write to `element.style` or a ref, never to state per frame |
| Drag or transform gets slower as content grows | Stop driving it through an inherited CSS variable; set `transform` on the element |
| Blur transition lags, especially Safari | Keep the animated blur small (measured Safari limit: under 20px) |
| Unexpected properties animate | Replace `transition: all` with named properties |
| Element shifts a pixel when motion starts or ends | `will-change`, only once seen |

- Properties fall into three tiers: composite only (`transform`, `opacity`), paint and composite
  (`box-shadow`, `border-radius`, `color`), and layout, paint and composite (size, spacing, position).
  Swap down a tier where the look allows: `scale()` for growing, `translate()` for moving.
- **Inherited CSS variables are a trap that looks correct:** changing one on a parent recalculates styles
  for every descendant on every frame.
- `will-change` is the last step, not the first. Most jank is the wrong property or a busy main thread.
- Confirm with a recording, not by feel: the DevTools Performance panel for dropped frames and long
  tasks, the Animations panel to slow motion down, a real mid-range phone over remote debugging. A
  finding states which part was verified from code and which needs a device.

## 8. Cohesion

Match motion to the brand. A playful brand can be bouncier; a contractor or an enterprise security
company should be crisp and quiet. The easing, duration and visual design should feel like one
decision, and the tokens are where that decision is recorded. Review motion the next day with fresh
eyes, and replay it at a fraction of its speed to spot two states overlapping, a wrong origin or
properties out of sync.

## 9. Waiting

Adapted from dembrandt-skills (MIT). The time bands are perception thresholds, not brand values.

- **Match the loader to the wait.** Under about 1 s an inline spinner or nothing; 1 to 3 s a
  skeleton that matches the final layout and holds its space; longer a determinate progress bar.
  Past about 10 s the user needs real progress and a way to cancel, and past about 30 s people
  read the page as stuck whatever is animating.
- **Fix the request before dressing the wait.** A request that routinely crosses those limits
  needs fixing; a richer indicator only delays the error. A wait that is genuinely irreducible
  (a large export, a model call) is taken out of the view: accept the job, say it is running,
  release the user and notify when it lands.
- **Skeletons stay recessive:** the subtlest neutral, a slow shimmer or none, and content fades in
  over them with no scaling, which would shift layout.
- **Load in order of value,** fetch only what the current view needs, and prefetch the one
  predictable next step. Never prefetch everything.
- **The cursor is not a loading state.** Show progress in the element that is waiting. Keep the
  button width stable while it loads and prevent a second submission.

## 10. Reviewing motion

Findings go in a table, one row per issue, never a Before/After list. Cite the file and line, and take
any value in the "After" column from the Motion tokens.

| Before | After | Why |
|---|---|---|
| `transition: all` | Named properties with the role's duration and curve tokens | `all` animates properties nobody meant to |
| `transform: scale(0)` | Just under full size from the token, with `opacity: 0` | Nothing appears from nothing |
| `ease-in` on interface motion | `ease-out` or the brand's out curve | It delays the moment the visitor watches |
| A literal duration, curve or distance in code | The matching token | Values come from the design system |
| Motion on a keyboard action or a surface seen many times a day | Remove it | Repetition turns it into delay |
| A parent entrance plus a child stagger | One entrance per container | Two layers of waiting |
| Uniform stagger | Vary treatment and gaps by importance | Reads as a metronome |
| Duration over the small-element budget with no stated reason | The role's duration token | Slow feels sluggish |
| `animation:` on `:hover` or a toggled class | A transition on the same properties | Keyframes restart from zero |
| `:active` scale off the token, or on a disabled control | Press-scale token, exclude `:disabled` | One value site-wide |
| Hover effect with no `@media (hover: hover)` | Wrap it | Latches after a tap |
| Movement with no `prefers-reduced-motion` guard | Gate it, crossfade under reduced motion | Reduced is gentler, not zero |
| Animating `top`, `left`, `width` or `height` | `transform` | Layout work every frame |
| A CSS variable on a parent driving a child's transform | `transform` on the child | Style recalculation for every descendant |
| Colour transitions plus a theme toggle, no suppression | Suppress on switch | The switch smears |
| Content hidden until a scroll animation fires | Visible at rest | The trigger may not fire |
| Symmetric timing on a press and release | Slow the deliberate phase, snap the response | The system should respond fast |
| `will-change: all`, or on an element that never animates | Name the property or delete it | Costs memory for nothing |
| `cursor: wait` or `progress` as the loading signal | Show progress in the waiting element | The cursor is not a loading state |
| A spinner over a request that regularly runs long | Fix the request, or run it as a background job | A richer wait only delays the error |

Tier each finding Floor, Reflex or Finish (`gates.md`), then close with the verdict the review report
uses (`Block`, `Needs changes`, `Approve`). Block on: motion on a keyboard or constantly repeated
action, `scale(0)` or `ease-in` on interface motion, content hidden at rest, a missing reduced-motion
guard on movement, or a literal design value where a token exists. When fixing, prefer the earlier move:
delete it, reduce it, fix the easing, fix the origin, make it interruptible, move it to the compositor,
make the timing asymmetric, then polish.
