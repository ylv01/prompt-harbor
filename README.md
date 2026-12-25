<p align="center"><img src="assets/brand/logo.svg" width="88" alt=""></p>
<h1 align="center">PromptHarbor</h1>
<p align="center"><b>Which of the models you already have would you trust with this task?</b></p>
<p align="center">
  <a href="LICENSE"><img src="assets/badges/license.svg" alt="Apache 2.0 license"></a>
  <a href="CHANGELOG.md"><img src="assets/badges/version.svg" alt="Version 0.5.2"></a>
  <a href="skills/promptharbor/SKILL.md"><img src="assets/badges/skill.svg" alt="Agent Skill"></a>
  <a href="docs/COVERAGE.md"><img src="assets/badges/data.svg" alt="Model data 2026-12-23"></a>
</p>
<p align="center">English · <a href="README.zh-CN.md">简体中文</a></p>

PromptHarbor is an Agent Skill that reads an ordinary prompt, identifies the task and recommends up to three models. You get the evidence, API prices and a call on **whether switching is worth it**. For a larger project, it writes a prompt for each part and helps integrate the work when you bring it back.

## Would you switch models for one page?

> I'm using Gemini 4 Neon. I also have GPT-6.3 Astra and Claude Opus 5.5. I need a React book page where readers can tap a star rating, write a review and see the average update on mobile. Which model should I use?

**Software → Interfaces → Frontend implementation**

**Try the rating form in Neon first.** If the average updates correctly and the controls work on a small screen, keep going. If the layout or interaction keeps breaking, give Astra the same brief and a screenshot of the failure.

