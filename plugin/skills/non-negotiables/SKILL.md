---
name: non-negotiables
description: Hard rules every deliverable must meet, each with how it is checked, loaded by the director, its thread profiles and the skills. Not for direct requests.
user-invocable: false
metadata:
  version: 1.2.0
  history: 'v1.2.0 (marketing-agent 5.8.0): read-only threads hook; shell writes described correctly. v1.1.0 (marketing-agent 5.4.0): the save check also validates Google Ads Editor bundles and LinkedIn company lists. v1.0.0: first numbered version (marketing-agent 5.3.1); earlier changes are in CHANGELOG.md.'
---

# Non-negotiables: Shared Reference

One module, reusable across every thread profile and skill that produces or accepts a
deliverable. It lists the rules that hold for all work in this plugin and says,
for each one, whether a script can check it or a person has to judge it. The
director writes these into every brief's acceptance criteria and
checks the returned work against them.

## How this layers with a brand kit

- **Brand kit first for style.** A loaded `[brand]-brand-kit` adds rules per
  brand. Where its voice module names a different language variety, punctuation
  rule or terminology, the kit wins over the language and punctuation rows below.
- **Never relaxed by any kit:** the honesty rows (no invented facts) and the
  gating row (no sending, publishing or live edits without a clear yes).
- Anything held back because a kit overrode a row here is named in the
  deliverable's notes, so Jordi can overrule it.

## The rules

| Rule | Check | How |
|---|---|---|
| No em dashes (U+2014) in any output | Mechanical | `check_rules.py`; in `deliverables/`, also the save hook |
| English output in en_GB: British spelling, British date format (24 October 2026), no US vocabulary | Mechanical for common cases, judgement for the rest | `check_rules.py` lists candidates; a US spelling it does not know will slip through |
| Dutch output reads as written by a Fleming, not by someone from the Netherlands | Mechanical for the word list, judgement for phrasing | `check_rules.py --lang nl` uses the Netherlands-to-Flanders table in `references/patterns-nl.md`; phrasing and register stay with that skill |
| No invented facts, figures, names, file paths, account IDs or client details | Judgement | Every figure and claim is sourced, or marked `UNSURE` or `PROOF NEEDED`; the reviewer spot-checks the biggest claims against the source |
| Google Ads and paid media analysis names the ad group next to every keyword or search term | Mechanical for tables, judgement for lists | `check_rules.py --paid` flags tables that list keywords with no ad group column; the save hook runs it on paid files in `deliverables/` |
| Missing goal, audience, facts, brand or source material is asked for before drafting, in a **Needs input** block of 2 to 5 specific questions (why each matters, what happens once answered); a skill's "draft with placeholders" does not override this, and format choices may default if stated | Process | The thread or skill stops before drafting; the director merges the questions and asks once |
| Nothing is sent, published, scheduled or edited live without a clear yes from Jordi | Process and hook | The director's ask-before-proceed and ask-before-publish steps, `security-policy` for write-capable connectors, and the publish gate hook, which asks for confirmation before any tool that publishes, sends, spends or changes an account |

## Running the mechanical checks

Resolve `SCRIPTS` to this skill's `scripts/` folder and use the available
Python 3 launcher:

```bash
python3 "$SCRIPTS/check_rules.py" INPUT                 # language detected
python3 "$SCRIPTS/check_rules.py" INPUT --lang nl       # force Dutch rules
python3 "$SCRIPTS/check_rules.py" INPUT --paid          # add the ad group table check
python3 "$SCRIPTS/check_rules.py" INPUT --rsa           # RSA headline and description lengths
python3 "$SCRIPTS/check_rules.py" INPUT --arith         # table totals and share columns
python3 "$SCRIPTS/check_rules.py" INPUT --terms BRAND.txt --terms PRODUCT.txt   # locked terms
```

The flags combine. Three of them check accuracy rather than a rule from the
table above:

- `--rsa` measures every numbered item under a heading that says Headlines or
  Descriptions, and every cell in a table column with that header, against
  Google's limits (30 and 90 characters). It also flags a stated count, such as
  `(24)`, that does not match the text. It counts plain characters.
- `--arith` recomputes markdown tables whose last row is labelled Total (or
  Totaal, Sum) and checks that share columns (Share, Aandeel, Split, `% of`) add
  up to 100, within rounding. It reads 1.234,5 and 1,234.5. It skips rates,
  averages and ratios (CTR, CPC, ROAS, conversion rate), tables with subtotals,
  and every figure in running text: those stay with the reader. The summary line
  says how many tables and columns it recomputed; zero means nothing was checked.
