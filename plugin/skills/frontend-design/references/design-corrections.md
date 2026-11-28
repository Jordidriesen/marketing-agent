# Design corrections

Every correction a person makes is taste the work did not have. If it is not written down, the next job
makes the same mistake and the person corrects it again. This step finds the corrections in a design
session, turns each into a rule with its reason, and proposes where it goes. It never changes page code,
and it never adds a rule the person did not express.

Adapted and rewritten from Emil Kowalski's `learn-taste` ([skills](https://github.com/emilkowalski/skills),
MIT). The target here is the brand kit's `references/design.md`, not a repository file.

**When.** At the end of a build, redesign or review session in which the person corrected, edited or
rejected something. Offer it in one line; run it only on a yes. Not for numbers from a result (what
performed): those go to `brand-learnings`.

## Hard rules

1. **Only the person's taste.** Every rule traces to something they said, edited or confirmed. Never
   add a rule because it seems like good practice: that is the work's taste, and it is what they were
   correcting.
2. **Never invent a reason.** If they gave none, propose one marked *inferred* and get it confirmed
   before anything is written. A wrong reason makes the next job stretch the rule to cases it does not fit.
3. **Propose, then stop.** Present every candidate and write only what is approved. A wrong rule repeats
   in every later job, exactly like the mistake would have.
4. **A check beats a sentence.** If a violation can be found by matching the page, propose a design rule
   for `scripts/verify.mjs` (`filled`, `alignBottom`, `forbidPair`, `background`, `onlyTokens`; see
   `verification.md`), plus a one-line rule so the reason is recorded. A check runs every time; a
   sentence in a long file is skipped.
5. **Write for a job that was not here.** No "like we discussed" or "the card from earlier". Name the
   class of component, the token and the place.
6. **No values from nowhere.** A corrected value (a duration, a colour, a size) is recorded in the
   matching token row of `design.md`, with the person's words as the source, not as prose in a rule.

## Workflow

1. **Collect.** Read the session from the first turn. Look for five signals: an explicit correction, a
   silent edit (the person changed a value in a file the work wrote), a repeated nudge (record where they
   landed, not the steps), a revert or rejection (the reason usually needs a question), and a confirmed
   non-obvious choice (record it only if a fresh job would plausibly do otherwise). Capture their words or
   the diff, what had been done, what they wanted and any reason given. Skip what is not taste: bugs,
   content for one screen, corrections to the work's reading of the task.
2. **Filter.** Would a fresh job on a different page make the same mistake? If not, skip it. Is it
   already in `design.md` or the project's design system? If it says the same, the rule failed: rewrite
   it stricter instead of adding a duplicate. If it contradicts, show both and let the person pick.
3. **Generalise to the right level.** Not the instance ("the pricing card gets a shadow") and not the
   universe ("never borders"), but the class ("raised surfaces separate with the shadow token, never a
   solid border"). Two corrections on different components are evidence for the class. Write it with
   token names and "always" or "never", softer only when the person framed it as a preference. Self-test:
   read only the rule and its reason; could a job that knows nothing else still produce the wrong
   version? Then it is too vague.
4. **Place it.** A token value goes in its row. A matchable violation becomes a verification design rule
   plus a one-line rule. Anything else goes under the matching section of `design.md` (Colour,
   Typography, Layout and components, Motion, Do and don't), each line carrying its reason and date.
   Motion rules go under "Motion rules agreed in review".
5. **Report and stop.** Use the format below.
6. **Write on a yes.** Only the approved items, shown as a diff. The brand kit is a private skill: if it
   is not in a folder the session can write to, hand over the exact lines to paste instead, and say so.
   Run any new check once and report what it flags on the current build; never fix existing pages
   without asking.

## Report format

**Rules to add**

| # | You said | Rule | Why | Where |
|---|---|---|---|---|
| 1 | "no, a soft shadow, not a border" | Raised surfaces separate with the shadow token, never a solid border | Solid borders read flat and heavy | design.md, Layout and components |

**Needs your answer:** each *inferred* reason, each unclear level of generality, each question about where
a rule lives, one line each with a recommendation.

**Conflicts:** the existing rule, the new correction, and which to keep.

**Make it a check:** each candidate with its exact design-rule entry for the verification config and
what it would flag today.

End with `Skills run: frontend-design (design-corrections)`.
