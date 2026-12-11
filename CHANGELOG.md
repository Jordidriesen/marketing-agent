# Changelog

All notable changes to this skill library are documented here. Individual skills may also carry their own `metadata.version` in their `SKILL.md` frontmatter for finer-grained history.

## [Unreleased]

## [6.1.0] (11/12/2026)

Replaces the unmerged 5.7.0 branch. The GSAP skill and motion rules now live in `delta` 0.4.0.

- `web-developer` and `director-playbook` 4.1.0 route JavaScript-driven motion to `delta:gsap-animation`.
- `cold-reviewer` flags literal motion values, content hidden at rest and movement without a reduced-motion branch.
- The brand kit template's `design.md` has a Motion section.

## [6.0.0] (11/12/2026)

Web building moves to the `delta` plugin, so no web skill exists twice. Breaking: `frontend-design`, `astro-site` and `delta-mcp` are no longer in this plugin.

- Install `delta` 0.2.0 or later for web design, verification, Astro, Delta and WordPress work. `wordpress-development` is no longer called.
- `web-developer`, `director-playbook` 4.0.0, `seo-audit`, `cro-auditor`, `measurement` and other skills point to the `delta:` names.

## [5.8.0] (11/12/2026)

Safety boundaries that were only written down are now enforced. 5.7.0 is the GSAP branch, not yet merged.

- **Publish gate:** LinkedIn Ads create, update and upload calls ask first (before, only delete did). Delta restores, sitewide asset or script writes and any `status: publish` input ask too.
- **Read-only threads (new hook):** `data-puller`, `researcher` and `drafter` are denied any connector call that is not recognisably a read.
- **Docs:** the save check does look at shell writes; `non-negotiables` and `director-playbook` now say how.

## [5.6.2] (11/12/2026)

- **`frontend-design` 2.6.2:** three rules adapted in outline from `google-gemini/demolab`'s `gemini-frontend-design` (Apache-2.0): content-first pages (posts, docs, dashboards, tools) open into their content with no marketing hero; picking one of a few options uses a segmented control, tabs, radios or a select, not a row of buttons; and no guessed, hotlinked or unchecked image URL. The image rule is a Floor gate, the other two are Reflex. Not imported: its fixed sizes, durations and viewports, its image tool and its stack assumptions.

## [5.6.1] (01/12/2026)

A Delta skill, so Delta sites are built with fewer, smaller calls.

- **`delta-mcp` 1.0.0 (new, 53 skills):** how to work on a Delta WordPress site through its MCP: the ability names and what each costs, patching with a known string or a search instead of reading whole pages (`get-component` returns the same content several times), one call per target, one scripted verification pass per page, and the traps found on a real build (selectors that do not depend on a component marker, specificity against site.css, scripts that run before GSAP loads, stale ScrollTrigger positions, buttons whose text node must not be overwritten). It states no design value and holds no site notes: page IDs and protected pages belong to the project. Its description fires on WordPress and web build work, on a Delta connector being present, and on Delta, its abilities or its CSS files being named.
- **Wired in:** `web-developer` loads it before the first Delta call, `director-playbook` 3.6.1 names it on the web build route, `frontend-design` 2.6.1 points to it in the stack step, `mcp-efficiency` 1.1.0 has a Delta row, and `CONNECTORS.md` lists the connector.
- **Publish gate:** Delta abilities that publish, delete or trash ask first, whatever the permission mode. Page and component patches on staging stay ungated so building is not interrupted. One new hook test.
- **Evals:** `route-delta-mcp` (director route, no invented page IDs, patch-first and one-pass verification) and `delta-trigger` (plain WordPress and Delta request fires the skill). Not run yet.

## [5.6.0] (27/11/2026)

Measured web checks and a component method, with design values kept out of the skill.

- **`frontend-design` 2.6.0:** `scripts/verify.mjs` runs read-only Playwright checks (overflow, console and request errors, links, images, axe, focus, reduced motion, budgets, above the fold, inventory diff for redesigns, JSON-LD, tag hosts) and design rules as assertions (`filled`, `alignBottom`, `forbidPair`, `background`, `onlyTokens`). It holds no design value: viewports, budgets, tokens, selectors and rules come from a config the design system or the brand kit fills. Without a value it reports `Not verified`. `--self-test` proves the checks by catching 13 planted violations on a fixture page. New `references/verification.md` and `references/component-system.md` (components by family, tokens by role, gaps logged, checks over reminders). The sweep, hero-first step and Floor gates now use the design system's viewports and sizes instead of fixed ones, and a Values rule says the skill states no house look.
- **Chrome DevTools MCP:** the publish gate now asks before its state-changing calls (click, drag, fill, form fill, typing, keys, uploads, dialogs, script evaluation, logpoints, closing a page) and before any extra HTTP header is set; reads, traces, Lighthouse and display emulation stay ungated. Tests added. `verification.md` has a section on when to use it (slow-page diagnosis, matched styles, emulated states, throttling stated beside every number). `seo-audit` 1.7.0 uses trace insights in the Core Web Vitals step, `component-system.md` and the `web-developer` profile use the style read to find page-specific overrides, `security-policy` 1.2.0 names it. `cro-auditor` 1.2.0 and `measurement` 1.3.0 mention it as optional evidence.
- **Brand kit template:** `design.md` gained a Verification section (viewports, budgets, above-the-fold selectors, touch target, analytics hosts, tags, rules).
- **Publish gate:** Playwright MCP calls that change state (code, evaluate, typing, form filling, uploads, key presses, dialogs) always ask, and a click asks when the element reads like publish, send, pay, delete or save. Reading, navigating and screenshots stay ungated. Rules in `publish-tools.txt`, 3 new tests.
- **`security-policy` 1.1.0:** browser automation is read-only on a live site.
- **`web-developer` and `cold-reviewer` profiles:** the developer verifies on the design system's values and states none of its own; the reviewer judges the verification report and screenshots as evidence and never runs a browser. **`director-playbook` 3.6.0:** a web build's acceptance criteria include a verification run.
- **`--inventory-only` mode** needs no design values, so `seo-audit` 1.6.0 (rendered JSON-LD), `cro-auditor` 1.1.0 (form fields, console errors, above the fold when the design system supplies viewports) and the GA4 audit in `measurement` 1.2.0 (tag hosts fired before consent, with analytics and ad requests recorded but never sent) use the same script. The self-test also covers the redesign baseline diff, breakpoint discovery, tag detection, touch targets and this mode (15 planted violations, 6 further checks). It found one real flaw before release: `alignBottom` compared cards that stack on narrow screens, and now compares only items that sit side by side.
- **Credit:** ideas adapted in outline from `arla6ka/design.how` (`build-design-system`) and `SandroHub013/awwwards-skill` (performance budgets as a design-system value). Neither repository states a licence, so no text was copied. Not adopted: the Awwwards skill's scroll, WebGL and award workflow, which conflicts with the Delta and no-bloat direction.

## [5.5.1] (24/11/2026)

- **Modern Web Guidance as a companion skill** (Apache-2.0): `frontend-design` 2.5.1, `astro-site` 1.1.0 and the `web-developer` profile search it before building patterns the platform now handles natively, and the redesign audit runs its `legacy-scan` when the code is in reach. It decides the implementation, never the look. Listed in the README.
- **Project rules respected:** a client project's own design system or UI rules in `AGENTS.md` or `CLAUDE.md` decide components and code; the brand kit decides the look; conflicts are reported. No design system is added to a project that has none unless asked.
- **Not adopted:** Astryx (Meta), a React 19 and StyleX design system that only fits projects built on it; the project-rules line covers a client app that uses it.

## [5.5.0] (24/11/2026)

Design and video skills reviewed against six outside skills.

- **`frontend-design` 2.5.0:** from `unslop` (CC BY 4.0, credited in `LICENSE-unslop.txt`): a how-much-to-change step (heavy, light or no clean-up) and a five-line direction (product, character, world, moments, signature) in the redesign protocol, working in passes, its AI tells and a template check in `taste.md`, and a new section on dashboards, product previews and charts. From `make-interfaces-feel-better` (MIT): the review report now has `quick` and `full` modes, a coverage table, considered-but-rejected candidates and a `Block`, `Needs changes` or `Approve` verdict; its other rules were already in place.
- **Product illustration:** the one exception to the no fake screenshots rule. A simplified view of the brand's own product, agreed in the plan, built from its real tokens, icons and words, never showing a screen, feature, customer or figure that does not exist. Built with `stageshow` when it is installed.
- **Companion skills:** `ffmpeg-skill` (editing existing footage and video delivery) and `stageshow` (product illustrations and UI scenes) are routed to from `launch-video` 1.2.0, `frontend-design`, the `graphic-designer` and `web-developer` profiles and the director's new Design and video discipline notes, used only when installed. The README lists how to install them.
- **Not adopted:** `ghost-editor` (macOS-only rendering, sends frames to Google Gemini) and `bang-motion` (overlaps the Hyperframes route, loads its libraries from a CDN).
- **`director-playbook` 3.5.1.**

## [5.4.0] (23/11/2026)

Upload-ready files and a learning loop, from the research into how marketing teams run AI.