| Choice | Evidence for this page | API input / output |
|---|---|---:|
| 1 · GPT-6.3 Astra | Highest frontend preference score of the three. In a separate test, all six web apps passed the evaluator’s browser checks. [Test report](https://kingy.ai/blog/gpt-6-3-astra-30-job-completion-test/) | [$8 / $40](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |
| 2 · Claude Opus 5.5 | Scored 1,863 on the same frontend evaluation, between Astra at 1,993 and Neon at 1,786. A useful second implementation to compare. [Evaluation](https://arena.ai/leaderboard/code/webdev/frontend) | [$4 / $20](https://platform.claude.com/docs/en/about-claude/pricing) |
| 3 · Gemini 4 Neon | Delivered a working chess page on all three attempts in a small interactive web test. It also has the lowest unit prices here. [Test report](https://www.datacamp.com/blog/gemini-4-neon) | [$3 / $15](https://aistudio.google.com/docs/pricing#gemini-4-neon) |

Prices are USD per million Standard text tokens at a 30,000-token input size.

**A quick acceptance test** — Start with an unrated book. Give it five stars, then three. Refresh the page. Both reviews should still be there, and the average should be four.

<details>
<summary>Reproduce the shortlist and check its sources</summary>

This example uses the December 15, 2026 catalog and only the three models listed in the prompt. The December 13 WebDev Arena frontend results used Max for Astra and Opus and xHigh for Neon. Rates are for uncached text. Subscriptions, tools and media have separate billing. [Pricing details](skills/promptharbor/references/prices.md)

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/book-page.json --language en --as-of 2026-12-15
```

The CLI prints the shortlist, evidence, prices and switch advice. The short answer above applies those findings to the page's acceptance test. [Structured input](examples/book-page.json)

</details>

## Install and try it

Run these commands with Python 3.10 or later to install for Codex.

```sh
git clone https://github.com/ylv01/prompt-harbor.git
cd prompt-harbor
python scripts/install.py --host codex
```

For Claude Code, change `codex` to `claude` in the last command. For other compatible hosts, copy the [`skills/promptharbor` folder](skills/promptharbor) into the host's skills directory. The installer stops if a copy already exists. Back it up before updating.

Reload the host's skills or start a new conversation. For a single request, try this.

```text
$promptharbor Which model should I use to reconcile two revenue figures
across annual reports and cite the exact passage behind each number?
```

To route ordinary prompts for the rest of a conversation, start with this instruction.

```text
Use $promptharbor for this conversation. Identify the task, give me your
top three choices and say whether to switch. For projects, print a prompt
for each part and integrate the results when I bring them back.
```

You can add constraints at any point, such as “I only have these two models,” “the model must accept audio directly,” or “I need open weights.” If fewer than three qualify, the answer explains the gap. Plans and handoff prompts follow the language of the request.

## What if you need the whole library system?

> Now add a book catalog, persistent reviews and end-to-end tests. Let me split the work across models and put it together here.

Start with a decision that affects every part of the project. **A book with no reviews returns `average_rating: null` and displays “No ratings.”** The backend computes the average. The frontend displays it. Each handoff includes the same contract.

| Start | Assignment | Bring back |
|---|---|---|
| Immediately | Frontend | React views, API client, loading and error states |
| In parallel | Database | PostgreSQL schema, seed data and constraint checks |
| After the database | Backend | FastAPI routes, transactions, error responses and tests |
| After all three | Integration tests | Browser flow, commands and observed results |

For the backend, the sample lists three models with both repository and SQL evidence. Database design has too little comparative evidence, so the plan keeps the user's current model and spells out the SQL checks.

You can change the suggested model for each part or reuse one across parts. Copy each prompt to your chosen model. Bring the files and receipts back to the original conversation to check interfaces, assemble the project and run the acceptance tests.

[Project plan in Chinese](examples/library-system/handoffs/PLAN.md) · [Frontend prompt](examples/library-system/handoffs/prompts/frontend.md) · [Shared contract](examples/library-system/contracts/interfaces.md)

## How recommendations work

- **Match the task.** Designing a new page, reproducing a screenshot and debugging a failed submission call for different evidence. A company-filings benchmark supports financial research. A backtest still needs its own leakage and time-split checks.
- **Weigh firsthand reports.** Inspectable artifacts carry more weight. Reposts share one vote and failures can lower support. Community evidence gets 15% by default, 30% for frontend implementation and original design, 20% for reference fidelity, 25% for most writing tasks and 5% for finance, law and medicine. [Scoring policy](skills/promptharbor/references/community.md)
- **Check resources.** Price references help you choose. Explicit budget caps filter candidates. Subscription allowances can matter too. At Standard speed, eligible Work and Codex seats include about three times as much GPT-6.3 Astra usage as GPT-6.2 Astra on the same plan. [Plan details](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
- **Check dates.** The host can look up newer results. The local CLI filters expired evidence and keeps older records available for dated queries with `--as-of`.

### Model catalog

The **December 23, 2026** snapshot has **30 active models** and recognizes **49 tasks**. Evidence coverage varies by task. [Coverage matrix](docs/COVERAGE.md) · [Community ratings and original reports](docs/COMMUNITY.md)

| Provider | Models |
|---|---|
| OpenAI | GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Sol, GPT-6 Luna |
| Anthropic | Claude Fable 5.2, Opus 5.6, Sonnet 5.6, Opus 5.5, Sonnet 5.5, Haiku 5.5 |
| Google | Gemini Helium, Gemini 4 Neon, Carbon, Hydrogen, Gemini 3.8 Flash |
| Moonshot AI | Kimi K3.2 Flash, Kimi K3.1 Pro, Kimi K3 |
| Xiaomi | MiMo-V2.6-Pro, Flash, Pro-UltraSpeed |
| Z.ai | GLM-5.4, GLM-5.3, GLM-5.3-Flash |
| DeepSeek | DeepSeek-V4.1-Flash (1214) |
| Alibaba | Qwen4-Max, Qwen4-35B-A3B, Qwen3.8-27B |
| SpaceXSI | Grok 4.7 |

**Using chat or calling an API?** [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) is available in Kimi's web, app, Work and Code clients. Its [API still requires contacting sales](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart). Tell PromptHarbor if you need a self-service API or downloadable weights. [See how the shortlist changes](examples/README.md#public-model-access).

**Choosing between the two Claude 5.6 models?** For the [book page example with just these two candidates](examples/claude56-web.json), Sonnet leads on [web app functionality](https://www.vals.ai/benchmarks/vibe-code-v1-1-1). Opus leads on [repository changes](https://cognition.com/frontiercode). [Run the example](examples/README.md#claude-56)

Google began routing Argon API requests to Carbon on December 15. Historical queries retain the original Argon results. [Google’s migration notice](https://aistudio.google.com/docs/models/gemini-4-argon)

## Run locally and maintain the catalog

The host interprets the request and decomposes projects. The standard-library Python helpers use structured jobs, with English and Chinese keyword matching as a fallback. Run these commands from the repository root.

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/book-page.json --language en
python skills/promptharbor/scripts/project.py compile --project examples/library-system/project.json --out out/handoffs
python scripts/freshness.py --output freshness.json
python -m unittest discover -s tests
```

The weekly GitHub workflow lists reviews due and emits a warning. Use `python scripts/freshness.py --fail-due` for a strict check. Build the standalone ZIP with `python scripts/package_skill.py`.

[Examples](examples/README.md) · [Job format](skills/promptharbor/references/job-format.md) · [Integration](skills/promptharbor/references/integration.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

Licensed under [Apache 2.0](LICENSE). See [third-party notices](THIRD_PARTY.md) for source materials and model weights.
