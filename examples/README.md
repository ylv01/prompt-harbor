# Worked examples

Start with the [book page](book-page.json) from the README. The user has three
models and is already working in Gemini 4 Neon. Check how the highest-ranked
candidate relates to the separate advice about switching.

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/book-page.json --as-of 2026-12-15
```

Use `--language en` for English output or omit `--as-of` for a current query.
For older examples, use the date shown in each saved output. October examples
that reference previously removed models can be reproduced from the
[October catalog archive](https://github.com/ylv01/prompt-harbor/tree/4851e016b37f11b6c427835fec20792e00ea0307).

## Public model access

The [five-model example](public-models.json) asks which model to call from
a workflow that generates a React page. Run it against the December 23 catalog.

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/public-models.json --as-of 2026-12-23
```

| How the user works | Job settings | Shortlist |
|---|---|---|
| Interactive client | `api_required: false` | Kimi K3.2 Flash, Gemini Helium, Qwen4-Max |
| Self-service API | `api_required: true` | Gemini Helium, Qwen4-Max, GLM-5.4 |
| Downloadable weights | `api_required: false`, `open_weights_only: true` | Qwen4-35B-A3B |

在这五款里，手动用网页做前端时可继续用 Kimi。接入自动化流水线时，Kimi 的公共 API 尚未开放，建议改用表中第二行的候选。要在本地部署，只有 Qwen4-35B-A3B 已公开权重。价格栏里的预告价不会用于预算筛选。

## Claude 5.6

The [two-model book page](claude56-web.json) asks for working interactions.
With access restricted to Sonnet 5.6 and Opus 5.6, the helper returns two
choices. Sonnet ranks first on this task. The Vibe Code Bench tests cover
working flows. Check the page on a phone before accepting the design.

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/claude56-web.json --as-of 2026-12-23
```

## One question

`frontend.json` demonstrates visual design restricted to three models the user
already has access to, with 30% community weighting. It shows Top 3 choices,
sources, resources and the signed community effect. Run:

See the saved [English output](frontend-output.md) and
[Chinese output](frontend-output.zh-CN.md); only the presentation language differs.

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/frontend.json
```

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/backtest.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/video.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/agent-planning.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/glm.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/haiku.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/argon.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/kimi31.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/november-models.json
python skills/promptharbor/scripts/harbor.py recommend --job examples/neon.json --as-of 2026-11-20
python skills/promptharbor/scripts/harbor.py recommend --job examples/gpt63-astra-audio.json --as-of 2026-12-14
```

A backtest combines quantitative methodology and repository work. Coding evidence
is a proxy for implementation, not proof of financial correctness. The returned
checks explicitly include look-ahead bias and out-of-sample leakage.

A native video request excludes models without verified video input. This is
a capability constraint, not a claim that one model has the best vision scores.

`agent-planning.json` limits a workflow question to GPT-6.1 Sol and the three
current MiMo variants. Community scores apply to the reported workflow tasks;
older MiMo RL measurements remain clearly marked adjacent-version evidence.
Use `harbor.py community` to inspect every model's task ratings and source URLs.

`glm.json` is a Chinese repository-implementation brief restricted to GLM-5.3,
GLM-5.3-Flash and GPT-6.1 Sol. It demonstrates exact-version task evidence,
community feedback and localized recommendations within a user's resource list.

`haiku.json` is a Chinese analytics/SQL brief with a declared 50K-token input
budget and tool requirement. Its [saved output](haiku-output.zh-CN.md) includes
Haiku 5.5 and price references; the evidence distinguishes one private analytics
exam from broader claims about statistical competence.

All saved Top 3 tables show standard text API input/output price references,
applicable length, source and verification date. Price references do not change
selection weights. Missing prices are unknown; model subscriptions and local
running costs are separate.

`argon.json` is a Chinese repository/debugging brief restricted to Argon,
GPT-6.1 Sol and Claude Opus 5.5. Its [saved Chinese output](argon-output.zh-CN.md)
uses the 2026-10-14 snapshot and includes task-specific evidence, community scores,
price references and switching advice. Run with `--as-of 2026-10-14` to reproduce
it. On December 15, Google started routing Argon requests to Carbon. The current
catalog excludes Argon as a separate candidate. [Google's notice](https://aistudio.google.com/docs/models/gemini-4-argon)

`kimi31.json` compares a visual design/reference-reproduction brief using
Kimi K3.1 Pro, Kimi K3 and Gemini 4 Argon. The [saved Chinese output](kimi31-output.zh-CN.md)
uses October 27, preserving the distinction between visual preference and faithful
reproduction. Existing dated examples retain their own original snapshots.

`november-models.json` is a Chinese multi-step coding workflow brief restricted
to Gemini 4 Carbon, Gemini 4 Hydrogen and Claude Fable 5.2. Its
[saved output](november-models-output.zh-CN.md) keeps each model's tools, evaluation
settings, task reports and price scope visible. It does not run a provider API
or automatically orchestrate the models.
Fable’s independent debugging support comes from [Bug Hunt’s original results](https://bughunt.productcompass.pm/data/benchmark.json);
its workflow record and fallback settings come from the [launch evaluation](https://www.anthropic.com/claude-fable-and-mythos-5-2).
Complete task records are preserved in [the evidence catalog](../skills/promptharbor/data/evidence.json).

`neon.json` compares Neon and Hydrogen for SQL and analytics on a synthetic
data warehouse. See the [saved Chinese recommendation](neon-output.zh-CN.md)
for task evidence, standard API prices and switching advice.

`gpt63-astra-audio.json` asks for decisions and action items from a synthetic
meeting recording. The saved recommendation checks which user-listed models
accept audio input. [Chinese audio output](gpt63-astra-audio-output.zh-CN.md)

## A whole engineering project

```sh
python skills/promptharbor/scripts/project.py compile --project examples/library-system/project.json --out out/library-handoffs --as-of 2026-12-15
```

Open `out/library-handoffs/PLAN.md`. Copy each complete prompt in `prompts/` into
the selected model's conversation. Start frontend and database together; provide
database output to backend; give all implementations to QA. Return all results
to the original conversation for integration.

This example's project goal, task descriptions, generated plan and prompts are in
Chinese. With no explicit language setting, the compiler automatically resolves
`zh-CN` from the Chinese goal and task descriptions. An explicit `--language en`
changes helper headings and instructions, while supplied prose and frozen
contracts retain their text. For a fully English project, write the supplied task
fields in English too. The skill checks generated documents, not just its chat
response, against the user's requested language.

The example interprets “评价” as user ratings and book reviews. It is a small
local demonstration, not a complete production library system. Technology choices
are example assumptions. The skill chooses contracts suitable for the real user.

Database design has no direct comparative evidence in the seed catalog: the
example retains the declared current model as a baseline and supplies SQL checks.
This is intentional honesty, not an unsupported specialty recommendation.

## Session routing

```text
Use $promptharbor for this conversation. For each problem I send, first identify
the task and recommend Top 3 models. For engineering projects, split the work
and print separate copyable prompts, keeping this conversation as integrator.
```

Then simply send an ordinary prompt, for example:

```text
帮我制作一个图书管理系统，包括书评和评分。
```

The host performs semantic decomposition; the CLI does not turn this sentence
into the project JSON by itself. See `evals/host-cases.json` for behavioral cases
covering mixed tasks, negative instructions, unknown fields and integration.