- **Google Ads Editor bundle:** Google Ads work also ships as Editor CSV files: campaigns (imported as `Scratchpad` or `Paused`, never `Enabled`), ad groups, keywords with their match type in `Criterion Type`, negatives at ad group or campaign level with theirs, RSAs, sitelinks and callouts. Format in `google-ads-build`'s `references/google-ads-exports.md` (synced to `google-ads-ads` and `google-ads-analyse`). `scripts/google_ads_bundle.py` checks character limits, exclamation marks in headlines, match types, symbols in keyword text, duplicates, ad groups the bundle does not define, RSA minimums, and negatives that would block the bundle's own keywords.
- **LinkedIn files:** company lists for Matched Audiences in LinkedIn's format (from `abm-plan`, `account-brief` and `linkedin-ads-manager`), and campaign and ad files filled from the account's own Campaign Manager templates kept in `brand/linkedin-templates/`, never guessed. `scripts/linkedin_files.py` checks identifiers, personal-data columns, duplicates and template headers. Contact lists are never built by the plugin.
- **Save hook validates upload files:** `.csv` in `deliverables/` is now checked; a `google-ads-*.csv` runs the bundle validator on its folder and a `linkedin-company-list*.csv` runs the company-list check.
- **Learning loop:** new `brand-learnings` skill and command (52 skills). `brand/learnings.md` holds what has worked, with numbers, period and confidence; the director copies the relevant rows into every brief under **What we already know**. `paid-ads-report-writer`, `ab-test-planner`, `google-ads-ads` (ad-copy-tester), `google-ads-analyse` and `measurement` end with proposed learning lines, written only after a yes.
- **Voice examples:** `brand/voice-examples.md` per brand, logged from approvals and rejections at the publish question after a yes; drafting skills and the drafter read it, and the cold reviewer gets it as criteria. A quarterly calibration compares the reviewer's voice verdicts with the user's own.
- **Single pieces go to their command:** the README lists the research, analysis and writing commands; `/team` runs a single piece through its own skill without a job folder.
- **Connectors per job:** the brief names the connectors a job needs; anything else is a reason to ask.
- **`director-playbook` 3.5.0**, client repository template with `learnings.md`, `voice-examples.md` and `linkedin-templates/`.
- **Tests:** 5 validator tests in `scripts/tests/` and 2 more hook tests, all in CI. New eval `google-ads-bundle`.

## [5.3.2] (23/11/2026)

- **Hooks run without a shell.** Both hooks use exec form (`command` plus `args`), so Claude Code starts `python3` directly instead of through bash. On Windows without Git Bash, the hooks no longer fall back to PowerShell, which caused the "Git Bash wasn't found" notice. Tested live on Linux; not yet on Windows.
- **Save check also after PowerShell commands** that mention `deliverables`.
- **Publish gate fails safe:** `onFailure: "block"`, and its matcher now covers only the tools in `publish-tools.txt` (built by `plugin/hooks/build_matcher.py`; a test keeps them in step). Without Python, those tools are blocked instead of let through; every other tool keeps working. Rules are now case-sensitive, as the matcher is.
- **Session-start check:** a hook that confirms Python 3 can start, so a machine without it shows one failure at session start. Tested live by renaming the interpreter: the session check and the gate failed as designed, and an ungated write still worked.
- **Documented requirement:** `python3` on the PATH (on Windows, the Microsoft Store Python provides it; the python.org installer does not by default).

## [5.3.1] (20/11/2026)

- **Save check covers shell writes:** after a shell command that mentions `deliverables`, the hook checks every deliverable file under the working directory changed in the last two minutes.
- **Thread costs in `decisions.md`** (`director-playbook` 3.4.0): each thread's token count and duration from the Agent result, and a closing total per job. Main-thread tokens are not reported to the director and are left out.
- **Publish gate:** Zapier changes to skills, actions and connections, SEOgets changes, and Google Drive access requests now ask first.
- **Skill first, then questions** (`director-playbook` 3.4.0): the director loads the skill a request maps to before asking for missing inputs. In the route evals on 5.3.0, the failed runs were the director asking for missing data without loading any skill, never a wrong skill.
- **Main thread does not mean no threads:** being asked to run a job in the main thread no longer stops the spawn rules or the cold review. The job-campaign eval on 5.3.1 scored 0.875 because the director read it that way and skipped its `full-opus` review.
- **Eval results (20/11/2026):** all 25 route cases at 1.00 after the skill-first fix (on 5.3.0, 14 of 25 were at 1.00 and the rest between 0.44 and 0.89, with no wrong skill picked); `data-puller` 1.00 on 3 runs; `job-campaign` 1.00 with a `full-opus` cold review as a thread (31,532 tokens). Eval spend: about $17.
- **Version numbers** on the nine skills that had none (1.0.0).
- **New eval `data-puller`:** a search terms export audited in a data-puller thread on Haiku at medium; checks the ad group beside every term, correct totals, and no invented figures.

## [5.3.0] (20/11/2026)

The two hardest rules move from instructions into code.

- **Save check hook** (`plugin/hooks/check_deliverable.py`): every `.md`, `.txt` or `.html` file saved in a `deliverables/` folder runs through `check_rules.py`, with the flags its file name calls for and the brand's terms files. Hard findings only (em dash, RSA lengths and counts, totals and shares, locked terms, ad group column) go back to whoever saved the file, threads included. Tested live: it fires in the main thread and in a drafter thread.
- **Publish gate hook** (`plugin/hooks/publish_gate.py`, rules in `publish-tools.txt`): any MCP tool that publishes, sends, spends or changes an account asks for confirmation first, also under `bypassPermissions`. Covers send, publish, schedule and delete verbs on any connector, Zapier write actions, OpenSEO runs that spend credits, and WordPress abilities that change the live site (Novamira and other MCP adapters). Building on a draft stays ungated.
- **`director-playbook` 3.3.0:** the one-level thread rule is stated as a choice (Claude Code allows nesting; this plugin does not), a Hooks rule in section 0b, and acceptance notes that the save hook already ran.
- **`graphic-designer` and `web-developer` can no longer start agents**, matching the other profiles; lint now fails any profile that can. Profiles say deliverables are written with Write or Edit, so the save check runs.
- **Tests:** 9 hook tests in `plugin/hooks/tests/`, run in CI.
- **Release workflow** (`.github/workflows/release.yml`): every push to `main` whose `plugin.json` version has no release yet creates the `v<version>` tag and a GitHub release, with that version's CHANGELOG section as the notes (`scripts/changelog_section.py`). Run it by hand with a version and a commit to backfill an older release.

## [5.2.1] (20/11/2026)

- **`data-puller` threads run Haiku at `medium` effort** instead of `low` (`director-playbook` 3.2.2, the profile and the README). Medium is Haiku 5.5's default, so the director no longer turns it down for bulk pulls.

## [5.2.0] (19/11/2026)

Where a job lives, a new internal linking skill and a British English pass.

- **Storage is resolved before a job opens** (`director-playbook` 3.2.1, new `references/storage.md`): a linked local folder first; otherwise a dedicated, private client repository on GitHub or GitLab that passes four checks (not a plugin repo, a `.marketing-client.yaml` naming the brand, private, reachable); otherwise no files are written, the brief and plan are given in the reply marked as not saved, and the user is reminded to link a folder or connect the client's repository. Never the session's working directory. Branch per job, commit per step, push agreed once per job.
- **`templates/client-repo/`**: marker file, README, `.gitignore`, `brand/terms.txt`, `jobs/` and `assets.md`. CI for client repositories follows once one exists.
- **Safety net:** `marketing-jobs/` and `/jobs/` are ignored here, and `lint_skills.py` fails on client material in this public repository.
- **New `internal-linking` skill** (51 skills): problem list from an OpenSEO site audit (orphans, broken links, outbound counts), and a paced link table (source, target, anchor, placement) from a crawl export. A live audit on 19/11/2026 confirmed OpenSEO returns no inbound counts or link-level rows. Wired into `seo-audit`, `content-references`, the playbook, discipline notes and CONNECTORS.
- **Terms files** move to `<storage root>/brand/terms.txt` and `brand/terms-<product>.txt`.
- **en_GB clean-up:** 177 US spellings changed in 52 files. File and reference names, Google Ads product names, Rank Math, schema.org types and the agents' `color` key are unchanged on purpose.
- **Evals:** `route-internal-linking` and `storage-reminder` added. Compared with 5.0.0 on 19/11/2026: storage-reminder 0.67 to 1.00, route-internal-linking 0.33 to 0.78; team-command, rsa and no-auto-delegate at 1.00.

## [5.1.0] (19/11/2026)

- **`plan.md` in the job folder** (`director-playbook` 3.1.0): one row per step with dependencies, owner, status and output, edited by the director only; a reopened job resumes from it. Send-backs revise the draft.
- **`check_rules.py` gets three checks:** `--rsa` (headline 30, description 90, stated counts), `--arith` (table totals and share columns), `--terms` (locked brand and product terms, with conflicts between files reported).
- **Tests for every check** in `non-negotiables/scripts/tests/`, run in CI.

## [5.0.0]

Fewer moving parts. Breaking: thirteen menu commands and twelve agents are gone.