- `--terms` reads one or more terms files and flags wrong variants of locked
  brand and product names, case-sensitively, outside code, URLs and link
  targets. It reports a conflict when two files disagree on a term. The format
  is below.

### Terms files

One file per brand and one per product where a product has its own names, kept
with the client's jobs in the storage root: `brand/terms.txt` and
`brand/terms-<product>.txt` (see `director-playbook/references/storage.md`).
Never in this repository.

```
Source: <brand>-brand-kit · Checked: DD/MM/YYYY
# correct form | wrong variants, comma-separated
Acme Access | acme access, ACME Access, AcmeAccess
```

The director compares the file with the brand kit when it writes a brief,
updates it where they differ, sets the Checked date and logs that in
`decisions.md`. The script prints each file's Checked date, so an old file shows.

### Tests

`scripts/tests/` holds a sample with and without the problem for every check.
Run them after any change to the script, from the repository root:

```bash
python3 -m unittest discover -s plugin/skills/non-negotiables/scripts/tests
```

CI runs the same tests on every push and pull request to main.

Use `-` for INPUT to read stdin. The script reads text, Markdown and HTML
source; never pass a PDF, DOCX, image or archive. It skips fenced code, inline
code, URLs, link targets and HTML tags. Exit code 1 means it found candidates,
0 means none.

**What a clean run means.** The language checks are a blocklist: they find
known US spellings, US date order and US words, so that they can be fixed. They
do not prove the text is en_GB or Belgian Dutch, because that would need a full
British dictionary and a reader. Report a clean run as "no known US patterns
found", never as "en_GB passed", and still read for British phrasing.

**Findings are candidates, not verdicts.** An em dash inside a verbatim client
quote, or "center" inside a product name, is a call for the reviewer. Judge each
finding, fix the clear ones, and list anything kept with the reason.

## Hooks

The plugin ships three hooks in `plugin/hooks/`:

- **Save check** (`check_deliverable.py`, after Write, Edit, MultiEdit and shell commands): runs `check_rules.py` on every `.md`, `.txt`, `.html` or `.csv` file in a `deliverables/` folder (a `google-ads-*.csv` file also runs `google_ads_bundle.py` on its folder, a `linkedin-company-list*.csv` runs `linkedin_files.py`), with `--arith`, with `--paid --rsa` when the file name says google-ads, rsa, paid, sea or ppc, and with `--terms` for every `brand/terms*.txt` in that job's storage root. Only hard findings go back to whoever saved the file: em dash, RSA length and count, totals and shares, locked terms, terms conflicts, a missing ad group column. Spelling and date candidates stay with the acceptance step. It runs in threads too. A shell command is checked only when it mentions `deliverables`, and then only for files changed in the last two minutes, so deliverables are still written with Write or Edit.
- **Publish gate** (`publish_gate.py`, before any MCP tool): when a tool matches a rule in `publish-tools.txt`, Claude Code asks for confirmation before the call, whatever the permission mode. Non-interactive runs cannot answer, so the call does not run. Add a connector's write tools to that file when it is connected, using the tool names it lists, never guessed ones.

- **Read-only threads** (`read_only_threads.py`, before any MCP tool): in the `data-puller`, `researcher` and `drafter` threads, a connector call that is not recognisably a read is denied. A read that is wrongly denied is added to the word lists in that script, with a test.

They run in exec form (`python3` plus the script path, no shell), so Windows needs no Git Bash, but `python3` must be on the PATH; see the plugin README. The gate has `onFailure: "block"`: when Python cannot start, the tools it covers are blocked. Its matcher in `hooks.json` is built from `publish-tools.txt`, so only those tools are affected; after changing the rules file, run `python3 plugin/hooks/build_matcher.py` (a test fails when they differ). A session-start hook reports a missing Python once.

Tests for both: `python3 -m unittest discover -s plugin/hooks/tests`, also run in CI.

## Reporting

End the review with one line, in the same style as the `Skills run` line:

`Rules checked: <mechanical rules run>. Judged by reading: <rules>. Not checked: <rules and why>.`

A rule that could not be checked (no Bash, wrong file type) goes under Not
checked. Never write that a rule passed when it was not run.

## Adding a rule

Add a row only for a rule Jordi has stated. Say how it is checked. If it can be
checked by script, add the check to `scripts/check_rules.py`, add a sample with
and without the problem to `scripts/tests/fixtures/` and a test to
`scripts/tests/test_check_rules.py`, and run the tests before relying on it.
