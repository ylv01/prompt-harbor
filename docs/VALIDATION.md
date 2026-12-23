# Validation record

## Initial validation · 2026-10-08

Observed locally on Windows with Python 3.13.9:

- **91 unittest cases passed**, covering catalog links, task filters, incompatible
  metrics, missing and stale data, unknown current models, proxy consistency,
  dependency cycles, artifact ownership, interface versions and missing deliveries.
- Skill Creator's `quick_validate.py` accepted the portable skill. Windows
  default GBK decoding required rerunning that external validator with `-X utf8`;
  the project's own readers explicitly use UTF-8.
- `scripts/check_repo.py` passed: required artifacts, JSON, SVG, generated data
  documentation, local links and machine-specific path checks.
- Both a copied installation and an extracted ZIP ran `harbor.py validate`
  outside the repository. The extracted skill runs independently of the repository.
- Top 3 checks cover resource filtering, changing rank with community weights,
  duplicate suppression, negative evidence, unknown-date expiry, hard constraints
  and user-selected project handoffs. The 16 host behavioral cases remain fixtures.
- Chinese requests generate Chinese plans, handoff instructions, recommendation
  explanations, evidence summaries and validation guidance. Explicit English and
  CLI overrides work, language does not change ranking, frozen contract bytes
  remain unchanged, and the standalone ZIP includes the locale data and helper.
- New community checks cover 0–10 task ratings, missing scores, artifact/directness
  weighting, future assessment exclusion, all-model search coverage and source-linked
  CLI reports. GPT-6.1 Sol and all three MiMo variants pass explicit resource filtering.
- A known pre-update MiMo report retains its negative result and original score
  while its influence on the current revision is reduced by the documented 0.25 factor.
- Local open-weight filtering includes MiMo Pro/Flash and excludes the exact
  hosted UltraSpeed tier, whose acceleration is not a downloadable checkpoint.
- GPT-6 Sol is absent from active model/evidence records. GPT-6.1 Sol uses its
  independently dated October WebDev record, without inheriting old Sol scores.
- GLM-5.3 and GLM-5.3-Flash pass exact-version resource, context, price and open-weight
  filtering. Native video excludes the text-only flagship and admits Flash; both
  have separate source-linked community records and complete Chinese explanations.
- Price references render in Chinese and English across single-task tables, PLAN,
  full handoff prompts and manifest choices, with provider URLs, check dates and
  input-length tiers. Missing, stale, future-dated and expired references remain
  unknown. Price refresh auditing is separate from evidence freshness.
- Changing, removing or replacing display prices preserves recommendation support,
  order, primary, switching, hard constraints and existing cost-priority behavior.
- Haiku 5.5 has exact-version metadata, nine attributed evidence records, three
  task-specific community reports and complete Chinese text. SQL independent
  evidence is distinguished from adjacent repository evidence in mixed-task reasons;
  every handoff shows the candidates' concrete applicability limits.
- Planning defaults remain replaceable. A project restricted to Kimi has no
  OpenAI default, both with and without a declared current model.
- The library-system fixture compiled into four complete prompts with three
  execution batches, a frozen interface and evidence sidecars. Receipt checks
  rejected missing work and mismatched interface versions. No library implementation was
  claimed to have been built by this example.
- Logo, wordmark, avatar and social preview were inspected together, including
  the mark at 24, 48, 96 and 128 pixels. SVG assets are self-contained.
- Freshness audit found no due sources, expired records or overdue community searches.

