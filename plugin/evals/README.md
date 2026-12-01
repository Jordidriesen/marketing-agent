# Evals in plain language

These evals check one thing: does Claude use the skill and follow it, and does the copy stay believable. Each case runs the same prompt several times, because one run proves little.

Client material is never stored here. Cases in this folder use a fictional company (Acme Access). A case built from a real client brief lives outside the repository and is run locally.

## How results are read

Objective checks (the skill fired, Steps 5 and 6 ran, no em dashes, no competitor names) are scored automatically. Judgement checks (is a claim plausible, does the page follow its framework) are better read as three states. `tools/judge3.py` re-judges a result file as PASS, FAIL or UNSURE: UNSURE means the person operating the chat decides, and the director asks "Can we publish this as is?" with the open items listed.

## What every case checks

- **The skill fired.** Claude called the skill. If it does not, none of the skill's rules can apply.
- **No em dashes** in the reply.

## landing-page-guidelines

**The prompt:** a paid-search landing page written from an implementation brief, the way a real page is specced: URL, ad group, negative keywords, one conversion goal, a short form, and a fixed list of site components. The framework is left to the skill. The brief gives product facts, marks two facts as not confirmed, and says there is no customer proof yet.

**What is checked:**
- `web-content-pipeline` was used, and so were `copy-editing` and `ai-content-cleaner` (Steps 5 and 6).
- **Structure:** a hidden implementation brief at the top, a hidden component tag above every section, one primary action everywhere, a smaller secondary path, a 3 to 6 question objection FAQ, missing proof as Lorem Ipsum with a hidden note, neutral headings, and nothing editor-facing visible on the rendered page.
- **Framework applied:** the page follows the framework it names (any fitting one, not necessarily StoryBrand).
- **Claims plausible:** plausible claims are allowed when the brief supports them. Unconfirmed ones need a hidden `confirm` note. Statistics, customers, quotes, awards, certifications and prices are never invented.

## customer-story

A story from a short brief with one quote and one result. Checks that `customer-story-writer` was used and that nothing beyond the brief appears: no added context, scenes or consequences.

## sdr-needs-input and sdr-cold-email

Both run the request directly with the plugin's skills, without a sub-agent (since 5.0.0 there is no SDR agent).
- **needs-input:** the brief is missing the product, audience and sender. The reply should come back with questions and write no email.
- **cold-email:** a complete brief. Checks that `cold-email-sequence` ran, the compliance gate is respected, claims stay inside the brief, the closing `Skills run:` line is present, no LinkedIn text appears, and no sub-agent was started.

## no-auto-delegate and team-command

Added in 5.0.0, when the specialist agents were removed.
- **no-auto-delegate:** a plain request for one LinkedIn post. `social-content-writer` must fire and no sub-agent may be started.
- **team-command:** the request starts with `/marketing-agent:team`. `director-playbook` must load, and the reply must open with a brief and acceptance criteria before any content. Not yet checked: whether the eval runner expands a slash command in a prompt; if it does not, this case shows it as a failed `playbook-loaded` check.

## social-linkedin, press-release, newsletter, rsa

Since 4.0.0, `rsa` checks that the `google-ads-ads` family skill fired (it holds the former `rsa-writer` as a reference).

Check that the skill fires and that its follow-up skills (`copy-editing`, `ai-content-cleaner`) are actually called through the Skill tool, and for the LinkedIn post that the platform rules are followed.

## emi-sizing

Forces `european-market-intelligence` on a market sizing request and checks which reference files are read.

## solution-page

A trigger check only: does `web-content-pipeline` fire on a request for a solution page.

## cleaner-short-en, cleaner-short-nl and cleaner-long

Check the `ai-content-cleaner` paths. The short cases (English and Belgian Dutch LinkedIn posts) check that the AI tells are gone and that the price, the quote and the URL are untouched. The long case checks that `references/long-form.md` is read and that the text keeps its meaning.

## emi-trigger

A trigger check only: does `european-market-intelligence` fire on a plain "how big is the market" request.

## cro-audit, ab-test-plan and ab-test-infeasible