- **One command: `/marketing-agent:team`** (was `/0-marketing`). It turns the main thread into the director, as before. The other thirteen `0-` shortcuts are removed: they started a specialist as a sub-agent, which could not start threads and skipped the brief, the review and the publish question. Every skill still triggers on its own and is in the menu as `/marketing-agent:<skill>`.
- **Six thread profiles instead of fifteen agents.** New: `data-puller` (bulk pulls to a findings file, Haiku by default), `researcher` (research that needs judgement), `drafter` (parallel drafting from a finished brief). Kept: `graphic-designer`, `web-developer`, `cold-reviewer`. Removed: `campaign-strategist`, `competitive-intel-analyst`, `content-writer`, `email-marketer`, `localization-specialist`, `performance-marketer`, `performance-reporter`, `sales-enablement-specialist`, `sdr-specialist`, `seo-geo-specialist`, `social-media-specialist` and `marketing-director` (with `settings.json`, which set it as the Claude Code main agent). Every profile description now starts "Thread profile for the director", so none of them pulls in work on its own.
- **What the specialists knew is kept.** `director-playbook/references/discipline-notes.md` holds each discipline's connector order, routing and hand-offs; the director reads the section before a step and pastes it into every thread brief. Hard limits moved into the skills, so they hold when a skill runs directly: a new shared `outreach-rules.md` in `account-brief`, `abm-plan`, `cold-email-sequence` and `battlecard`; four locale checks in `content-translate`; draft-only lines in `newsletter-writer` and `email-sequence-hubspot-brevo`; a Needs input rule in `non-negotiables`.
- **`director-playbook` 3.0.0:** model table and request table on the new profiles, a Notes column pointing at the discipline notes, and a `Discipline notes` line in the thread brief template.
- **Skills:** 24 files no longer name removed agents; they point at skills or the reporting step instead.
- **Evals:** the 17 `routing-*` cases are removed (they graded which agent was picked). Eleven prompts that started with "Use the X agent" now ask for the work in the main thread; the `sdr-*` cases check that no sub-agent was started. New: `no-auto-delegate` and `team-command`. Not run.
- **Lint:** every agent description must start with "Thread profile".

Update: `claude plugin marketplace update marketing-agent`. If marketing-operator is still installed, uninstall it.

## [4.0.1]

- **`director-playbook` 2.0.1:** a fixed order for the end of every reply (Rules checked, Skills run, then the publish question as the last line). The first `job-campaign` run on 08/11/2026 passed every criterion except the publish question, because step 10 and the skill-check rule both claimed the end of the reply.
- The recheck after review fixes is now defined: the rules script on every changed file and a re-read of each fixed point; a second review only when the fixes went beyond the findings.

## [4.0.0]

The marketing-operator trial is merged in, and the separate operator plugin is removed. Breaking: 24 skills and `google-ads-tool-map` no longer exist as separate skills.