The previous published revision passed GitHub CI on Linux/Windows and Python
3.10/3.13. The same matrix validates each new push; current results are in
[GitHub Actions](https://github.com/ylv01/prompt-harbor/actions).

Not performed: independent host behavioral evaluation, community-test reproduction,
paid multi-provider output comparison, production library deployment or trademark
clearance. The logo and layout inspections above were completed for the initial release.

These checks establish implementation behavior and packaging integrity, not the
accuracy of model recommendations across arbitrary future prompts. The host
evaluation fixtures and scoring process are in `evals/`.

## Maintenance follow-up · 2026-10-13

- **101 unittest cases passed** (91 existing plus 10 maintenance behavior cases).
- The October 12 report still contains the three August 26 GLM Flash evaluations:
  47 days old against a 45-day window. Advisory mode returns 0 with a warning;
  explicit `--fail-due` returns 1. A clean October 8 report returns 0 in both modes.
- Invalid or unreadable catalogs return 2. JSON artifacts and Markdown summaries
  preserve original dates, concrete expiry reasons and source links.
- Expired measurements remain excluded from current task routing, while other
  fresh records can keep GLM Flash eligible. No catalog dates, policy windows or
  recommendation weights were changed.
- Repository and Skill Creator validation passed. Remote CI for this proposed
  maintenance change has not been run before PR publication approval.

## Argon follow-up · 2026-10-14

- **111 unittest cases passed** (101 existing plus 10 Argon behavior cases).
- Exact `gemini-4-argon` resource selection, historical query exclusion,
  text/image/video/audio and tool eligibility, closed-weight exclusion, the single
  shared context cap and standalone Chinese ZIP recommendations passed.
- The temporary $2/$10 display reference has a November 30 expiry. Changing it
  does not change ranking, switching or budget behavior; explicit budget caps
  retain the unknown legacy quote instead of consuming a display-only tariff.
- All Argon evidence, source links, community report IDs and Chinese summaries
  validate. Older catalog records and recommendation policy remain unchanged.
- The historical freshness fixture now selects records known by October 8,
  retaining the same October 12 three-record alert instead of auditing future data.
- Repository and Skill Creator checks passed; the standalone skill archive was
  built locally. New remote CI will run after PR publication approval.
- At the current date, six older evidence records and 17 source reviews are due.
  No Argon record is due; the maintenance workflow reports existing work without
  renewing dates or concealing missing evidence.

## Kimi K3.1 Pro follow-up · 2026-10-27

- **122 unittest cases passed** (111 existing plus 11 Kimi K3.1 behavior cases).

- Exact `kimi-k3.1-pro` routing, historical-date exclusion, visual/video/tool input,
  unverified-audio exclusion, pending downloadable weights, context limits,
  standard price caps and standalone Chinese ZIP recommendations passed.
- The standard $2/$10 quote is available for explicit budget constraints; changing
  its display reference does not change ranking, switching or cost decisions.
- One new preliminary Arena entry follows the same direct/proxy task mapping as
  older peers. Visual preference does not establish design-reference fidelity.
- All 18 existing model records, 115 sources, 165 evidence records, 18 search logs
  and the ranking policy are unchanged. K3 remains a distinct catalog candidate.
- Repository and Skill Creator checks passed; v0.4.2 was packaged locally. Remote
  CI will run only after publication approval.
- Current maintenance work remains visible: 61 older evidence records, 17 community
  searches and 97 source reviews are due. No new K3.1 Pro record is overdue.

## November additions · 2026-11-13

- **136 unittest cases passed** (122 existing plus 14 three-model behavior cases).
- Exact resource filtering, historical-date exclusion, model-specific multimodal
  and tool constraints, closed-weight exclusion and context boundaries passed.
- Standard Hydrogen/Fable price caps, Carbon offer expiry and display-price
  isolation preserve selection, ranking and switching behavior.
- Chinese Top 3 tables retain each model's own source-linked price; an extracted
  standalone ZIP produces the same three-model resource-filtered recommendation.
- All new task evidence, community research links and Chinese descriptions validate.
  Original dates, partial-credit definitions, effort and fallback caveats remain.
- All 19 prior model rows, 125 source rows, 179 evidence rows and 19 search logs,
  as well as taxonomy, old translations and recommendation policy, are unchanged.
- Current maintenance work remains visible: 17 model metadata records, 105 evidence
  records, 19 community searches, 16 price references and 121 source reviews are due.
  No newly added model or evidence record is overdue.
- Repository and Skill Creator validation passed. The v0.4.3 ZIP is built locally;
  new remote CI will run after publication approval.

## Neon and GPT-6.2 additions · 2026-11-20

- All 136 existing unit tests, repository checks and skill validation passed.
- A three-model Chinese SQL query checked exact resource filtering, historical
  exclusion, audio and video eligibility and verified API input limits.
- Direct quotes at 272,000 and 272,001 input tokens verified both GPT-6.2 price
  tiers. The extracted v0.4.4 skill returned the same three long-input quotes.
- Comparison with the baseline checked that retained catalog entries,
  translations, taxonomy and ranking policy are identical. Exact-resource
  tests cover requests limited to removed model IDs. The maintenance report
  has no entries due for the three new models.

## GPT-6.3 Astra · 2026-12-14

- All 139 unit tests, repository checks and skill validation passed.
- The exact model remained eligible for native audio and was excluded when the
  job required direct video input. The 272,000/272,001 price boundary and the
  922,000-input limit were verified.
- The extracted v0.4.5 ZIP reproduced the saved Chinese audio recommendation.
  Existing model, evidence and community records retained their original dates.

## Catalog refresh · 2026-12-15

- All 142 local tests passed, including dated price and model changes, the
  Argon transition and the bilingual book-page recommendation.
- The standalone v0.5.0 ZIP reproduced the three model choices and price
  references in both languages, selected Argon only on its historical query,
  and regenerated all files in the library project example.
- Compared the restored December 14 catalog with the previous release across
  models, sources, evidence, community reviews, translations, taxonomy and policy.
- Of 331 records, 186 passed the date checks, including 58 community reports
  covering all 23 active models. The maintenance queue still contains 145 expired
  evidence records and 94 source reviews. Model metadata, price references and
  community searches were current on the snapshot date.

## Claude Sonnet 5.6 and Opus 5.6 · 2026-12-23

- All 149 local tests passed. The two-model checks cover access, budget,
  input modalities, task-specific comparisons and community signals.
- All 46 new records passed the date checks. Both models have six task
  reports from four origins each. None of the 155 expired records or 94
  source reviews in the maintenance queue belong to these additions.
- The extracted v0.5.1 package reproduced the new web example and the earlier
  book-page example in both languages. The December 15 query reproduced
  all 11 files in the library project handoff.
- The restored December 15 models, evidence, sources, community research,
  Chinese translations, taxonomy and policy match the v0.5.0 catalog.

## Public model access · 2026-12-23

- All 158 local tests passed on Windows with Python 3.13.9. The nine new
  cases cover API and client access, model constraints, price validity,
  switching, separate design evaluations, community evidence and history.
- All 76 added records across 29 tasks passed the date checks. The 155
  expired records and 94 source reviews already in the maintenance queue
  belong to earlier data. Model, price and community search checks are current.
- The extracted v0.5.2 package reproduced the API shortlist, the client
  notice, the Claude 5.6 example and the earlier book page in both languages.
  All 11 library handoff files matched the saved December 15 output.
- The original 26 model records, 377 evidence records, 239 sources and 26
  community search entries were preserved. Seven restored catalog sections
  matched v0.5.1 for queries dated December 15 and December 22.
