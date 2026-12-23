# Changelog

## 0.5.2 — 2026-12-23

- Add Kimi K3.2 Flash, Gemini Helium, GLM-5.4, Qwen4-Max and Qwen4-35B-A3B.
  Record 76 task evidence entries, including 15 community observations.
- Add `api_required` for individual jobs and project plans. Kimi's clients
  are public. Its announced API price cannot satisfy a spending limit.
- Leave the primary choice open when a cost preference cannot be resolved.
  Preserve the existing task scores and community weights.
- Show how chat, API and open-weight requirements change the same shortlist.

## 0.5.1 — 2026-12-23

- Add Claude Sonnet 5.6 and Opus 5.6 with standard API prices, dated
  task evaluations and community reports. Keep both 5.5 models available.
- Prefer a shared direct measurement in the single-task explanation when
  eligible models have one. Ranking and switching rules are unchanged.
- Add a Chinese web app example restricted to the two new models.

## 0.5.0 — 2026-12-15

- Rewrite both READMEs around a mobile book review page, then extend the
  example into a four-part project with a shared contract.
- Refresh model availability, prices and task-specific community reports.
  Record Kimi K3.1 Pro weights, Qwen video input, DeepSeek Flash 1214 and
  Google's transition from Argon to Carbon.
- Add frontend, screenshot-to-web, creative writing, repository, filing
  research, quantitative research and Lean proof evaluations. Filter coverage and community summaries
  by the snapshot's eligibility and evidence windows.
- Preserve previous values for dated recommendations and project handoffs.
- Show the domain and subdomain in the CLI, with linked measurements for
  single-task recommendations where available.

## 0.4.5 — 2026-12-14

- Add `gpt-6.3-astra` with exact-version task evidence, community reports and
  both Standard text pricing tiers. Document included usage for eligible
  ChatGPT plans at Standard speed.
- Record native audio input and tool-based video analysis. Add a Chinese audio
  example and regression coverage for input modalities and price boundaries.

## 0.4.4 — 2026-11-20

- Add Gemini 4 Neon with task evidence, community reports, a standard API price
  reference and a Chinese SQL and analytics example.
- Add GPT-6.2 Sol and GPT-6.2 Astra as exact API models, with task evaluations,
  community reports and both Standard pricing tiers.
