---
name: gsap-animation
metadata:
  version: 1.0.0
  history: 'v1.0.0: new. The eight official GSAP skills (greensock/gsap-skills, MIT, commit aed9cfd3, 21/04/2026) kept as references, with front matter dropped, em dashes replaced and one local note on reduced motion. The method around them (values from the brand''s Motion tokens, reduced motion that is gentler rather than zero, content visible at rest, one entrance per container, text reveals before scroll fill) is this library''s own, with the motion judgement adapted from Emil Kowalski''s skills (MIT) through frontend-design/references/motion.md.'
description: 'Implements web animation with GSAP: tweens, timelines, ScrollTrigger, SplitText text reveals, Flip, matchMedia for reduced motion, cleanup, on WordPress, Astro and plain JavaScript. Use for "animate this with GSAP", "scroll reveal", "text reveal", "pin this section". Whether, when and how it feels: frontend-design.'
---

# GSAP animation

This skill builds animation. It does not decide whether something should move, why or how it should feel: `frontend-design` (`references/motion.md`) decides that, and the brand's `design.md` supplies every value. GSAP is the default for JavaScript-driven motion on this library's sites.

## Values rule

This skill and its references state no duration, ease, distance, scale, stagger step, delay or colour of their own. Numbers inside the reference files are API illustrations (what a parameter looks like), never a recommendation. Every value in code you write comes from the brand's **Motion** tokens in `design.md` or the project's design system.

- A token is missing: report the gap, name the token you need, and ask for it. Do not pick a number "for now".
- The motion setting in `frontend-design/references/taste.md` section 2 decides how much moves. The restraint preference below decides what is left when in doubt.

## Step 0: load the tokens and the plan

1. Load the brand's `[brand]-brand-kit` skill and read the **Motion** section of `references/design.md` (see `frontend-design` Step 0). Without a kit, ask the design system owner or the user.
2. Have the motion plan from `frontend-design` (what moves, the purpose of each, the frequency of the surface, the reduced-motion fallback). No plan: write the plan first with `frontend-design/references/motion.md`, because writing code is the wrong moment to find out nothing needed to move.
3. Read the stack: WordPress (page builder, theme, custom code block), Astro, or plain HTML. Keep it. Never add a framework to animate.

## Pick the tool

| Case | Tool |
|---|---|
| Hover, press, focus, small state change, an element that must keep moving while the page is busy | CSS transition on `transform` and `opacity`, no GSAP |
| Sequences, timelines, text reveals, scroll-linked effects, SVG, anything that needs control (pause, reverse, seek) | GSAP |
| Layout change that should animate between two states | GSAP Flip (`references/gsap-plugins.md`) |
| A native platform feature covers it (view transitions, scroll-driven animations) | Check `modern-web-guidance` first; GSAP only when the platform cannot do it or the project already runs GSAP |

GSAP runs on the main thread. That is fine for transform and opacity on a quiet page and wrong for motion that plays during hydration, a heavy load or a data fetch. Do not wrap simple hover and state changes in GSAP.

## Which reference to read

| Task | Read |
|---|---|
| Tweens, eases, stagger, defaults, `gsap.matchMedia()` | `references/gsap-core.md` |
| Sequencing, position parameter, labels, nesting | `references/gsap-timeline.md` |
| Scroll-linked animation, pinning, scrub, batching, refresh | `references/gsap-scrolltrigger.md` |
| SplitText, Flip, Draggable, Observer, ScrollSmoother, SVG plugins, CustomEase | `references/gsap-plugins.md` |
| `gsap.utils` helpers | `references/gsap-utils.md` |
| Frame cost, batching, layout thrash | `references/gsap-performance.md` |
| React, Next.js (`useGSAP`) | `references/gsap-react.md`, only if the project uses React |
| Vue, Svelte and other frameworks | `references/gsap-frameworks.md`, only if the project uses one |

The references name each other as "skills" (`gsap-timeline` and so on). Read those names as the files in `references/`. Where a reference and this file disagree, this file decides.

## Rules

1. **Tokens in, values out.** Read tokens once and pass them to GSAP. Durations in the tokens may be in milliseconds; GSAP wants seconds.

```js
const css = getComputedStyle(document.documentElement);
const token = (name) => css.getPropertyValue(name).trim();
const seconds = (name) => parseFloat(token(name)) / 1000;            // token in ms
const bezier = (name) => token(name).replace(/cubic-bezier\(|\)/g, ""); // for CustomEase.create
```

   Use the token names the design system defines, not the ones above if they differ. No inline number for a duration, ease, distance or stagger step.