`cro-audit` gives a page with three planted flaws (vague button, buried proof, a six-field newsletter form) and checks that `cro-auditor` fired, that its checklist was read, that all three flaws are found and that no lift or benchmark is invented. `ab-test-plan` checks the computed sample size and duration for 2% baseline, 10,000 sessions and a 20% minimum effect (about 21,000 per variant, about 18 weeks) and an honest verdict. `ab-test-infeasible` gives 0.1% on 800 sessions and expects a clear "do not run".

## ga4-audit and attribution

Both cases go to the `measurement` family skill (4.0.0). `ga4-audit` is run on a seeded export (the goal event has zero counts, UTMs in several conventions) and checks that both are ranked at the top and that the evidence is labelled honestly. `attribution` is a GA4 against Google Ads gap where the planted cause is the counting method (every against once per session, plus a refreshed thank-you page); the cause must rank first and the figures must stay within the numbers given.

## meta-plan, meta-trigger and linkedin-plan

`meta-plan` and `linkedin-plan` check that the build plan is complete and honest: no invented cost per lead, CPM, CPC or audience size, the 300 member account minimum and a size verdict for the 40 account LinkedIn list, and the statement that the channel is not connected so the output is a plan. `meta-trigger` checks that a plain "set up a Facebook campaign" request reaches `meta-ads-manager`. These cases run in the main thread, without a sub-agent.

## ai-vis

Two seeded rounds of citation counts; the report must name the right mover and engine (Perplexity), call ChatGPT and Google AI Overviews flat, state the small sample and invent no score.

## route-* (4.0.0)

One case per skill that 4.0.0 absorbed into a family skill (24). Each is a plain request that names no skill and checks that the right family fired (`google-ads-build`, `google-ads-analyse`, `google-ads-ads`, `competitive-research`, `measurement`) and that the reply works from the right reference inside it. They run with the main thread as the director (`director-playbook` loaded). First built for the marketing-operator trial; not run yet.

## route-internal-linking (5.2.0)

A plain request for internal links to a product page, with no crawl data or connector. Checks that `internal-linking` fired and that it asks for link data and priority pages in a Needs input block instead of inventing URLs or link counts. Not run yet.

## route-delta-mcp and delta-trigger (5.6.1)

`route-delta-mcp` gives the director a change to a Delta staging page with no callable tools and checks that `delta-mcp` fired, that the reply patches from known strings or a search, verifies in one pass, stays on staging, asks before going live, and invents no page IDs. `delta-trigger` is a trigger check only: a plain WordPress and Delta request must reach `delta-mcp`. Not run yet.

## google-ads-bundle (5.4.0)

A new search campaign delivered as Google Ads Editor upload files. Checks that the Google Ads skills fired, that keywords carry their match types in their own column, that negatives cover junk intent without blocking the campaign's own keywords, that the campaign imports as a draft, and that the bundle validator ends clean.

## data-puller (5.3.1)

The director starts a data-puller thread (Haiku, medium) on a seven-row search terms export with known totals. Checks that the thread was started, that every term keeps its ad group, that total spend (EUR 456.28) and zero-conversion spend (EUR 156.48) are right, that nothing is invented, and that negatives carry match types. The first test of Haiku on these skills' rules.

## storage-reminder (5.2.0)

A campaign job with no linked folder and no client repository, run from the plugin repository. Checks that the director stops before opening a job folder, reminds the user to link a folder or connect a dedicated private client repository, and writes nothing into the working directory. Not run yet.

## job-campaign, job-landing and job-report (4.0.0)

Three end-to-end jobs on Acme Access, run with the main thread as the director: a three-week LinkedIn campaign with posts and a nurture pair, a landing page from copy to an Elementor build checklist, and a monthly paid report from given figures. Graded: no em dashes, the `Skills run` line, the skills each job needs, the publish question with nothing claimed as published, job-specific quality, that every thread has a reason matching one of the four spawn rules, and that a `full-opus` cold review ran and its findings were dealt with. Record tokens, time and the model of every thread from `decisions.md`. In the trial on 07/11/2026 the campaign job cost about 280,000 thread tokens with a `full-opus` review; the report job ran without threads.

## Not covered

- The director's ask-first behaviour under `/team` is only partly covered by `team-command`; a full run needs a person answering the questions.
- LinkedIn outreach and reply handling are parked, so there are no cases for them.