- Remove GPT-6 Astra and Claude Fable 5.1 from the current catalog. Their
  successors cost 20% less at standard uncached rates. Historical fixtures
  retain exact model names, with the original catalog available in the
  [previous repository snapshot](https://github.com/ylv01/prompt-harbor/tree/4851e016b37f11b6c427835fec20792e00ea0307).

## 0.4.3 — 2026-11-13

- Add Gemini 4 Carbon, Gemini 4 Hydrogen and Claude Fable 5.2 as separate exact
  models, with task evidence, community research and complete Chinese descriptions.
- Record each model's availability, context, tools, effort and price scope without
  inheriting predecessor results or changing existing recommendation weights.
- Add a Chinese resource-filtered example and exact-version regression coverage.

## 0.4.2 — 2026-10-27

- Add Kimi K3.1 Pro as a separate exact API model with task evidence, attributed
  community reports, current price references and complete Chinese descriptions.
- Keep Kimi K3 and all other existing model records, dates and ranking weights
  unchanged; announced future weights do not establish current local availability.
- Add a reproducible Chinese example and model-specific regression coverage.

## 0.4.1 — 2026-10-14

- Add Gemini 4 Argon as an exact available API model, with task-specific evidence,
  attributed community reports and complete Chinese explanations.
- Record its shared input/thinking/output context budget, account access limits
  and temporary standard API price reference without changing ranking weights.
- Add a reproducible Chinese Argon example and exact-version regression coverage.


- Treat the weekly evidence-review queue as advisory maintenance: emit a warning,
  readable run summary and JSON artifact instead of failing solely on overdue items.
- Preserve strict `--fail-due` checks, actual data/script failures, all evidence
  dates and validity windows, and exclusion of expired records from current advice.
- Show each expired record's model, original/review dates, expiry reason and source
  so maintainers can update evidence without disguising an old evaluation as new.

## 0.4.0 — 2026-10-08

- Add Claude Haiku 5.5 with exact-version official capabilities, qualified vendor
  results, a Plotly analytics evaluation and three original community task reports.
- Add input/output price reference columns to single-task Top 3 tables, project
  plans and every handoff prompt, with context tiers, source links and check dates.
- Keep display prices separate from ranking, switching, resource eligibility and
  existing budget/cost-priority behavior; missing or expired references stay unknown.
- Cover all catalog models with qualified price references or explicit unknowns,
  including Haiku long-input rates, DeepSeek time rates and Gemini offer expiry.
- Extend price refresh auditing, bilingual documentation, examples and regression checks.

## 0.3.2 — 2026-10-08

- Remove GPT-6 Sol from active recommendations and resource examples; use the
  separately evidenced GPT-6.1 Sol. Keep replaceable project planning defaults.
- Add GLM-5.3 and GLM-5.3-Flash with exact-version capabilities, task evaluations,
  attributed positive/adverse community assessments and full Chinese catalog text.
- Admit a separate October 7 WebDev cohort, including GPT-6.1 Sol and both GLM
  variants. Preserve historical observations without relabeling measurements.
- Refresh bilingual examples, coverage, badges and standalone packaging.

## 0.3.1 — 2026-09-30

- Fixed Chinese requests producing English saved plans and handoff prompts.
- Added automatic Chinese/English output language selection, explicit job/project
  language settings and CLI overrides; localized recommendation explanations,
  plan sections, prompt instructions and return guidance.
- Preserved model IDs, machine-readable fields, source titles and frozen contract
  text; the host writes supplied task prose in the user's language.
- Added a Chinese project-document regression case and refreshed the worked example.

## 0.3.0 — 2026-09-30

- Added GPT-6.1 Sol and MiMo-V2.6-Pro, Flash and Pro-UltraSpeed; the catalog now
  contains 15 exact models.
- Researched community reports for every catalog model, with a per-model search
  log, task-specific editorial scores out of 10, reasons, dates and confidence.
- Added `harbor.py community` and a generated community assessment table with
  source-linked model/task ratings; unsupported tasks remain unrated.
- Community ranking now uses the signed editorial score alongside report quality,
  task match, origin deduplication and freshness. Negative and mixed findings stay
  visible; existing task weights and the 40% override limit are preserved.
- Distinguished MiMo launch-period tool-loop complaints, corrected current API
  aliases and original RL checkpoints instead of combining their results.
- Updated the portable skill, bilingual documentation, attribution and examples.

## 0.2.1 — 2026-09-29

- Simplified handoffs to interface versions and actual implementation review.
- Removed cryptographic contract fingerprints, package checksum sidecars, arbitrary
  contract-size limits and forced byte-identical ZIP generation.
- Packaging now writes a normal ZIP and supports rebuilding the same output.

## 0.2.0 — 2026-09-29

- Default Top 3 recommendations with resource details, source-backed reasons and full audit output.
- Top 3 choices per project part; portable prompts preserve contracts and record the actual model used.
- Task-specific community weights, positive/negative reports, independent-origin deduplication,
  age decay, undated-report expiry and strict resource filters.
- Kimi K3 creative-web artifacts and conflicting firsthand UI reports; Arena WebDev snapshot
  evaluated once in the formal channel across ten catalog models.
- Separate creative visual design and reference fidelity tasks; catalog now has 49 tasks,
  50 evidence records and 22 sources.
- Consolidated README boundaries, documented weighting formula and new regression checks.

## 0.1.0 — 2026-09-29

- Initial portable Agent Skill with semantic-host single-question and project modes.
- Curated 47-task taxonomy, 11-model snapshot, 37 evidence records and 18 sources.
- Conservative evidence retrieval, capability filters, freshness and switch advice.
- Contract-based project handoffs, dependency checks and delivery receipt validation.
- Library-system worked example, behavioral cases and deterministic tests.
- English/Chinese READMEs, original vector brand, avatar/social images and local badges.
- Installer, reproducible skill archive, CI and scheduled review reporting.

Entries record repository changes; a release tag and GitHub release are separate
publication steps.