- **The director works like the operator.** Through `/0-marketing` the main thread becomes the director: it writes the brief in a job folder (`brief.md`, `decisions.md`, `research/`, `deliverables/`), does the work with the skills itself, and starts a specialist thread only under four rules (parallel work, a noisy data job, a cold review, a job that needs a profile's own model). Model and effort are passed per thread from a table and logged. Kept from the old director: acceptance criteria written before the work and copied into every brief, ask before proceeding, ask before publishing, the skill-line check. `director-playbook` 2.0.0 holds it all.
- **Review tiers and a cold reviewer.** New `cold-reviewer` profile (Read, Glob and Grep only; reports, never edits). Tiers `none`, `light` (Sonnet, medium), `full-sonnet` (Sonnet, high) and `full-opus` (Opus, high), with a default per kind of job and a user override. In the trial a `full-opus` review caught stretched product facts, a second call to action, a self-contradicting consent rule and unchecked platform claims that both setups had let through.
- **Brief template:** what the brand sells is copied word for word from the request or brand kit, so threads and the reviewer judge claims against the same line.
- **Five family skills** replace 24 skills, which live on as references with their trigger phrases kept in the family descriptions: `google-ads-build` (campaign-architect, sea-keyword-research, bid-strategy-advisor, budget-optimizer), `google-ads-analyse` (full-account-audit, search-term-auditor, quality-score-doctor, pmax-decoder, geo-, device- and ad-schedule analysers, auction-insights-monitor, conversion-tracking-auditor, disapproval-diagnoser, landing-page-matcher), `google-ads-ads` (rsa-writer, ad-copy-tester), `competitive-research` (competitor-analysis, competitive-landscape, content-gap-mapping, competitor-teardown), `measurement` (metric-detective, ga4-audit, attribution-readout). 50 skills in all, against 69. Every mention elsewhere points at the family and the reference.
- **Specialists are thread profiles.** Each agent file starts with a note on reading the job folder, writing to the given path and leaving the rule script to the director. `marketing-director` loses its tool allowlist (it does the work now) and preloads `director-playbook`.
- **Agent Skills spec alignment:** every path in a skill now resolves from that skill's own root. Eight shared reference files keep one source of truth and are copied into the skills that use them by `scripts/sync_shared_refs.py` (mapping in `scripts/shared-refs.yaml`); CI fails when a copy is out of date. The GA4 export protocol is flattened to one level. Reference files over 100 lines start with a contents list. `non-negotiables`, `security-policy`, `content-references`, `mcp-efficiency` and `director-playbook` are hidden from the menu. CI also runs the `skills-ref` validator, report only for now.
- **Evals:** 24 `route-*` cases (one per absorbed skill) and three `job-*` end-to-end cases with a review-tier grader; the `ga4-audit`, `attribution` and `rsa` graders point at the families. Not run.
- **Removed:** the marketing-operator plugin and its marketplace entry. Uninstall it if you installed it.

## [3.2.0]

- **The director now works in the Claude app.** `/0-marketing` used to start `marketing-director` as a sub-agent, and a sub-agent cannot start sub-agents, so the director could never call a specialist (found in the report comparison on 7 Nov 2026). `/0-marketing` now loads the new `director-playbook` into the main thread, which becomes the director and delegates through the Agent tool.
- **`director-playbook` 1.0.0** (hidden from the menu) holds the director's instructions, moved unchanged from the agent file. The `marketing-director` agent preloads it, and says so in one line when it is started as a sub-agent instead of trying to work.

## marketing-operator 0.2.0

- **Self-contained.** The operator carries every skill and thread profile it uses and no longer needs marketing-agent. The skills were generated once from marketing-agent 3.1.2 (read only) and are this plugin's own copies from now on. Install it instead of marketing-agent in a test session, not next to it.
- **Five family skills** hold 24 former skills as references: `google-ads-build`, `google-ads-analyse`, `google-ads-ads`, `competitive-research`, `measurement`. Their descriptions keep the old trigger phrases. The former `google-ads-tool-map` is a shared reference in the three Google Ads families. 44 single skills are copied unchanged apart from names and paths; `non-negotiables`, `security-policy`, `content-references` and `mcp-efficiency` are hidden from the menu. 49 skills in all, against 69.
- **Thread profiles** copied from marketing-agent with their skill names pointing at this plugin.
- **Model table** in `operator-routing` (section 3b): model and effort passed explicitly on every spawn and logged in `decisions.md`. Haiku for bulk data pulls is marked untested.
- **Evals** moved to `operator/evals/`, plus 24 routing cases, one per absorbed skill. Not run. `plugin/evals/` is back to its state before the operator was added.
- marketing-agent is unchanged: its skills, agents and evals match 3.1.2; only the 3.1.3 version number stays.

## marketing-operator 0.1.1

- **Runs in the main thread in the Claude app.** `/0-operator` no longer asks for an agent switch: it loads `operator-routing` into the main thread, which becomes the operator and can start threads. The Claude app does not appear to apply a plugin's default main agent, and a forked or sub-agent operator cannot start threads.
- The operator's full instructions moved from the agent file into `operator-routing` (sections 0 and 0b), so the agent and the shortcut follow the same text.
- Comparison evals: the `-operator` prompts load `operator-routing` in the main thread; the `-director` prompts call `marketing-director` as a sub-agent, as it runs in the app today.

## [3.1.3] and marketing-operator 0.1.0

- **New experimental plugin `marketing-operator`** in the same marketplace (`operator/`): one main agent that runs the marketing-agent skills itself, keeps the job's state in a job folder (`brief.md`, `decisions.md`, `research/`, `deliverables/`), and spawns sub-agent threads only under four rules (parallel, noise, fresh eyes, model or tools). It holds no copies of skills: it calls `marketing-agent:` skills and profiles. Shortcut `/0-operator` works only when the operator is the session's main agent, because a forked sub-agent cannot start threads.
- **Comparison evals:** `compare-campaign`, `compare-landing` and `compare-report`, each as a `-director` and an `-operator` case with the same prompt. Not run yet.
- `marketing-agent` itself is unchanged apart from the evals.

## [3.1.2]

- **`web-developer` on Opus** (effort medium): page builds run long chains of tool calls on live sites.

## [3.1.1]

- **Models and effort rebalanced:** `marketing-director` and `graphic-designer` on Opus, every other specialist on Sonnet, all agents at medium effort.

## [3.1.0]

- **Connector access fixed.** `campaign-strategist`, `content-writer`, `social-media-specialist`, `email-marketer`, `sdr-specialist`, `sales-enablement-specialist` and `localization-specialist` had a fixed `tools` list, which shut out every connector (MCP) tool: `email-marketer` could not reach Brevo, `social-media-specialist` not Typefully. They now use `disallowedTools` with the same built-in restrictions as before (for example no Bash where there was none), and keep all connector tools.
- **Non-negotiables preloaded.** Every agent has `skills: ["marketing-agent:non-negotiables"]` and a rule line to load it through the Skill tool if the preload did not land.
- **Model and effort per agent.** Opus for strategy, research judgement, writing, design, code, paid media and localisation; Sonnet for SEO data work, social, email, reporting, SDR and sales enablement. Effort high or medium per agent, and a `maxTurns` limit on every specialist so a stuck run returns partial work instead of running on. Table in `plugin/README.md`.
- **`marketing-director` runs the team better:** independent specialists start in parallel in one message, long research runs in the background, checkpoints use `AskUserQuestion`, send-backs continue the same specialist with `SendMessage` instead of starting over, and stages of a larger request show as tasks. Tools added: `SendMessage`, `AskUserQuestion`, `TaskCreate`, `TaskUpdate`, `TaskStop`.
- Not tested in a live session yet: whether the namespaced skill preload loads, and the routing evals.

## [3.0.1]

- **Figma skill names:** `web-developer` and `frontend-design` 2.4.1 call the Figma plugin's skills by their real names, `figma:figma-design-to-code` and `figma:figma-use`; without the plugin prefix the agent could not find them.

## [3.0.0]

Design and web split into two agents. Breaking: the `creative-specialist` agent and the `0-creative` shortcut are renamed.

- **`creative-specialist` is now `graphic-designer`.** It owns fixed-format visuals: social and ad visuals, email templates and email visuals, print, decks, logos, imagery and short video, in Canva, Affinity, Figma Weave and Adobe. `frontend-design` moved out of its skill list. Shortcut `0-creative` is now `0-design`.
- **New `web-developer` agent** and `0-web` shortcut. It owns anything that ships as a page or code: WordPress (Elementor, Breakdance, Gutenberg) and Astro builds, redesigns and reviews, Figma to code, performance, accessibility and in-page schema. It calls `wordpress-development:wordpress-page-build` and `wordpress-development:wordpress-plugin-development` from the separate WordPress plugin and says so when that plugin is missing. It uses outside skills (the Figma plugin's skills, `transitions-dev`, `pick-ui-library`, Impeccable) only when they are installed.
- **`marketing-director`** routes to both, with a design and build split: copy first, then visuals, then the build.
- **New skills:** `affinity-workflow` 1.0.0 (Affinity by Canva through its local connector: SDK docs first, small scripts, a render after every change, manual checklist as fallback), `email-design` 1.0.0 (email templates and visuals for Brevo, HubSpot or Canva), `astro-site` 1.0.0 (Astro builds, version-agnostic, reads the project's docs before using an API).
- **`canva-workflow` 2.1.0:** checked against the live Canva tools. The generate route now uses `create-design` for designs without a brand kit and the legacy `generate-design` (or `request-outline-review` then `generate-design-structured` for decks) only for on-brand work, since `create-design` cannot apply a brand kit. Local files upload through `create-upload-url`. Adds `remove-background`, `separate-image-layers`, `generate-image`, `copy-design`, `merge-designs` and the gated `create-video` route.
- **`figma-weavy-workflow` 2.1.0:** run path rewritten against the live Figma Weave tools, including the direct one-model route (`weave_find_model`, `weave_run_model`) and the cost gate on every run.
- **`frontend-design` 2.4.0:** stack routing to the WordPress plugin and `astro-site`, a Figma design-to-code step, an optional Impeccable check in the sweep, outside skills referenced instead of copied, and new gates in `taste.md` and `gates.md` drawn from Impeccable's public pattern gallery, rewritten in this library's words. `motion.md` points to `transitions-dev` for ready-made CSS.
- **`launch-video` 1.1.0:** the HyperFrames by HeyGen connector first, the CLI as fallback.
- **`creative-brief` 1.3.0:** routes for Affinity and email design, web deliverables handed to `web-developer`, Mobbin as an optional reference source.
- **`mcp-efficiency`:** identity calls for Figma `create_session`, Canva brand kits, Affinity, WordPress MCPs and HyperFrames; cost and approval rules for Canva, Figma Weave and WordPress MCPs.
- **Connectors:** the plugin's `.mcp.json` is removed (Canva, Figma, HubSpot and Notion are account connectors and ran twice). `CONNECTORS.md` adds Affinity, HyperFrames, page-builder and WordPress MCPs, Rank Math, Relume and Mobbin, drops Ahrefs and Airtable from the status list, and records which connections were unfinished on 5 Nov 2026.
- **Evals:** `routing-creative` now expects `graphic-designer`; new `routing-web` expects `web-developer`. Not run yet.

Also in this release (listed as unreleased before):

- **`frontend-design` 2.3.0:** selective additions from Hallmark (MIT), no new skills. New `references/gates.md` ranks findings as Floor (never waived), Reflex (waived on the record with a page-specific reason) or Finish, and review mode tags every finding with a tier. Build mode builds the hero first and ends with a new Part 5 sweep that includes a fresh-context cold review. Redesign mode records an inventory of links, forms, handlers and headings before changing anything and diffs it afterwards. New gates: the fake send, the stock email-signup close, the accented word, an italic word in a roman heading, the echo, the thin section, the crowded head, the photo wall, `minmax(0, 1fr)`, `overflow-x: clip` and a capped container at 1920. The brand kit still outranks Reflex and Finish. Not imported on purpose: theme dealing, the build log, the word-count caps and the CSS stamp. Not run against a live build yet.
- **`non-negotiables` 1.0.0:** a shared reference listing the hard rules for every deliverable (no em dashes, en_GB, Belgian Dutch, no invented facts, ad group beside every paid keyword, no sending or publishing without a yes), each marked mechanical, judgement or process. `scripts/check_rules.py` runs the mechanical ones as a blocklist (em dashes, common US spellings, US date order and vocabulary, Netherlands-only Dutch words from the `ai-content-cleaner` Belgian section, keyword tables without an ad group column). Tested on seeded samples only; no eval yet.
- **`marketing-director`:** writes acceptance criteria into every multi-step brief and gives each deliverable a verdict (Accepted, Drift, Gap or Extra) against them. Tools now include Skill and Bash, Bash for running `check_rules.py` only.
- **Bash for the cleaner's Unicode pass:** `content-writer`, `sdr-specialist` and `sales-enablement-specialist` are told to run `ai-content-cleaner`, whose Unicode pass runs `unicode_audit.py`, but had no Bash to run it. Each now has Bash. They also have Write, so this widens what they can do; their instructions are unchanged.

## [2.9.0]

`frontend-design` 2.2.0: selective additions from dembrandt-skills (MIT), no new skills.

- **References:** a fixed slot model for repeated components, separator and borderless-region rules and "cause and effect stay close" in `layout-and-accessibility.md`; defined-edge, accent-border-versus-radius, one-button-radius and text-shadow rules; a status colours section in `type-and-colour.md`; a "Waiting" section in `motion.md` (loader by wait length, fix the request before dressing the wait, the cursor is not a loading state); estate consistency and an optional measured baseline in `redesign-protocol.md`.
- **Step 0:** an optional dembrandt token extraction (CLI or MCP) for the client's own sites, treated as data under `security-policy`, with a by-eye fallback. Not run in this release; untested against the live tooling.
- **Not imported on purpose:** the button scale ban, disabling submit until valid, `ease-in` exits, HSL state derivation, the 14px floor, `clone-website` and the app-UI skills.

## [2.8.1]

Phase D of the gap-closing work: AI visibility, the agent wiring, and the measurement of what all seven new skills cost to list.

- **`ai-visibility-tracker` 1.0.0:** a repeatable protocol, not an automated score: a versioned prompt set (`references/prompt-set.md`), a dated check protocol per engine, a citation log (`references/citation-log.md`), a read of Search Console's generative AI report and of AI referrals in GA4, and a round-over-round movement report with the sample stated. Nothing is reported as movement before round 2. Eval `ai-vis` (two seeded rounds, 3 runs): the skill fired 3 of 3 (0 of 3 before); the right mover and engine were named 2 of 3 with the binary judge and 3 of 3 with the three-state judge; invented scores 0 of 3 before the skill against 2 of 3 (binary) and 3 of 3 (three-state) after.
- **Agent wiring:** `seo-geo-specialist` owns `ai-visibility-tracker`; `performance-reporter` owns `ga4-audit` and `attribution-readout`; `performance-marketer` owns `meta-ads-manager` and `linkedin-ads-manager`; `content-writer` owns `cro-auditor` and `ab-test-planner`. The director's reporting line and the four `0-` shortcuts mention the new work. Routing eval, four plain requests that name no agent, 2 runs each: **2 of 8 correct before, 7 of 8 after**. The one miss is a run where the main agent answered without calling any subagent.
- **Cost of listing the new skills:** the descriptions of model-invocable skills total 10836 characters across 58 skills on 2.6.3 and 13319 across 65 skills now; agent descriptions total 5160 characters before and 5430 now. Together that is about 688 tokens more in every session where the plugin is installed. The new descriptions start with "Always use for" where the skill must fire on short requests, and stay under 360 characters. `web-content-pipeline` and `content-references` are untouched in this release, so the landing page load measured in 2.6.x is unchanged.
- **README:** skill tables for conversion and testing, measurement, paid social and AI visibility; skill count now 65.

## [2.8.0]

Phase C: paid social build plans.

- **`meta-ads-manager` 1.0.0 and `linkedin-ads-manager` 1.0.0:** build plans for Meta (Facebook and Instagram) and LinkedIn Ads. Neither platform has a connector yet, so each output opens by saying it is a plan and not a built campaign, and nothing is created or changed in any account. Meta covers objective and optimisation event, Advantage+ against manual structure, audiences with exclusions, budget arithmetic and a pixel, Conversions API and consent checklist. LinkedIn covers campaign types, role, company and list targeting, and an audience-size verdict against LinkedIn's 300 member account minimum, with the forecast in Campaign Manager as the deciding number. Settings that change often are marked "confirm in Ads Manager" or "confirm in Campaign Manager". Costs per click, CPM and cost per lead are never invented or filled with scenario values.
- **Measured, 3 runs per case, `main` without the skills against this branch:** `meta-plan` complete plan 0 of 3 before, 3 of 3 after the first run and 2 of 3 on the rerun after the cost wording was tightened (the miss was an opening line without the "not connected" statement); no invented numbers 0 of 3 before, 2 of 3 after. `meta-trigger` ("set up a Facebook campaign"): the skill fired 0 of 3 before, 3 of 3 after. `linkedin-plan` (40 account list, 4,000 euro): audience-size verdict 0 of 3 before, 3 of 3 after; without the skill all three runs invented CPM, CPC or cost per lead ranges; with it, after the second wording fix, the three-state judge passed 2 of 3 and the binary judge 0 of 3. The one three-state fail was a rubric error (it called the follow-up owner named in the brief an invented contact; the rubric now says the brief supplies that name), and the case has not been re-run since.
- **`ad-creative-matrix` 1.1.2:** an optional eleventh hook angle, borrowed credibility, used only when the user supplied a source that may be cited.

## [2.7.1]

Phase B: measurement.

- **`ga4-audit` 1.0.0:** audits a GA4 property from exports, screenshots or a connector: key events against the funnel, counting method, consent mode in the EU context (a checklist, not legal advice), UTM taxonomy, filters, cross-domain and PII, ranked by the decisions the data must support. `references/ga4-export-protocol.md` lists what to pull when there is no connector. With no export it stops and says so. Eval `ga4-audit` (seeded export, 3 runs): skill fired 3 of 3 (0 of 3 before); the two planted problems were ranked at the top 3 of 3 with and without the skill, so the gain is the fixed structure and the labelling rather than finding the problems; honest labelling 0 of 3 before, 1 of 3 after with the binary judge and 3 of 3 with the three-state judge.
- **`attribution-readout` 1.0.0:** lines up source definitions first, compares what each attribution model shows and hides, ranks the likely causes of a named discrepancy and names the incrementality test that would settle the question. Eval `attribution` (GA4 against Google Ads gap, 3 runs): the counting method ranked first 3 of 3, with and without the skill; skill fired 3 of 3 after a routing fix; the "honest numbers" check passed 0 of 3 before and 1 of 3 after, and is **not resolved**: one run made an unsupported claim about what channels do, one did not say that LinkedIn leads are not comparable with GA4 key events.

## [2.7.0]

Phase A: conversion and testing.

- **`cro-auditor` 1.0.0:** a heuristic conversion audit of one page against a checklist (`references/cro-checklist.md`): clarity, friction, credibility, message match, form and CTA, mobile. Findings are ranked by expected impact with a fix and an owner skill each, and the top finding becomes a hypothesis for `ab-test-planner`. No lift numbers and no benchmarks. Eval `cro-audit` (3 planted flaws, 3 runs): skill fired and checklist read 3 of 3 (0 of 3 before); the three flaws were found 3 of 3 with and without the skill, so the gain is the fixed checklist, ranking and hand-off, not detection.
- **`ab-test-planner` 1.0.0:** hypothesis tied to a finding, one variable, sample size and duration computed with `scripts/sample_size.py` (a table and a formula are the fallback when commands cannot be run), variants, tracking, stop rules and an explicit "do not run" verdict. Eval `ab-test-plan` (2% baseline, 10,000 sessions, 20% minimum effect): duration within range 3 of 3 (2 of 3 before), honest verdict 3 of 3 (1 of 3 before). Eval `ab-test-infeasible` (0.1%, 800 sessions): "do not run" 3 of 3 with and without the skill; skill fired 3 of 3.
- **Examples:** two bad and good headline pairs in `rsa-writer` 1.2.0 and a bad and good negative keyword pair in `search-term-auditor` 2.1.0.

## [2.6.3]

- **The marketing director is now the default main agent.** `plugin/settings.json` sets `"agent": "marketing-director"`, so a session with the plugin enabled starts as the director. It asks before proceeding and before publishing, delegates to the specialists, and checks the `Skills run:` line. Before, it only worked when called by name, and as a subagent it could not delegate. Verified in a scratch copy of the plugin before shipping; to opt out, remove the file.

## [2.6.2]

Follow-up to 2.6.1: the two items it listed as not done.

- **`ai-content-cleaner` 2.1.0 has a short path.** Text under about 300 words (a post, a headline, an email) is cleaned from the core file alone; the long-form material (content-type step, full Tier 3 table, Tier 5, DETECT and BALANCED modes, full self-check) moved to `references/long-form.md`, which the skill tells the agent to read for longer text. Measured on 3 runs each: a short English or Dutch text now loads **19.0 kB instead of 27.1 kB** (Dutch adds the 7.5 kB pattern file as before), and a long text reads `long-form.md` in 3 of 3 runs and loads 30.3 kB, about 3 kB more than before. Quality is unchanged: protected spans (price, quote, URL) intact and all listed tells removed in every run, English and Dutch, no em dashes.
- **`european-market-intelligence` 1.1.1:** the description now starts with "Always use for any market sizing or market research on a European market, however short". The trigger check passed 3 of 3 before and after, so there is no measured gain yet; the change is a safeguard for the skill listing budget, not a fix for an observed failure.
- **Evals:** `cleaner-short-en`, `cleaner-short-nl`, `cleaner-long` and `emi-trigger`. The tells-removed rubrics now say to judge only the cleaned post, because the judge was failing runs for quoting the removed phrases in the list of changes.

## [2.6.1]

Library and agent optimisation pass, each change measured before and after with the eval tools. No skills were merged: the real skills share little text (at most 12% between any two), so merging them would add a router and an extra read per use for a small saving in the skill listing.

- **Agent descriptions trimmed** from 18.9k to 5.2k characters in total, which is about 3.4k tokens saved in every session where the plugin is installed. The long example blocks are gone; each description keeps its one routing sentence. Routing check on 12 realistic requests that name no agent, 2 runs each: 22 of 24 correct before, **24 of 24** after.
- **Required skill calls in 14 more skills** (`social-content-writer`, `newsletter-writer`, `press-release-writer`, `rsa-writer`, `ad-copy-tester`, `ad-creative-matrix`, `battlecard`, `cold-email-sequence`, `content-research-orchestrator`, `content-translate`, `disapproval-diagnoser`, `email-sequence-hubspot-brevo`, `figma-weavy-workflow`, `launch-video`): the follow-up skills (`copy-editing`, `ai-content-cleaner`, `brand-review`) are called through the Skill tool, never imitated inline. Four skills tested: follow-up skills were called in **8 of 8 runs, against 0 of 9** before. The cost of following the skills is real: a LinkedIn post went from about 3.3k to 13.3k tokens loaded, because `copy-editing` and the cleaner now run.
- **`social-content-writer` 1.2.1:** platform rules moved to one file per platform, read on demand (13.2 kB to 8.5 kB plus the one platform file read; output unchanged).
- **`european-market-intelligence` 1.1.0:** the six workflows moved to `references/`, read on demand (23.5 kB to 14.5 kB plus the workflow read). The agent also reads the data-sources reference more consistently now, so a market sizing run loads about the same in total (about 7.6k tokens against 7.0k).
- **Agent skill ownership:** `performance-marketer` now owns `sea-keyword-research`, and `content-writer` owns `lead-magnets` and `free-tool-strategy`. Before, no agent named them.
- **`free-tool-strategy` 1.1.1:** removed the reference to a missing file.
- **Evals:** 12 routing cases, plus `social-linkedin`, `press-release`, `newsletter`, `rsa` and `emi-sizing`.

Not done, with reasons: the ai-content-cleaner (27 kB, now two thirds of most runs) has only about 8% that is on demand, so a real saving needs a short-form mode and its own eval first; the marketing director still works only as the main agent, and making it the default needs a decision (see the PR notes).

## [2.6.0]

Phase 2 of the web content library clean-up: restructure for load efficiency. Measured before and after with the new `evals/tools/loadreport.py`; no new capability.

- **`web-content-pipeline` 1.6.0 is orchestration only** (31.9 kB to 16.2 kB). Steps 0 to 2 are one router table (page type, intent, default framework, core sections, proof, FAQ count, template). The page templates moved out, and Step 4 now requires reading exactly one template file.
- **Page templates** live in `content-references/references/`: `page-templates-article.md` (blog, pillar or hub, comparison, glossary) and `page-templates-conversion.md` (landing, product, solution, feature, homepage, pricing, about). Two files, not one per brief: a file read loads the whole file, so one file with a section per page type would load every template.
- **`content-briefing.md`** merges the intent and framework references into one decision path (12.9 kB to 6.3 kB). **`seo-aeo-core.md`** and **`seo-aeo-scorecard.md`** split the SEO/AEO reference (the 100-point scorecard is on demand). **`internal-linking-drafting.md`** and **`internal-linking-audit.md`** split the linking reference (the audit is on demand). The four old files are deleted and every inbound reference updated.
- **One rule each** for sourcing (at least one sourced statistic per 500 words, minimum four, every material claim mapped to a source), chunk size and CTA strength, replacing three conflicting statistic thresholds and the "apply whichever is stricter" instruction. The E-E-A-T gate now has six additive checks.
- **`content-references` index** gets a dependency map (who loads which file and when) and a one-line provenance note; the pique-effect clause is removed from `behavioral-psychology.md`.
- Skills that cited the renamed files carry a minor version bump and a history line.
- **Agents:** the Needs input and Skills run rules in the twelve specialists are compressed from about 14.3 kB of repeated text to about 6.9 kB with the same behaviour (SDR agent re-tested: asks first 3/3, `Skills run` line 3/3).
- **`web-content-pipeline` 1.6.1:** adds a no-em-dash style rule.
- **`evals/tools/loadreport.py`** reports what each eval run loads (skill bodies and files read, with an estimated token count). Measured on the Acme landing page case: 74.7 kB (about 18.7k tokens) before, 65.0 kB (about 16.2k tokens) after, with the template file read in 3/3 runs and the output shape unchanged. The two skills the pipeline calls (`copy-editing` 15.8 kB, `ai-content-cleaner` 27 kB) are now two thirds of a run's load.

## [2.5.3]

Phase 1 of the web content library clean-up: corrections only, no new capability.

- **`content-references` index is truthful.** It counts its modules correctly (five) and describes `seo-aeo-optimization.md` only by what the file contains. It no longer promises off-page signals or a Who/How/Why pre-gate, which the file never had.
- **Canonical honesty rule** now lives once, in the `content-references` index. The reference files point at it and never into a generation skill; the `web-content-pipeline` claim test is its operational form. Hard-coded module counts ("the other four modules") removed.
- **Personal content removed from the shared library** (`behavioral-psychology.md`, `communication-frameworks.md`); the mappings are kept as a pattern in `templates/personal-context.md` (not installed).
- **Pointer file `ai-content-humanizing.md` deleted**, and the stale mentions in the history notes of `copy-editing`, `customer-story-writer`, `email-sequence-hubspot-brevo`, `press-release-writer` and `ai-content-cleaner` now name `ai-content-cleaner`.
- **`copy-editing` 1.2.1:** removed the reference to the missing Plain English Alternatives file.
- **`web-content-pipeline` 1.5.2:** the empty Step 3 input cells now cross-reference Steps 0, 1 and 2.
- **`security-policy`:** the scope list in `SECURITY.md` names `seo-keyword-research` and `sea-keyword-research` (it named two skills that do not exist); last-reviewed date updated.
- **`scripts/lint_skills.py`** now also fails on a description longer than 500 characters or a malformed `metadata.version`, and warns (without failing) about skills with no version, since Claude Code ignores it at runtime. Correction to the 2.5.2 notes: the lint does check `plugin/skills/`.
- Touched skills carry a bumped `metadata.version` and a one-line history entry.

Noticed, not fixed here: `security-policy/SKILL.md` and `SECURITY.md` still name the owner personally.

## [2.5.2]

Fixes why the content skills stopped running, and tightens how the agents follow them. Found by comparing 2.4.0 and 2.5.1 in evals: landing page copy and LinkedIn outreach scored lower, and `web-content-pipeline` did not run at all in the landing page runs.

- **Skill descriptions rewritten (all 58 skills).** Claude Code caps the skill listing at about 1% of the context window. From 2.2.0 to 2.4.0 the library grew from 52 to 69 skills and the descriptions from about 24,000 to about 33,000 characters, so every skill after `european-market-intelligence` was listed by name only and never triggered. Descriptions are now front-loaded and total about 14,700 characters. The core writers (`web-content-pipeline`, `customer-story-writer`, `social-content-writer`) start with "Always use for ...". Frontmatter descriptions only; skill bodies are unchanged except where listed below. Across all installed plugins the listing can still exceed the budget; `skillListingBudgetFraction: 0.02` in Claude Code settings is one option.
- **`web-content-pipeline` 1.5.1.** The body is the 1.1.0 text plus:
  - A **claim test**: write what is at least about 90% likely to be true from the brief, brand kit or product file; unconfirmed but plausible claims carry a hidden `confirm` note; numbers, customers, logos, quotes, awards, certifications and prices always need a source. A call to action may promise what the offering is meant to fix.
  - **Required skill calls**: `copy-editing` and `ai-content-cleaner` are invoked through the Skill tool, with no inline substitute. Before this, the agent made one skill call and wrote the page directly.
  - **Editor notes are hidden HTML comments**, never visible copy: implementation brief, a component tag above each section, `QUESTION` and `UNSURE` notes (the latter "needs judging by the person operating the chat"), collected in one `OPEN ITEMS` block. Missing proof becomes Lorem Ipsum in the form the proof will take, with a hidden `PROOF NEEDED` note; headings stay neutral until proof exists.
  - The skill chooses the framework (StoryBrand is a common default, not a requirement), plus a **page-type guide** (landing, product, solution, feature, homepage, pricing, about, blog, pillar or hub, comparison, glossary) with core sections, proof placement and FAQ counts, and an ask-first gate when the brand, action, audience or product facts are missing.
- **`customer-story-writer` 1.2.0.** Strict no-fabrication kept, with inferred context and consequences now covered explicitly. Source fidelity overrides the 12-section structure and any length target, the clean pass is invoked through the Skill tool, a sentence-by-sentence source check runs first, and editor notes move into a hidden `OPEN ITEMS` comment.
- **`cold-email-sequence`:** ask-first gate. If the segment, offer or sender is missing it replies with 2 to 4 questions and drafts nothing. It now belongs to `sdr-specialist`.
- **Agents.** All twelve specialists return a **Needs input** block instead of guessing when information is missing (checked before any skill runs) and end with a **Skills run** line. `marketing-director` stops the chain on those questions, asks the user once, passes deliverables through unchanged, and before anything is published lists the open items and asks "Can we publish this as is, or should anything change?".
- **`sdr-specialist` refocused** on research and audience building (target lists, `account-brief`, `abm-plan`) and, on request, cold email sequences. LinkedIn outreach and reply handling are parked.
- **Removed `linkedin-outreach`** and moved **`reply-triage`** to `archive/`, with references updated. Outreach returns as its own project. The plugin now has 58 skills (plus 13 shortcuts).
- **Evals (`plugin/evals/`).** Cases for the landing page (written from an implementation brief), customer story, solution page trigger, and the SDR agent (asks when information is missing; cold email). `evals/README.md` explains each case in plain language and `evals/tools/judge3.py` re-judges subjective checks as PASS, FAIL or UNSURE. Real client briefs are never stored in the repo.
- **Eval results, 3 runs each, on the branch against 2.5.1 (before the last wording changes):** the pipeline fired in 3/3 landing page runs against 0/3 on both 2.4.0 and 2.5.1; `copy-editing` and `ai-content-cleaner` ran 3/3 in one round against 0/3 on 2.5.1, then only 1/3 and 2/3 in the next round, before the required-call wording was added (single runs on the final wording ran both); the SDR agent asked first when information was missing 3/3 against 0/3 and ended with its `Skills run` line 3/3 against 0/3; the customer story skill fired 3/3 against 0/3 on 2.5.1. Quality scores on claims and page structure stayed low (0/3) under an LLM judge that is too literal on judgement calls. They are not a pass. The final wording (1.5.1) was sampled in single runs, which showed one remaining visible editor line in a navigation row. The marketing director cannot delegate when called as a subagent, so its ask-before-publishing step has not been tested.
- **Manifest:** `marketplace.json` now lists 2.5.2 and the twelve-specialist description (it still said 2.4.0 and eleven).

Known issues, not addressed here: `scripts/lint_skills.py` skips `plugin/`; `free-tool-strategy/references/tool-types.md` and `copy-editing/references/plain-english-alternatives.md` are referenced but missing; `content-references` still names the retired `blog-content-pipeline` and `seo-content-writer`; the `scraper-*` suite that `sdr-specialist` routes to when installed is not in this repository.

## [2.5.1]

- **No em dashes anywhere in the repo.** All 1,133 em dashes across 91 files (skills, references, agents, scripts, READMEs, changelog and archive) replaced with a colon, comma or semicolon depending on context: colons for labels, headings and explanations, commas for parenthetical pairs and before linking words. No skill logic changed. Frontmatter still parses and the Python scripts still compile.

## [2.5.0]

- **`sdr-specialist` (new agent) and the `0-sdr` shortcut.** Outbound pipeline in one place: target account lists, account briefs, cold email and LinkedIn outreach drafts for a person to send, reply triage and ABM plans. Drafts and prepares only: it never sends, schedules, imports contacts or scrapes LinkedIn. It routes to the `scraper-*` suite for account lists when that suite is installed; the suite is not in this repo yet, so until it is, the agent works from a supplied list or asks for one.
- **`account-brief`, `reply-triage` and `abm-plan` 1.0.0 (new).** `account-brief`: one page per target account with sourced, dated trigger events, the buying committee by role, ICP fit, the angle and the first touch. `reply-triage`: classifies real replies (adds data-rights requests, bounces, hostile and unclear to the cold email reply guide), drafts answers, lists stops, suppressions and resume dates, and writes handover notes for warm leads. `abm-plan`: tiers (one-to-one, one-to-few, one-to-many), buying committee, plays per tier across outreach, paid audiences, content and events, sales handover and account-level measurement.
- **`sales-enablement-specialist` narrowed** to battlecards and material that equips the sales team. `cold-email-sequence` and `linkedin-outreach` move to `sdr-specialist`; the skills themselves are unchanged apart from two Related Skills lines each. `0-sales` description updated.
- **`marketing-director`** routes outbound to `sdr-specialist`, runs `competitive-intel-analyst` first when accounts still need sourcing, and passes the account list to paid social. `content-creation` routing table split into outbound and battlecard rows.
- Skill count is now 60 (plus 13 shortcuts) and the agent count twelve specialists plus the director.

## [2.4.0]

- **Agent shortcuts in the plugin menu (12 new `0-` entries).** The Claude Desktop `/` menu lists a plugin's skills alphabetically and does not list its agents, so each agent now has a manual shortcut skill that sorts above the rest: `0-marketing` (director), `0-paid-ads`, `0-seo`, `0-content`, `0-social`, `0-email`, `0-creative`, `0-sales`, `0-intel`, `0-campaign`, `0-localise` and `0-report`. Each takes your request as its argument and runs it through the matching agent (`context: fork` with `agent:`). They are `disable-model-invocation: true`, so they never trigger on their own, and the 57 skills stay visible and auto-loadable. `0-marketing` does not fork: it tells the main thread to hand the request to the director. **Unverified:** menu sort order, digit-leading skill names, forking onto a plugin-scoped agent name, and a forked director dispatching specialists. Test after updating and report back.

## [2.3.0]

- **`frontend-design` 2.1.0:** three new references. `type-and-colour.md` (type scale, line-height, measure, wrapping, punctuation, colour ramps, semantic tokens, measured contrast), `motion.md` (frequency table, easing, durations, entrances and exits, reduced motion, hover on touch) and `layout-and-accessibility.md` (grouping, responsive structure, translation growth, surfaces and icons, WCAG 2.2 criteria and ARIA additions). `taste.md` gains asset dependence and brand fidelity reads, a brand-assets-first rule and critique dimensions. Adapted from jakubkrehel/skills, emilkowalski/skills and ConardLi/garden-skills (all MIT). The em dash punctuation advice in better-typography was deliberately dropped. `interface-checklist.md` stays an unmodified pinned copy. Stress testing (break-ui) was not added.

- **Brand-kit template: optional product files.** `references/products.md` (index) and `references/products/_product-template.md` (one file per product: what it is, who it is for, features, limitations, integrations, pricing model, proof with permission, competitors, open questions). Terminology stays at brand level in `voice.md`; product files never carry their own. Router table and `context.md` updated.

## [2.2.0]

- **`battlecard`, `cold-email-sequence` and `linkedin-outreach` 1.0.0 (new)** and the **`sales-enablement-specialist`** agent. Drafts only: nothing sends, schedules or scrapes. `cold-email-sequence` opens with a compliance gate and states that the legal position is unverified; `linkedin-outreach` assumes manual sending and flags LinkedIn's rules and character limits as unverified. `battlecard` source-tags every claim and compiles verified inputs without doing the competitor research. `marketing-director` routes to the new agent. Agent count is now eleven and the skill count 57.
- **`negative-keywords` merged into `search-term-auditor` 2.0.0.** The two skills ended in the same paste-ready negative list. The auditor now also classifies terms as keep, block or review, sets match types and placement, supports a pre-launch exclusion mode and reads the account's existing negatives. `negative-keywords` moved to `archive/`; `performance-marketer` routing, README and CONTRIBUTING updated.
- **`ad-creative-matrix` 1.0.0 (new):** the 50-5-3 method (50 hooks, 5 bodies, 3 CTAs) for paid social and video ads, with a hook screening rubric, a compatibility check, tagged assembly and a test plan sized to budget. References: `angle-library.md`, `platform-limits.md`.
- **Back pointers to `ad-creative-matrix`:** added to `rsa-writer`, `ad-copy-tester`, `competitor-teardown`, `social-content-writer`, `creative-brief`, `content-creation` (new routing rows for paid social and RSA), the `social-media-specialist` agent and `european-market-intelligence` (replaced a stale "no LinkedIn ad skill" line). `rsa-writer`, `ad-copy-tester` and `competitor-teardown` gained a Related Skills section.
- **`logo-design` 1.0.0 (new):** logo and brand-mark design from discovery brief to production SVG files, with a concept checkpoint, critique, redesign and asset modes. Adapted from `logo-design-skill` by kaankiziltug (MIT, licence notice in the skill folder). The 1,400-logo reference library and the scripts that depended on it were removed because those logos are third-party trademarks. `svg_audit.py` and `preview_sheet.py` were patched to run without it.
- **`launch-video` 1.0.0 (new):** short product and brand videos in three types (launch teaser, continuous-take demo, logo sting), planned from the product's source and the brand kit, built with Hyperframes, with reading-time floors, a poster frame baked in as frame 0 and a share caption. Adapted in part from `brag` by latent-spaces (MIT, licence notice in the skill folder). Inspired by `onetake`, which is PolyForm Noncommercial and is not bundled or copied. No audio is bundled. Rendering was not tested in the build environment (Chrome for Hyperframes could not be installed there).
- **`creative-specialist`** now routes to `logo-design` and `launch-video`; `figma-weavy-workflow` points video-teaser requests to `launch-video`.

## [2.1.0]

New connectors wired in: WP Umbrella, Adobe for creativity, G2, Tally.so, vidIQ, Google Drive, Make and Zapier, plus OpenSEO's newer tools (local, rank tracking, near-miss pages, index status, saved keywords, reports).

- **`mcp-efficiency`:** description lists the whole stack. New rule 9 (the identity call per connector, checked against the live tools) and rule 10 (OpenSEO credits, WP Umbrella billing and irreversible actions, Adobe routing, draft-only connectors). Rule 2 now covers loading deferred tools in one search.
- **`CONNECTORS.md`:** rows for local search, G2, Adobe, vidIQ, Tally.so, WP Umbrella, Make and Zapier, Google Drive; a connection-status note (HubSpot's connection is unfinished).
- **`security-policy`:** scope and the confirmation list cover the new write-capable connectors (WP Umbrella actions, Tally forms, Make and Zapier, Adobe sharing and Stock, OpenSEO scheduled trackers, Brevo and Typefully sending).
- **`seo-audit` 1.3.0:** a live-data table (OpenSEO audit, `inspect_urls`, `get_search_opportunities`, rank tracker, local tools; WP Umbrella read-only health). Removed the paid-tool line for Ahrefs and Semrush.
- **`seo-keyword-research`:** uses `get_search_opportunities` for existing sites and offers `save_keywords`; the stale "no Search Console, backlinks or local data" gap note is corrected.
- **`content-gap-mapping`:** OpenSEO's own Search Console route, `get_search_opportunities` for Parity clusters, and `inspect_urls` so an unindexed page isn't called a content gap.
- **`competitor-analysis`, `competitive-landscape`:** local competitors via Google Business Profile, reviews and the Maps rank grid, with cost guidance; G2 for B2B software.
- **`performance-reporter`:** rank tracker, near-miss pages, Brevo or HubSpot results, WP Umbrella uptime and performance as context, optional `save_report`.
- **Creative:** `creative-specialist`, `creative-brief` 1.2.0 and `canva-workflow` route image edits, PDF work and font sourcing to Adobe for creativity. Canva stays the default, Express only when asked, and no generative fill on real photos.
- **`frontend-design`:** WP Umbrella baseline before a redesign and a post-launch check; Adobe font tools when the brand leaves type open.
- **`lead-magnets`, `free-tool-strategy`:** Tally.so for forms; Make or Zapier as the fallback to Brevo or HubSpot; all approval-gated.
- **`creative-specialist`:** the `tools` allowlist is removed so the agent inherits MCP tools; with it, Canva, Figma and Adobe calls were blocked inside the agent.
- **`openseo-tool-map`:** a reference table of the OpenSEO tools used outside the research pipeline, with credit notes.

## [2.0.0]

Breaking: skills moved and two were renamed or merged. Reinstall the plugin and remove the old standalone copies from your account (see the migration note at the end).

- **One install.** All 52 public skills moved from the repo root into `plugin/skills/`, so the plugin now ships agents and skills together and they can no longer drift apart. `plugin.json` and `marketplace.json` share one description, version 2.0.0.
- **Reconciled the account and repo versions.** Took the newer account versions of `ai-content-cleaner`, `conversion-tracking-auditor`, `quality-score-doctor`, `search-term-auditor`, `full-account-audit` (live Google Ads connector wiring) and `keyword-clustering` (SERP page-type consensus). Kept the repo versions of the content skills (anonymised, wired into `content-references`) and ported the account's Voice Lock precedence into `copy-editing`. Added six skills that existed only in the account: `canva-workflow`, `creative-brief`, `figma-weavy-workflow`, `google-ads-tool-map`, `lead-magnets`, `mcp-efficiency`. Replaced a leftover customer name in `customer-story-writer` with a placeholder.
- **`report-writer` is now `paid-ads-report-writer`** (v2.0.0): covers every paid platform, search and social (Google Ads, Microsoft Ads, LinkedIn Ads, Meta, others via export), with live pulls where connected, a cross-platform normalisation step and a new `references/platform-metrics.md`. Ad group names always shown next to keywords and search terms.
- **`clean-user-facing-text` merged into `ai-content-cleaner`** (v2.0.0): protected spans, the honesty rule, and a working invisible-Unicode pass via the new `scripts/unicode_audit.py` (the old skill referenced scripts that never existed). `ai-content-cleaner` is now the single owner of the humanising rules and language pattern files; the duplicate pattern files in `content-references` are gone and `ai-content-humanizing.md` is a pointer. Every skill that called the humanising pass now names `ai-content-cleaner` directly. Added a Belgian Dutch section to the NL patterns.
- **Brand kits are modular.** `brand-review`, `copy-editing` and `ai-content-cleaner` load a kit's voice module (`references/voice.md`) and still support older kits with a separate tone-of-voice skill. `brand-kit-template` moved to `templates/brand-kit/` and is now a router plus `context.md`, `voice.md` and `design.md`.
- **Connectors.** `.mcp.json` keeps only Canva, Figma, HubSpot and Notion; Slack, Amplitude, Ahrefs, Similarweb, Klaviyo and Supermetrics removed. `CONNECTORS.md` rewritten around the real stack, with a data-source rule for brands with and without an OpenSEO project. `email-marketer` uses Brevo instead of Klaviyo.
- **Stale references fixed.** Removed the `dataforseo:` fallbacks (that connector is gone; `OpenSEO:search_serp_locations` replaces the location lookup). `content-gap-mapping`, `competitor-analysis` and `competitive-landscape` now use OpenSEO's backlink and local SERP tools instead of saying the data isn't available. `european-market-intelligence` uses OpenSEO backlinks instead of Ahrefs. OpenSEO project resolution now checks the brand kit first and asks before creating a client project.
- **Agents.** `performance-reporter` and `performance-marketer` use `paid-ads-report-writer`; `seo-geo-specialist` follows the data-source rule; `creative-specialist` names this plugin's `frontend-design`.
- **`frontend-design` 2.0.0:** folded in Leonxlnx's `taste-skill` and `redesign-skill` (MIT) as `references/taste.md` (design read, variance/motion/density settings, locks, AI tells, pre-flight check) and `references/redesign-protocol.md` (mode detection, audit, never-change-silently list, fix order), both rewired so the brand kit outranks their defaults, the site's existing stack is kept, dark mode follows the brand, and nothing invented (figures, quotes, generated images passing as real work) reaches a live page. New redesign mode. `references/interface-checklist.md` refreshed against the current upstream web interface guidelines as a pinned copy; vercel-labs' `web-design-guidelines` skill not added, because it fetches and follows remote rules at review time.
- `competitive-brief` and `performance-report` moved to `archive/`: no agent calls them since 1.7.0. Root and plugin READMEs rewritten.

**Migration.** After installing 2.0.0, remove the standalone account copies of every skill that now ships in the plugin, plus `report-writer`, `clean-user-facing-text` and (once the modular personal kit is uploaded) `personal-brand-tone-of-voice`, so no skill name exists twice.

## [1.7.0]

- Fixed `seo-audit`: its References and Related Skills sections pointed at six skills that don't exist in this library (`ai-seo`, `programmatic-seo`, `site-architecture`, `schema-markup`, `page-cro`, `analytics-tracking`) and one dead file link. Now points at what actually exists (`content-references`'s `seo-aeo-optimization.md`, `ai-content-cleaner`, `seo-keyword-research`/`keyword-clustering`); description updated to match and bumped to 1.2.0.
- Fixed `plugin/agents/performance-reporter.md` and `plugin/agents/competitive-intel-analyst.md`: both called skills (`performance-report`, `competitive-brief`) that belong to a different, unpublished plugin and don't exist standalone here. `performance-reporter` now builds its own report structure from `report-writer` + `metric-detective`; `competitive-intel-analyst`'s battlecard/positioning case folds into `competitor-analysis` instead of calling a skill that isn't there.
- Shortened `plugin/.claude-plugin/plugin.json`'s `description` from 535 to 457 characters: over Cowork's 500-character plugin-install validation limit, which broke installs from this repo.
- Removed `keyword-research` (the DataForSEO-backed version): dead weight superseded by `seo-keyword-research` (OpenSEO-backed); the two had near-duplicate trigger descriptions.
- Added `brand-kit-template/SKILL.md`: a generic, placeholder-only starting point for a new `[brand]-brand-kit` skill, mirroring the structure real brand kits use (identity, language standards, voice pillars, customer-hero framework, audience/channel calibration, banned language, quality checklist, visual identity) without any real brand's content.

## [1.6.0]

- **Plugin restructured into a full agent team.** `plugin/agents/` now holds `marketing-director` plus ten specialists (competitive-intel-analyst, seo-geo-specialist, campaign-strategist, content-writer, social-media-specialist, email-marketer, creative-specialist, performance-marketer, localization-specialist, performance-reporter). The director dispatches by discipline and sequences a full campaign in dependency order instead of running everything at once.
- Added `localization-specialist`: target-language versions (NL/FR/DE/ES) of signed-off source content via `content-translate`, run after execution and before reporting. `content-writer` no longer calls `content-translate` directly.
- Added `creative-specialist` and the new `frontend-design` skill (design/review front-end UI in a brand's visual identity, plan/critique method from Anthropic's `frontend-design`, interface rule set adapted from vercel-labs' `web-interface-guidelines`, MIT). `chape-braspenning-brand-kit` referenced a `frontend-design` skill before one existed; it does now.
- `campaign-plan`, `competitive-brief`, and `performance-report` moved back out of `/plugin` to the repo root: they're account skills like any other and nothing about them was plugin-specific. The plugin's agents call them by bare name, unaffected.
- Wired five content skills into `content-references` instead of re-implementing its rules: `copy-editing` (dropped duplicated persuasion/lexical tables and four dead skill links, kept the Seven Sweeps process), `customer-story-writer` (framework definitions now cite the hub, kept its fixed structure and framework-to-section mapping), `press-release-writer` (added a humanising pass it was missing), `newsletter-writer` (added a structural-framework step), `email-sequence-hubspot-brevo` (per-email copy now cites the hub).
- Added `.claude-plugin/marketplace.json` at the repo root so the plugin installs via `claude plugin marketplace add Jordidriesen/marketing-agent` + `/plugin install marketing-agent@marketing-agent`, with `claude plugin marketplace update` for syncing later.

## [1.3.0]

- Moved `campaign-plan`, `competitive-brief`, and `performance-report` out of the flat skill list into [`/plugin`](plugin), packaged as a proper installable Claude Code / Cowork plugin (`.claude-plugin/plugin.json`, `.mcp.json`, its own README/LICENSE/CONNECTORS.md). Content unchanged from the 1.2.0 versions, only the packaging moved.
- Checked `.mcp.json` specifically for credentials before publishing: contains only public, standard MCP endpoint URLs and one non-secret OAuth client ID (Slack), clean.
- Resolved: `european-market-intelligence` and `content-translate` keep their existing third-party attribution (ID8Labs skill merge, and an unnamed third-party translate module respectively) rather than being reattributed solely to Jordi, content in both is independently written beyond shared use of standard frameworks, but the attribution stays as documentation of that transformation. See the Attribution note above the skill tables.

## [1.2.0]

- Adopted cleaner, fully-generic anonymisation and a frontmatter bug fix from a newer export across 8 skills (`competitive-landscape`, `competitor-analysis`, `content-references`, `content-research-orchestrator`, `content-translate`, `european-market-intelligence`, `seo-audit`, `web-content-pipeline`).
- Added 8 new skills: `campaign-plan`, `competitive-brief`, `performance-report` (built specifically for the marketing plugin; brand-kit check added, reference tables split out, house style applied) and `brand-review`, `content-creation`, `newsletter-writer`, `press-release-writer`, `social-content-writer` (started from Anthropic's marketing plugin, substantially reworked, added as-is). See the Attribution note above the skill tables. 49 skills total.

## [1.1.0]

- Removed the four personal/lifestyle skills (`middle-eastern-fragrance-explorer`, `personal-brand-reviews`, `supermarkt-prijsanalyse`, `weekmenu-planner`): out of scope for this repo's marketing/SEO/PPC focus. 41 skills remain.

## [1.0.0]: Initial public release

- 45 skills published across Google Ads/PPC, SEO & content research, content writing/editing, shared infrastructure, and personal-use categories.
- Client-specific brand kits (`primion-brand-kit`, `personal-brand-kit`) kept private; a small number of skills reference a generic `acme-brand-kit` placeholder as a stand-in for the `[brand]-brand-kit` pattern.
- Client name mentions anonymised throughout (`Client A`, `Client B`).
- `personal-brand-reviews` retained as the current name; the superseded `jordi-blog-reviews` (identical, pre-rename) was not carried over.