2. **Visible at rest.** Everything meant to be read is in the DOM and visible without JavaScript, without the scroll trigger firing and in print. Set the hidden starting state from JavaScript after it has loaded (for example a class on `html` added by the script, or `gsap.set` before the tween), never from CSS alone. A reveal that fails must leave the content showing. Text, links and headings are never injected or removed by an animation: search engines and screen readers read the DOM.
3. **Reduced motion is gentler, not zero.** Wrap movement in `gsap.matchMedia()` under `(prefers-reduced-motion: no-preference)`. In the `reduce` branch drop movement, scale, blur, parallax and autoplay loops, and keep short opacity and colour changes that help understanding. Do not use `duration: 0` as the blanket answer; where an element has to appear, it appears at its final position with an opacity change. Anything that moves on its own for long needs a visible pause control (WCAG 2.2.2).
4. **Hover only where hover exists.** Pointer effects run in a `matchMedia` branch for `(hover: hover) and (pointer: fine)`. Touch gets the press state, not a latched hover.
5. **Restraint.** A few bold moves that carry the page beat many small effects. Every tween needs a purpose from `motion.md` (feedback, continuity, state, explanation, or delight on a rare moment). When two animations compete for attention, remove one.
6. **Text reveals over scroll fill.** Reveal headlines and key lines once, on enter, with SplitText (lines or words, masked where the design wants a clean edge), then leave them alone. Do not build text that fills in or changes colour as the user scrolls (a scrubbed text fill), unless the brief asks for it by name. Keep SplitText accessible (its `aria` option), split after fonts load or use `autoSplit` with `onSplit()`, and split only what is animated.
7. **One entrance per container.** If a panel enters, its content is already in it. Stagger only where order carries hierarchy, with non-uniform treatment (`from`, `ease` and importance), never on frequent or keyboard-driven UI, and never block interaction while it plays. Sequence with a timeline and its position parameter, not a chain of delays. Exits are simultaneous, shorter and simpler than entrances.
8. **Properties.** Animate GSAP's transform aliases (`x`, `y`, `scale`, `rotation`) and `autoAlpha`, not `top`, `left`, `width`, `height`, `margin` or `padding`. Never leave a CSS transition on a property GSAP is animating: they fight. Clear inline styles (`clearProps`) when a class should take over afterwards. `will-change` only after you have seen a first-frame stutter, naming the property.
9. **ScrollTrigger hygiene.** Create triggers in page order, refresh after fonts, images or dynamic content change the layout, let `once` handle one-shot reveals, batch many similar triggers with `ScrollTrigger.batch`, never ship `markers`, and kill or revert on teardown. Pinning and scrub are for a reason the brief names, not a default.
10. **Lifecycle.** Register plugins once. Group setup in `gsap.context()` or `gsap.matchMedia()` and revert on teardown. On WordPress, run the script from the theme or the build with the page's own enqueue, not a pasted tag in many blocks. On Astro, scope the script to the component and, when the project uses view transitions, re-run setup after navigation and revert before the swap (check `astro-site`). Self-host GSAP with the site's assets; a third-party CDN is a new host for the design system owner and the privacy review to approve, not a default.
11. **Performance.** Transform and opacity only. Do not animate through state per frame. Keep animated blur small. No GSAP motion that plays during hydration or a heavy request: delay the start until the page is idle, or use CSS. The frame budget on a fast laptop proves nothing; the bar is a mid-range phone.

## Verify

Run `frontend-design`'s verification (`references/verification.md`, `scripts/verify.mjs`) on the build, including the reduced-motion check, and keep its summary. Say what code and a script cannot tell you: whether a stagger reads as a wave, whether a reveal feels slow, how it runs on a real phone. Those stay `Not verified` until someone scrubs a recording at reduced speed and tries it on a device.

## Output

The code (or the edit), a table mapping each tween to the token it uses and the purpose it serves, the reduced-motion branch, what deliberately does not move, and the `Not verified` list. Comments in code are en_GB; no em dashes anywhere.

## Keeping the references current

The reference files are a pinned copy of `greensock/gsap-skills` at the commit named in each file's first line (21/04/2026). There is no sync script. To update: compare the upstream commit, copy each upstream `SKILL.md` over its reference, drop the front matter, replace em dashes, restore the one local note in `gsap-core.md`, update the commit and date in the banners, bump this skill's version and add a changelog line. Upstream is MIT (`LICENSE-gsap-skills.txt`). GSAP itself and all its plugins are free to use, including SplitText and ScrollTrigger, per the upstream plugins reference; check the licence terms on gsap.com before a client project ships.

## Related skills

- `frontend-design`: whether, why and how a thing moves; the Motion tokens; the verification gate.
- `astro-site`, `wordpress-development:wordpress-page-build`: the stack-specific build.
- `modern-web-guidance` (when installed): native platform motion before JavaScript.
