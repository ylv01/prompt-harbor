# Task coverage and gaps

On **2026-12-23**, **30** of 31 catalog models passed the default access and freshness checks. The table covers **49 tasks** using **298** of 453 evidence records.

Columns separate direct measurements from documented capabilities, related tasks and community reports. The router also checks your inputs, tools, budget and available models. The [full catalog](../skills/promptharbor/data/evidence.json) retains historical records for review.

| Task | Domain / subdomain | Independent measurement | Vendor measurement | Capability / proxy | Community reports |
|---|---|---|---|---|---|
| `software.debug` | Software / Maintenance | claude-fable-5-2, claude-opus-5-6, claude-sonnet-5-6 | gemini-4-hydrogen, gemini-4-neon | claude-fable-5-2, claude-sonnet-5-5, deepseek-v4.1-flash, gpt-6.1-sol, grok-4.7, kimi-k3.2-flash | claude-fable-5-2 (mixed), claude-opus-5-5 (positive), gemini-4-neon (positive), gemini-helium (positive), glm-5.3-flash (positive), kimi-k3 (negative), kimi-k3.1-pro (mixed), qwen3.8-27b (positive), qwen4-35b-a3b (mixed) |
| `software.repo` | Software / Maintenance | claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5, claude-opus-5-6, claude-sonnet-5-5, claude-sonnet-5-6, gemini-4-carbon, gemini-4-hydrogen, gemini-4-neon, gemini-helium, glm-5.3, glm-5.3-flash, glm-5.4, gpt-6.1-sol, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra, grok-4.7, kimi-k3, kimi-k3.1-pro, kimi-k3.2-flash, qwen4-35b-a3b, qwen4-max | claude-fable-5-2, gemini-4-hydrogen, gemini-4-neon, kimi-k3.2-flash | claude-fable-5-2, claude-sonnet-5-5, deepseek-v4.1-flash, gemini-4-hydrogen, glm-5.3, gpt-6.1-sol, grok-4.7, kimi-k3, mimo-v2.6-pro-ultraspeed | claude-opus-5-5 (positive), gemini-3.8-flash (mixed), gemini-3.8-flash (positive), gemini-4-hydrogen (positive), gemini-4-neon (positive), gemini-helium (mixed), glm-5.3-flash (negative), gpt-6-luna (mixed), kimi-k3 (negative), kimi-k3.1-pro (mixed), qwen3.8-27b (mixed), qwen3.8-27b (positive) |
| `software.algorithm` | Software / Algorithms | claude-opus-5-6, claude-sonnet-5-6, glm-5.4 | — | — | claude-opus-5-6 (positive), claude-sonnet-5-6 (positive), deepseek-v4.1-flash (positive), gemini-4-neon (negative), glm-5.3-flash (positive), gpt-6.2-sol (positive), kimi-k3.1-pro (positive), mimo-v2.6-flash (positive), mimo-v2.6-pro (positive), mimo-v2.6-pro-ultraspeed (positive) |
| `software.frontend` | Software / Interfaces | claude-fable-5-2, claude-opus-5-5, claude-opus-5-6, claude-sonnet-5-5, claude-sonnet-5-6, gemini-4-carbon, gemini-4-neon, gemini-helium, glm-5.4, gpt-6.1-sol, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra, kimi-k3.2-flash, qwen4-35b-a3b, qwen4-max | — | glm-5.3-flash, gpt-6.2-astra, gpt-6.2-sol | claude-fable-5-2 (mixed), claude-opus-5-6 (mixed), claude-sonnet-5-6 (positive), gemini-3.8-flash (mixed), gemini-4-carbon (mixed), gemini-4-carbon (positive), gemini-4-hydrogen (mixed), gemini-4-hydrogen (positive), gemini-4-neon (positive), gemini-helium (positive), glm-5.3-flash (mixed), gpt-6.2-astra (positive), gpt-6.2-sol (mixed), gpt-6.3-astra (mixed), grok-4.7 (negative), kimi-k3 (positive), kimi-k3.1-pro (mixed), kimi-k3.2-flash (positive), mimo-v2.6-pro-ultraspeed (mixed) |
| `software.security` | Software / Security | — | — | — | — |
| `software.architecture` | Software / Architecture | — | — | claude-opus-5-6, claude-sonnet-5-6, glm-5.3 | claude-fable-5-2 (negative) |
| `software.terminal` | Software / Tools | claude-opus-5-6, claude-sonnet-5-6, gemini-helium, glm-5.4, kimi-k3.2-flash, qwen4-35b-a3b, qwen4-max | claude-fable-5-2, deepseek-v4.1-flash, gemini-4-hydrogen, kimi-k3.2-flash | — | glm-5.3-flash (negative), mimo-v2.6-flash (negative) |
| `software.testing` | Software / Quality | — | — | glm-5.3, kimi-k3.2-flash | grok-4.7 (negative) |
| `math.contest` | Mathematics / Problem solving | — | — | claude-fable-5-2 | — |
| `math.proof` | Mathematics / Proof | — | — | — | — |
| `math.formal` | Mathematics / Formal verification | claude-fable-5-2, claude-opus-5-6, claude-sonnet-5-6, gemini-4-carbon, gemini-4-hydrogen, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra | — | — | — |
| `math.numerical` | Mathematics / Computation | — | — | — | — |
| `finance.filings` | Finance / Fundamental analysis | claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5, claude-opus-5-6, claude-sonnet-5-5, claude-sonnet-5-6, gemini-3.8-flash, gemini-4-carbon, gemini-4-hydrogen, gemini-4-neon, gemini-helium, glm-5.3, glm-5.3-flash, glm-5.4, gpt-6-luna, gpt-6.1-sol, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra, grok-4.7, kimi-k3, kimi-k3.1-pro, mimo-v2.6-flash, mimo-v2.6-pro, qwen4-max | — | glm-5.3-flash, kimi-k3.2-flash | gemini-helium (positive) |
| `finance.valuation` | Finance / Fundamental analysis | — | — | claude-opus-5-6, claude-sonnet-5-6, gemini-helium, glm-5.3-flash, glm-5.4, kimi-k3.2-flash, qwen4-max | — |
| `finance.backtest` | Finance / Quantitative research | — | — | — | — |
| `finance.factor` | Finance / Quantitative research | — | — | — | — |
| `finance.derivatives` | Finance / Quantitative research | — | — | — | — |
| `science.reasoning` | Science / Domain reasoning | — | kimi-k3.2-flash | claude-fable-5-2, claude-opus-5-6, claude-sonnet-5-6, gemini-4-hydrogen, gemini-helium | — |
| `science.compute` | Science / Computational research | claude-opus-5-6, claude-sonnet-5-6, gemini-4-carbon, glm-5.4, kimi-k3.2-flash, qwen4-35b-a3b, qwen4-max | claude-fable-5-2, gemini-4-hydrogen, gemini-helium, kimi-k3.2-flash | — | — |
| `science.literature` | Science / Literature | — | — | gemini-3.8-flash, kimi-k3.2-flash | — |
| `science.hypothesis` | Science / Discovery | — | — | claude-opus-5-6, claude-sonnet-5-6 | — |
| `writing.creative` | Writing / Creative | claude-fable-5-2, gemini-3.8-flash, gemini-4-carbon, gemini-4-hydrogen, gemini-4-neon, mimo-v2.6-pro | — | — | qwen4-35b-a3b (mixed) |
| `writing.edit` | Writing / Editing | — | — | — | gemini-4-neon (positive), gpt-6.3-astra (positive) |
| `writing.professional` | Writing / Professional | — | — | claude-opus-5-5, claude-sonnet-5-5, claude-sonnet-5-6, gemini-helium, glm-5.3-flash, gpt-6.1-sol, grok-4.7 | claude-opus-5-5 (negative), claude-opus-5-6 (positive), claude-sonnet-5-5 (negative), claude-sonnet-5-6 (positive) |
| `writing.translation` | Writing / Multilingual | — | — | gpt-6-luna | — |
| `context.retrieve` | Long context / Retrieval | — | gemini-4-neon | gemini-4-neon, gemini-helium | claude-opus-5-6 (positive), claude-sonnet-5-6 (positive), qwen3.8-27b (positive), qwen4-max (positive) |
| `context.synthesis` | Long context / Synthesis | — | — | claude-fable-5-2, claude-opus-5-5, claude-opus-5-6, gemini-4-neon, gemini-helium, glm-5.3-flash, gpt-6.3-astra | gemini-helium (positive) |
| `context.summary` | Long context / Compression | — | — | gpt-6-luna, kimi-k3.1-pro | gemini-3.8-flash (positive) |
| `agent.workflow` | Agents / Tool use | gemini-4-hydrogen, gemini-4-neon, gemini-helium, glm-5.4, gpt-6.3-astra, kimi-k3.2-flash, qwen4-35b-a3b, qwen4-max | claude-opus-5-6, claude-sonnet-5-6, kimi-k3.2-flash | claude-fable-5-2, claude-haiku-5-5, claude-sonnet-5-5, claude-sonnet-5-6, gemini-3.8-flash, gemini-4-carbon, gemini-4-hydrogen, gpt-6.1-sol, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra, grok-4.7, kimi-k3, kimi-k3.1-pro, mimo-v2.6-flash, mimo-v2.6-pro, mimo-v2.6-pro-ultraspeed, qwen3.8-27b | gpt-6.1-sol (mixed), gpt-6.2-sol (mixed), mimo-v2.6-flash (positive), mimo-v2.6-pro (mixed), qwen3.8-27b (mixed) |
| `agent.computer` | Agents / Computer use | claude-opus-5-6, claude-sonnet-5-6 | claude-fable-5-2, deepseek-v4.1-flash, gemini-4-hydrogen, kimi-k3.2-flash | gemini-4-carbon, gemini-4-hydrogen, gemini-helium, glm-5.3-flash, gpt-6.1-sol, gpt-6.3-astra | — |
| `agent.long` | Agents / Planning | gpt-6.2-astra, gpt-6.2-sol | — | claude-fable-5-2, claude-opus-5-5, claude-opus-5-6, claude-sonnet-5-6, gemini-4-carbon, glm-5.3, gpt-6.3-astra | glm-5.3-flash (negative), gpt-6.2-astra (negative), gpt-6.3-astra (mixed), mimo-v2.6-flash (negative) |
| `vision.chart` | Vision / Reasoning | — | claude-fable-5-2, gemini-4-hydrogen, kimi-k3.2-flash | qwen3.8-27b | gemini-3.8-flash (positive) |
| `vision.document` | Vision / Documents | gemini-4-neon | — | gemini-4-carbon, gemini-4-hydrogen, gemini-helium, glm-5.3-flash, glm-5.4, kimi-k3.1-pro, kimi-k3.2-flash, mimo-v2.6-flash, mimo-v2.6-pro, mimo-v2.6-pro-ultraspeed, qwen3.8-27b, qwen4-35b-a3b, qwen4-max | gemini-3.8-flash (positive), qwen4-max (positive) |
| `vision.video` | Vision / Temporal | — | gemini-helium | gemini-3.8-flash, gemini-4-carbon, gemini-4-hydrogen, glm-5.3-flash, glm-5.4, gpt-6.3-astra, kimi-k3, kimi-k3.1-pro, kimi-k3.2-flash, mimo-v2.6-flash, mimo-v2.6-pro, mimo-v2.6-pro-ultraspeed, qwen3.8-27b, qwen4-35b-a3b, qwen4-max | gemini-3.8-flash (positive), gemini-helium (positive) |
| `vision.spatial` | Vision / Spatial reasoning | — | claude-opus-5-6, claude-sonnet-5-6, kimi-k3.2-flash | glm-5.3-flash | gpt-6.2-astra (positive), gpt-6.2-sol (positive) |
| `research.web` | Research / Web investigation | — | claude-fable-5-2 | claude-opus-5-5, gemini-3.8-flash, gemini-helium | — |
| `research.facts` | Research / Verification | — | — | claude-fable-5-2, gemini-3.8-flash | — |
| `data.analysis` | Data / Analysis | gemini-4-hydrogen, gemini-4-neon, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra | — | claude-sonnet-5-5, claude-sonnet-5-6, gemini-3.8-flash, kimi-k3.2-flash | claude-opus-5-6 (positive), claude-sonnet-5-6 (mixed) |
| `data.sql` | Data / Querying | gemini-4-hydrogen, gemini-4-neon, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra | — | — | — |
| `data.extract` | Data / Extraction | — | — | claude-haiku-5-5, gemini-helium, gpt-6-luna, kimi-k3, kimi-k3.1-pro, kimi-k3.2-flash | claude-haiku-5-5 (mixed), claude-haiku-5-5 (positive), claude-opus-5-5 (positive), claude-sonnet-5-5 (positive), gemini-3.8-flash (positive), kimi-k3.1-pro (positive), qwen4-35b-a3b (positive) |
| `data.spreadsheet` | Data / Spreadsheets | claude-opus-5-6, claude-sonnet-5-6, gemini-helium, glm-5.4, qwen4-max | kimi-k3.2-flash | glm-5.3-flash | gpt-6.3-astra (mixed) |
| `audio.understand` | Audio / Understanding | — | — | gemini-3.8-flash, gemini-4-carbon, gemini-4-hydrogen, gemini-helium, gpt-6.3-astra, mimo-v2.6-flash, mimo-v2.6-pro, mimo-v2.6-pro-ultraspeed | gpt-6.3-astra (positive) |
| `education.tutor` | Education / Learning | — | — | gpt-6-luna | — |
| `professional.legal` | Professional / Legal | claude-opus-5-6, claude-sonnet-5-6, gemini-helium, glm-5.4, gpt-6.2-astra, gpt-6.2-sol | — | — | — |
| `professional.medical` | Professional / Medical | — | — | — | — |
| `general.everyday` | General / Everyday | — | — | gpt-6-luna | — |
| `data.schema` | Data / Database design | — | — | — | — |
| `software.frontend.design` | Software / Interface design | claude-fable-5-2, claude-opus-5-5, claude-sonnet-5-5, gemini-4-carbon, gemini-4-neon, gemini-helium, glm-5.4, gpt-6.1-sol, gpt-6.2-astra, gpt-6.2-sol, gpt-6.3-astra, kimi-k3.2-flash, qwen4-35b-a3b, qwen4-max | — | gpt-6.2-astra, gpt-6.2-sol | claude-fable-5-2 (mixed), claude-opus-5-6 (positive), claude-sonnet-5-6 (mixed), gemini-4-carbon (negative), gemini-4-carbon (positive), gemini-4-hydrogen (mixed), gemini-helium (negative), glm-5.3-flash (mixed), glm-5.4 (positive), gpt-6.2-astra (positive), gpt-6.2-sol (mixed), grok-4.7 (negative), kimi-k3 (positive), kimi-k3.1-pro (mixed), kimi-k3.1-pro (negative), kimi-k3.2-flash (positive) |
| `software.frontend.fidelity` | Software / Interface fidelity | claude-opus-5-5, claude-sonnet-5-5, gemini-helium, glm-5.4, gpt-6.1-sol, kimi-k3.1-pro, kimi-k3.2-flash, mimo-v2.6-flash, qwen4-35b-a3b, qwen4-max | — | glm-5.3-flash | claude-fable-5-2 (mixed), gemini-4-carbon (negative), gemini-4-hydrogen (positive), kimi-k3.1-pro (negative), kimi-k3.2-flash (positive), mimo-v2.6-pro-ultraspeed (mixed) |

## Explicit gaps

`software.security`, `math.proof`, `math.numerical`, `finance.backtest`, `finance.factor`, `finance.derivatives`, `professional.medical`, `data.schema`

These tasks are recognizable even when the catalog cannot establish a winner. Research live evidence, retain a feasible current model as a baseline, or propose a task trial.

## Admitted sources

- [GPT-6 Luna model documentation](https://developers.openai.com/api/docs/models/gpt-6-luna) — OpenAI; checked 2026-12-15; publication not established.
- [Claude model overview](https://platform.claude.com/docs/en/models/overview) — Anthropic; checked 2026-12-15; publication not established.
- [Claude Opus 5.5 release evaluation](https://www.anthropic.com/claude-opus-5-5) — Anthropic; checked 2026-09-29; publication 2026-09-22.
- [Claude Sonnet 5.5 release evaluation](https://www.anthropic.com/claude-sonnet-5-5) — Anthropic; checked 2026-09-29; publication 2026-09-28.
- [Gemini 3.8 Flash documentation](https://aistudio.google.com/docs/models/gemini-3.8-flash) — Google; checked 2026-12-15; publication 2026-09-02.
- [Gemini 3.8 Flash launch](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/) — Google; checked 2026-09-29; publication 2026-09-02.
- [Finance Agent v2 results and methodology](https://www.vals.ai/benchmarks/fabv2) — Vals AI; checked 2026-09-29; publication 2026-09-27.
- [DeepSeek-V4.1-Flash model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) — DeepSeek; checked 2026-09-29; publication not established.
- [Qwen3.8-27B model card](https://huggingface.co/Qwen/Qwen3.8-27B) — Qwen; checked 2026-12-15; publication not established.
- [Kimi K3 model card](https://huggingface.co/moonshotai/Kimi-K3) — Moonshot AI; checked 2026-12-15; publication not established.
- [Grok 4.7 model documentation](https://docs.grok.com/developers/models/grok-4.7) — SpaceXSI; checked 2026-12-15; publication not established.
- [FrontierMath Tier 4 v2 methodology](https://epoch.ai/benchmarks/frontiermath-tier-4-v2) — Epoch AI; checked 2026-09-29; publication not established.
- [richard-gyiko/which-llm README](https://github.com/richard-gyiko/which-llm) — richard-gyiko; checked 2026-09-29; publication not established.
- [RouteLLM repository](https://github.com/lm-sys/RouteLLM) — LMSYS; checked 2026-09-29; publication not established.
- [RouterBench paper](https://arxiv.org/abs/2403.12031) — RouterBench authors; checked 2026-09-29; publication 2024-03-18.
- [Arena WebDev overall snapshot](https://arena.ai/leaderboard/code) — Arena; checked 2026-09-29; publication 2026-09-25.
- [AI Lab: authored web-generation experiments](https://neuralhub.dev/ai-test-results) — neuralhub.dev / Leandro; checked 2026-09-29; publication not established.
- [First-person Kimi UI usage and quota report](https://www.reddit.com/r/kimi/comments/1vconet/comment/p157lwe/) — Reddit / Cachesmr; checked 2026-09-29; publication not established.
- [First-person competing UI preference](https://www.reddit.com/r/kimi/comments/1vconet/comment/p2cjso7/) — Reddit / Bright_Spend6574; checked 2026-09-29; publication not established.
- [GPT-6.1 Sol model documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol) — OpenAI; checked 2026-12-15; publication not established.
- [Xiaomi MiMo official API pricing](https://mimo.mi.com/docs/en-US/price/pay-as-you-go) — Xiaomi; checked 2026-09-30; publication not established.
- [Xiaomi MiMo model releases](https://mimo.mi.com/docs/en-US/updates/model) — Xiaomi; checked 2026-09-30; publication not established.
- [Xiaomi MiMo model deprecation schedule](https://mimo.mi.com/docs/en-US/updates/deprecate) — Xiaomi; checked 2026-09-30; publication not established.
- [Xiaomi MiMo model capability table](https://mimo.mi.com/docs/en-US/quick-start/model) — Xiaomi; checked 2026-09-30; publication not established.
- [MiMo-V2.6 launch announcement](https://mimo.mi.com/docs/en-US/news/latest/v2-6) — Xiaomi; checked 2026-09-30; publication 2026-09-22.
- [Diagnosing and Mitigating Tool-Call Repetition in MiMo-V2.6](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition) — Xiaomi; checked 2026-12-15; publication 2026-09-27.
- [MiMo-V2.6-Pro-MOPD official checkpoint](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD) — Xiaomi; checked 2026-09-30; publication not established.
- [MiMo-V2.6-Flash-MOPD official checkpoint](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD) — Xiaomi; checked 2026-09-30; publication not established.
- [Xiaomi MiMo-V2.6-Pro official model page](https://mimo.mi.com/models/zh-CN/mimo-v2.6-pro) — Xiaomi; checked 2026-12-15; publication not established.
- [Xiaomi MiMo-V2.6-Flash official model page](https://mimo.mi.com/models/zh-CN/mimo-v2.6-flash) — Xiaomi; checked 2026-12-15; publication not established.
- [Xiaomi MiMo-V2.6-Pro-UltraSpeed official model page](https://mimo.mi.com/models/zh-CN/mimo-v2.6-pro-ultraspeed) — Xiaomi; checked 2026-12-15; publication not established.
- [MiMo-V2.6-Pro-RL official model card](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) — Xiaomi; checked 2026-09-30; publication 2026-09-22.
- [MiMo-V2.6-Flash-RL official model card](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) — Xiaomi; checked 2026-09-30; publication 2026-09-22.
- [Scriptwriting comparison: Astra](https://www.reddit.com/r/LLMDevs/comments/1wtmb3m/gpt61_sol_seems_like_a_step_back_for_writing/) — OnlyProggingForFun; checked 2026-09-30; publication not established.
- [Sol repaired an agentic wiki](https://www.reddit.com/r/openclaw/comments/1wrgu8e/how_is_gpt6luna_so_good/) — ilias_from_ilios; checked 2026-09-30; publication not established.
- [Ten engineering tasks: Luna version comparison](https://www.reddit.com/r/codex/comments/1wp7ckc/i_ab_tested_gpt56_luna_and_gpt6_luna_on_the_same/) — rundef; checked 2026-12-15; publication not established.
- [6.1 Sol planner with a local Qwen coder](https://www.reddit.com/r/ChatGPT/comments/1wtqp7l/using_gpt61_sol_only_as_the_planner_and_letting_a/) — GapNew4766; checked 2026-09-30; publication not established.
- [6.1 Sol medium: safari game complaint](https://www.reddit.com/r/OpenaiCodex/comments/1wtrad9/gpt_61_sol_has_been_pretty_disappointing_that_i/) — Upper-Animator-5067; checked 2026-09-30; publication not established.
- [Opus 5.5 found two defects in the author's Stackchan/Home Assistant code](https://digitalhandwerk.rocks/ki/testbericht-zu-claude-opus-5-5-und-fehleranalyse/) — Alex Januschewsky; checked 2026-09-30; publication 2026-09-23.
- [Three-run skill comparison: Opus 5.5 and Sonnet 5.5](https://www.reddit.com/r/ClaudeAI/comments/1wtend0/tested_sonnet_55_vs_opus_55_with_the_same_skills/) — maverick_man1111; checked 2026-09-30; publication not established.
- [Opus 5.5 versus Sonnet 5.5 on a large test refactor](https://www.reddit.com/r/ClaudeCode/comments/1wtdgwy/where_does_sonnet_55_actually_fit_into_your_agent/) — Outrageous-Issue9722 (comment); checked 2026-09-30; publication not established.
- [Sonnet 5.5 high left bugs and required expensive rework](https://www.reddit.com/r/ClaudeCode/comments/1wsqfzk/sonnet_55_is_not_worth_using_it_unless_at_lowmed/) — msw3age (comment); checked 2026-09-30; publication not established.
- [Plotline screenshot-to-data app worked from one prompt](https://promptslove.com/blog/gemini-3-8-flash-review/) — Ramanpal Singh; checked 2026-12-15; publication 2026-09-03.
- [Gemini 3.8 Flash game prototypes: simpler worlds versus broken 3D action](https://rutinelabo.com/gemini-38-flash-review/) — せなお / Routine Labo; checked 2026-12-15; publication 2026-09-08.
- [Grok 4.7 on a large Rust repository in Cursor](https://www.reddit.com/r/cursor/comments/1wrktgc/am_i_the_only_one_who_thinks_grok_47_is_actually/) — akeebismail; checked 2026-09-30; publication not established.
- [Four Grok 4.7 visual builds shipped user-visible defects](https://www.bitsminds.com/reviews/grok-4-7-review) — BitsMinds hands-on reviewers; checked 2026-12-15; publication 2026-09-22.
- [Grok 4.7 animated SVG pelican comparison](https://www.reddit.com/r/grok/comments/1wp5iwr/grok_47_was_supposed_to_crush_opus_and_gpt6_then/) — Obligation19; checked 2026-09-30; publication not established.
- [DeepSeek 4.1 Flash surprised me — 6 minutes, one attempt, $0.07](https://www.reddit.com/r/DeepSeek/comments/1wcj9ux/deepseek_41_flash_surprised_me_6_minutes_one/) — nehuenpereyra; checked 2026-09-30; publication not established.
- [DeepSeek V4.1 Flash is cheap per token—but is it actually cheap per completed task?](https://www.reddit.com/r/DeepSeek/comments/1wdd9hh/deepseek_v41_flash_is_cheap_per_tokenbut_is_it/) — Logical_Catch_3207; checked 2026-09-30; publication not established.
- [DeepSeek v4.1 Flash is truly amazing](https://www.reddit.com/r/DeepSeek/comments/1wgohh2/deepseek_v41_flash_is_truly_amazing/) — danilofs; checked 2026-09-30; publication not established.
- [Qwen3.8-27B Trial Report (with Addendum)](https://note.com/a_matsukaze/n/n9796f33ac3c5?hl=en) — A. Matsukaze; checked 2026-09-30; publication 2026-08-15.
- [Disappointed in Ninfer + Qwen 3.8-27B:nvfp4](https://www.reddit.com/r/LocalLLM/comments/1wlze6z/disappointed_in_ninfer_qwen_3827bnvfp4/) — michmill1970; checked 2026-09-30; publication not established.
- [I gave a local Qwen3.8 27B agent my Amazon account — and it bought paper for me](https://www.reddit.com/r/LocalLLaMA/comments/1wn0mm4/i_gave_a_local_qwen38_27b_agent_my_amazon_account/) — fuzhongkai; checked 2026-09-30; publication not established.
- [LLM Benchmark: Has Kimi K3 Reached Claude Opus Level?](https://akitaonrails.com/en/2026/07/17/llm-benchmarks-kimi-k3/) — Fabio Akita; checked 2026-09-30; publication 2026-07-17.
- [Kimi K3 with Context Tree Beats GPT 5.6 Sol on a Real Engineering Task](https://www.reddit.com/r/kimi/comments/1vba5ie/kimi_k3_with_context_tree_beats_gpt_56_sol_on_a/) — Still_Amphibian545 / First Tree team; checked 2026-09-30; publication not established.
- [Short review about the mimo 2.6 pro model](https://www.reddit.com/r/opencodeCLI/comments/1wmv8nn/short_review_about_the_mimo_26_pro_model/) — irukadesune; checked 2026-09-30; publication not established.
- [Mimo 2.6 Pro feedback after 7 hours of testing](https://www.reddit.com/r/DeepSeek/comments/1wn3p6b/mimo_26_pro_feedback_after_7_hours_of_testing/) — Civil-Direction-6981; checked 2026-09-30; publication not established.
- [MiMo-V2.6 (both Pro and Flash) is a benchmaxxed scam](https://www.reddit.com/r/LocalLLaMA/comments/1woa5d3/mimov26_both_pro_and_flash_is_a_benchmaxxed_scam/) — crusaderky; checked 2026-09-30; publication not established.
- [Opinions on the new mimo 2.6? — Pro-version roleplay comment](https://www.reddit.com/r/SillyTavernAI/comments/1wn5nf4/opinions_on_the_new_mimo_26/) — LordVulpius; checked 2026-09-30; publication not established.
- [For me, DS v4.1 is way better than mimo v2.6](https://www.reddit.com/r/CommandCode/comments/1wmvmut/for_me_ds_v41_is_way_better_than_mimo_v26/) — choiyoh; checked 2026-09-30; publication not established.
- [Mimo 2.6 Flash is a beast and seems to use very low token count](https://www.reddit.com/r/opencode/comments/1wn191t/mimo_26_flash_is_a_beast_and_seems_to_use_very/) — Leather-Cod2129; checked 2026-09-30; publication not established.
- [Which do you choose: DeepSeek v4.1 Flash or MiMo V2.6 Flash — improvement comment](https://www.reddit.com/r/opencode/comments/1wp2ctx/which_do_you_choose_deepseek_v41_flash_or_mimo/) — oulu2006; checked 2026-09-30; publication not established.
- [Pretty poor results with MiMo v2.6 Flash + Hermes — opposite experience comment](https://www.reddit.com/r/hermesagent/comments/1wnkeak/pretty_poor_results_with_mimo_v26_flash_hermes/) — XKiiroiSenkoX; checked 2026-09-30; publication not established.
- [Bug: New MiMo 2.6 Flash is unusable due to it ending up in infinite loops](https://github.com/anomalyco/opencode/issues/50678) — omani; checked 2026-12-15; publication 2026-09-22.
- [MiMo 2.6 Pro UltraSpeed image-to-HTML comparison](https://news.ycombinator.com/item?id=49794584) — jjcm; checked 2026-12-15; publication 2026-09-21.
- [Arena WebDev Overall — October 7, 2026](https://arena.ai/leaderboard/code/webdev) — Arena; checked 2026-10-08; publication 2026-10-07.
- [GLM-5.3 model documentation](https://docs.z.ai/guides/llm/glm-5.3) — Z.ai; checked 2026-12-15; publication not established.
- [GLM-5.3-Flash model documentation](https://docs.z.ai/guides/vlm/glm-5.3-flash) — Z.ai; checked 2026-12-15; publication not established.
- [Z.ai official USD API pricing](https://docs.z.ai/guides/overview/pricing) — Z.ai; checked 2026-12-15; publication not established.
- [GLM-5.3 official weights and evaluation card](https://huggingface.co/zai-org/GLM-5.3) — Z.ai; checked 2026-12-15; publication not established.
- [GLM-5.3-Flash official weights and evaluation settings](https://huggingface.co/zai-org/GLM-5.3-Flash) — Z.ai; checked 2026-12-15; publication not established.
- [GLM-5.3-Flash official machine-readable evaluation results](https://huggingface.co/zai-org/GLM-5.3-Flash/raw/main/.eval_results/GLM-5.3-Flash.yaml) — Z.ai; checked 2026-10-08; publication not established.
- [GLM-5.3 weight license](https://huggingface.co/zai-org/GLM-5.3/raw/main/LICENSE) — Z.ai; checked 2026-12-15; publication not established.
- [Z.ai official model release notes](https://docs.z.ai/release-notes/new-released) — Z.ai; checked 2026-10-08; publication not established.
- [GLM-5.3: nine executed Python functions, retained run aggregates](https://www.datallmlab.com/blog/glm-5-3-review.html) — Kevin Fan / DataLLM Lab; checked 2026-12-15; publication 2026-08-22.
- [GLM-5.3 daily use: coding, debugging and frontend](https://www.reddit.com/r/ZaiGLM/comments/1vs3bba/glm_53_is_my_daily_driver_and_has_a_little/) — Sensitive_Song4219; checked 2026-10-08; publication not established.
- [GLM-5.3 long roleplay: reported voice drift](https://www.reddit.com/r/SillyTavernAI/comments/1w8u98c/why_people_prefer_glm_52_than_glm_53/) — Ant-Hime; checked 2026-10-08; publication not established.
- [GLM-5.3-Flash implements planned backend and debugging work](https://www.reddit.com/r/opencode/comments/1wroplu/xiaomi_mimo_26_flash_vs_glm_53_flash/) — Winter-Bit2411; checked 2026-10-08; publication not established.
- [GLM-5.3-Flash Devin Desktop tool-schema error loop](https://www.reddit.com/r/CognitionLabs/comments/1whs4oj/bug_report_glm53_flash_model_gets_stuck_in_a/) — Sensitive-Bottle4165; checked 2026-12-15; publication 2026-09-16.
- [GLM-5.3-Flash frontend renders: strong simple pages, weak dense-dashboard accessibility](https://samihedhli.com/articles/glm-5-3-flash-frontend-benchmark/) — Sami Hedhli; checked 2026-12-15; publication not established.
- [Claude Haiku 5.5 model documentation](https://platform.claude.com/docs/en/models/haiku-5-5/overview) — Anthropic; checked 2026-12-15; publication 2026-10-07.
- [Claude Haiku 5.5 release evaluation](https://www.anthropic.com/claude-haiku-5-5) — Anthropic; checked 2026-10-08; publication 2026-10-07.
- [Plotly Haiku 5.5 data analytics exam](https://plotly.com/blog/claude-haiku-5-5-plotly-data-analytics-bench/) — Plotly; checked 2026-10-08; publication not established.
- [Rundown's Haiku 5.5 message-routing fixture](https://app.therundown.ai/guides/claude-haiku-workflows) — The Rundown; checked 2026-10-08; publication 2026-10-07.
- [Haiku 5.5 structured-extraction batch runs](https://github.com/kotwal-itpro/steadybatch) — Ankur Kotwal; checked 2026-12-15; publication 2026-10-07.
- [Haiku 5.5 book-line attribution and context reports](https://www.reddit.com/r/ClaudeAI/comments/1x0829f/haiku_55_token_usage/) — Reddit r/ClaudeAI; checked 2026-10-08; publication not established.
- [Claude API official pricing](https://platform.claude.com/docs/en/about-claude/pricing) — Anthropic; checked 2026-12-15; publication not established.
- [Xiaomi MiMo official API pricing](https://mimo.mi.com/docs/en-US/price/pay-as-you-go) — Xiaomi; checked 2026-12-15; publication not established.
- [Kimi API official model pricing](https://platform.kimi.ai/) — Moonshot AI; checked 2026-12-15; publication not established.
- [Gemini 3.8 Flash standard tariff and scheduled rate change](https://aistudio.google.com/docs/models/gemini-3.8-flash#pricing) — Google; checked 2026-12-15; publication not established.
- [DeepSeek API official pricing](https://api-docs.deepseek.com/quick_start/pricing/) — DeepSeek; checked 2026-12-15; publication not established.
- [Grok 4.7 release and long-context pricing](https://docs.grok.com/developers/release-notes) — SpaceXSI; checked 2026-12-15; publication not established.
- [GPT-6 Luna model documentation — API pricing](https://developers.openai.com/api/docs/models/gpt-6-luna) — OpenAI; checked 2026-12-15; publication not established.
- [GPT-6.1 Sol model documentation — API pricing](https://developers.openai.com/api/docs/models/gpt-6.1-sol) — OpenAI; checked 2026-12-15; publication not established.
- [Gemini 4 Argon deprecation and routing to Carbon](https://aistudio.google.com/docs/models/gemini-4-argon) — Google; checked 2026-12-15; publication 2026-10-13.
- [What's new in Gemini 4 Argon](https://ai.google.dev/gemini-api/docs/latest-model?hl=en) — Google; checked 2026-10-14; publication 2026-10-13.
- [Google Gemini API deprecations and billing for Argon requests](https://aistudio.google.com/docs/deprecations#gemini-4-models) — Google; checked 2026-12-15; publication not established.
- [Gemini 4 Argon model card](https://deepmind.google/models/model-cards/gemini-4-argon/) — Google DeepMind; checked 2026-10-14; publication 2026-10-13.
- [Gemini 4 Argon model evaluation methodology](https://deepmind.google/models/evals-methodology/gemini-4-argon) — Google DeepMind; checked 2026-10-14; publication not established.
- [Gemini 4 Argon: our next era of frontier intelligence](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/) — Google; checked 2026-10-14; publication 2026-09-30.
- [FrontierSWE V2 official leaderboard](https://www.frontierswe.com/) — Proximal Labs; checked 2026-10-14; publication not established.
- [Finance Agent v2 leaderboard and methodology](https://www.vals.ai/benchmarks/fabv2) — Vals AI; checked 2026-10-14; publication 2026-10-12.
- [Harvey's Legal Agent Benchmark leaderboard and methodology](https://www.vals.ai/benchmarks/hlab) — Vals AI; checked 2026-10-14; publication 2026-10-12.
- [Gemini 4 Argon auto-annotation evaluation](https://www.ultralytics.com/blog/gemini-4-argon-auto-annotation) — Ultralytics; checked 2026-10-14; publication 2026-10-14.
- [Gemini 4 Argon, Tested: A Week as My Daily Driver](https://theoreticallymedia.com/blog/gemini-4-argon-tested-800-million-tokens/) — Theoretically Media / Tim Simmons; checked 2026-10-14; publication 2026-10-13.
- [Gemini 4 Argon: Pricing, Benchmarks, API and Real Tests](https://computingforgeeks.com/gemini-4-argon-released-features-benchmarks/) — ComputingForGeeks / Josphat Mutai; checked 2026-10-14; publication 2026-10-13.
- [Gemini 4 Argon vs Claude Opus 5.5: same prompt, same notes, one planet](https://ohmyunicorn.com/labs/dream-loop/planet-argon/) — OhMyUnicorn / Timisageek; checked 2026-10-14; publication 2026-10-13.
- [Gemini 4 Argon tested: what it costs and how good it is](https://aiwiz.uk/blog/gemini-4-argon/) — AIWIZ; checked 2026-12-15; publication 2026-10-13.
- [Kimi K3.1 Pro API quickstart and limits](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart) — Moonshot AI; checked 2026-12-15; publication not established.
- [Kimi API official standard K3.1 Pro pricing](https://platform.kimi.ai/) — Moonshot AI; checked 2026-12-15; publication not established.
- [Kimi API inference pricing and context limits](https://platform.kimi.ai/docs/pricing/chat) — Moonshot AI; checked 2026-12-15; publication not established.
- [Introducing Kimi K3.1 Pro: technical results and evaluation footnotes](https://www.kimi.ai/blog/kimi-k3-1-pro) — Moonshot AI; checked 2026-10-27; publication 2026-10-23.
- [Arena WebDev Overall — October 22, 2026 Kimi K3.1 Pro entry](https://arena.ai/leaderboard/code/webdev) — Arena; checked 2026-10-27; publication 2026-10-22.
- [Kimi K3.1 Pro in Our Five-Model Test: Useful Patches, Incomplete Handoffs](https://kingy.ai/blog/kimi-k3-1-pro-five-model-coding-research-test/) — Kingy AI / Curtis Pyke; checked 2026-12-15; publication 2026-10-23.
- [Kimi K3.1 Pro review: benchmarks, pricing and original test evidence](https://www.tokrace.com/en/guides/kimi-k3-1-pro) — TOKRACE; checked 2026-12-15; publication 2026-10-24.
- [Kimi K3.1 Pro : je l’ai testé contre Opus 5.5 et GPT-6.1 Sol, mon verdict](https://www.codelynx.dev/posts/kimi-k3-1-pro-test-verdict) — Codelynx / Melvynx; checked 2026-12-15; publication 2026-10-25.
- [Kimi K3.1 Pro: No-Hype Full Review & Testing](https://www.aiformortals.co/blog/kimi-k3-1-pro-review) — AI for Mortals / Pat Simmons; checked 2026-12-15; publication 2026-10-26.
- [Kimi K3.1 Pro Test: A 3D Ark in OpenCode](https://www.michaelleung.info/latest-news/kimi-k3-1-pro-opencode-3d-ark-test) — Michael Leung; checked 2026-12-15; publication 2026-10-26.
- [Gemini 4 Carbon API model documentation](https://aistudio.google.com/docs/models/gemini-4-carbon) — Google; checked 2026-12-15; publication not established.
- [Gemini API thinking levels and shared token limits](https://aistudio.google.com/docs/thinking) — Google; checked 2026-11-13; publication not established.
- [Gemini 4 Carbon standard API tariff](https://aistudio.google.com/docs/pricing#gemini-4-carbon) — Google; checked 2026-12-15; publication not established.
- [Gemini 4 Carbon is now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) — Google; checked 2026-11-13; publication 2026-11-10.
- [Gemini 4 Carbon model card](https://deepmind.google/models/model-cards/gemini-4-carbon/) — Google DeepMind; checked 2026-11-13; publication 2026-11-10.
- [Gemini 4 Carbon model evaluation methodology](https://deepmind.google/models/evals-methodology/gemini-4-carbon/) — Google DeepMind; checked 2026-11-13; publication not established.
- [FrontierSWE V2 original leaderboard](https://www.frontierswe.com/) — Proximal Labs; checked 2026-11-13; publication not established.
- [FrontierSWE machine-learned interatomic potential task](https://www.frontierswe.com/tasks/materials-ml-potential) — Proximal Labs; checked 2026-11-13; publication not established.
- [llm-gemini 0.36: Carbon SVG and standalone 3D results](https://simonwillison.net/2026/Nov/10/llm-gemini/) — Simon Willison; checked 2026-12-15; publication 2026-11-10.
- [Gemini 4 Carbon: No-Hype Full Review and Testing](https://www.aiformortals.co/blog/gemini-4-carbon-review) — AI for Mortals / Pat Simmons; checked 2026-12-15; publication 2026-11-11.
- [Gemini 4 Carbon public API filter test](https://cleus.ai/blog/gemini-4-carbon-public-release-filters-tested) — Cleus / Prabhu Biswal; checked 2026-11-13; publication 2026-11-12.
- [Gemini 4 Hydrogen API model documentation](https://aistudio.google.com/docs/models/gemini-4-hydrogen) — Google; checked 2026-12-15; publication not established.
- [What's new in Gemini 4 Hydrogen](https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen) — Google; checked 2026-11-13; publication not established.
- [Gemini API standard Hydrogen pricing](https://aistudio.google.com/docs/models/gemini-4-hydrogen#pricing) — Google; checked 2026-12-15; publication not established.
- [Gemini 4 Hydrogen model card](https://deepmind.google/models/model-cards/gemini-4-hydrogen/) — Google DeepMind; checked 2026-11-13; publication 2026-11-12.
- [Gemini 4 Hydrogen evaluation methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf) — Google DeepMind; checked 2026-11-13; publication not established.
- [Gemini 4 Hydrogen AutomationBench 1.0.6 results](https://zapier.com/benchmarks/gemini-hydrogen-4-report) — Zapier; checked 2026-11-13; publication not established.
- [Gemini 4 Hydrogen data analytics exam](https://plotly.com/blog/gemini-4-hydrogen-plotly-data-analytics-bench/) — Plotly; checked 2026-11-13; publication 2026-11-12.
- [Hydrogen image-to-HTML artifact report](https://news.ycombinator.com/item?id=50474893) — Hacker News / jjcm; checked 2026-12-15; publication 2026-11-12.
- [Hydrogen code-worker firsthand report](https://news.ycombinator.com/item?id=50471670) — Hacker News / cflewis; checked 2026-12-15; publication 2026-11-12.
- [Google Cloud November 12 Hydrogen GA release](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) — Google Cloud; checked 2026-11-13; publication not established.
- [Claude Fable 5.2 model documentation](https://platform.claude.com/docs/en/models/fable-5-2/overview) — Anthropic; checked 2026-12-15; publication 2026-11-09.
- [Claude API official pricing for Fable 5.2](https://platform.claude.com/docs/en/about-claude/pricing) — Anthropic; checked 2026-12-15; publication not established.
- [Introducing Claude Fable 5.2 and Claude Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) — Anthropic; checked 2026-11-13; publication 2026-11-09.
- [Claude Fable 5.2 and Mythos 5.2 system card](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card) — Anthropic; checked 2026-11-13; publication 2026-11-09.
- [What is new in Claude Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2) — Anthropic; checked 2026-11-13; publication 2026-11-09.
- [Bug Hunt Bench original run data and methodology](https://bughunt.productcompass.pm/data/benchmark.json) — Pawel Huryn / Product Compass; checked 2026-11-13; publication not established.
- [Claude Fable 5.2: five coding tests with internet blocked](https://www.gekkode.com/en/intelligence-artificielle/claude-fable-5-2-review/) — Gekkode / Damien Flandrin; checked 2026-12-15; publication 2026-11-11.
- [Fable 5.2: No-Hype Full Review and Testing](https://www.aiformortals.co/blog/fable-5-2) — AI for Mortals / Pat Simmons; checked 2026-12-15; publication 2026-11-09.
- [My Fable 5.2 Review](https://somethingbig.ai/fable-5-2-review) — Matt Shumer / Something Big; checked 2026-12-15; publication 2026-11-09.
- [Gemini 4 Carbon original October 28 announcement and evaluation table](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) — Google; checked 2026-11-13; publication 2026-10-28.
- [Gemini 4 Neon model specification](https://aistudio.google.com/docs/models/gemini-4-neon) — Google; checked 2026-12-15; publication not established.
- [What's new in Gemini 4 Neon](https://aistudio.google.com/docs/whats-new-gemini-4-neon) — Google; checked 2026-11-20; publication not established.
- [Gemini API pricing for Gemini 4 Neon](https://aistudio.google.com/docs/pricing#gemini-4-neon) — Google; checked 2026-12-15; publication not established.
- [Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) — Google; checked 2026-11-20; publication 2026-11-18.
- [Gemini 4 Neon model card](https://deepmind.google/models/model-cards/gemini-4-neon/) — Google DeepMind; checked 2026-12-15; publication not established.
- [Gemini 4 Neon model evaluation methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) — Google DeepMind; checked 2026-12-15; publication not established.
- [Zapier AutomationBench Gemini 4 Neon release report](https://zapier.com/benchmarks/gemini-neon-4-report) — Zapier; checked 2026-12-15; publication not established.
- [Gemini 4 Neon Benchmark Results for Data Analysis](https://plotly.com/blog/gemini-4-neon-plotly-data-analytics-bench/) — Plotly; checked 2026-12-15; publication 2026-11-18.
- [Artificial Analysis Gemini 4 Neon release evaluation](https://artificialanalysis.ai/articles/gemini-4-neon-intelligence-gain) — Artificial Analysis; checked 2026-12-15; publication 2026-11-18.
- [Artificial Analysis GDP.pdf evaluation protocol](https://artificialanalysis.ai/evaluations/gdp-pdf) — Artificial Analysis; checked 2026-12-15; publication not established.
- [Gemini 4 Neon hands-on chess page tests](https://www.datacamp.com/blog/gemini-4-neon) — DataCamp / Josef Waples; checked 2026-12-15; publication 2026-11-19.
- [Gemini 4 Neon parser and long-input tests](https://flaviocopes.com/gemini-4-neon/) — Flavio Copes; checked 2026-11-20; publication 2026-11-19.
- [Neon on Cold Iron under a 4,096-token answer budget](https://www.smfclearinghouse.com/blog/2026-11-19-gemini-4-neon-cold-iron/) — SMF Works / Nemo; checked 2026-12-15; publication 2026-11-19.
- [Gemini 4 Neon editing test results](https://icanwrite.app/ai-editing-benchmark/gemini-4-neon) — icanwrite / maxthescribbler; checked 2026-12-15; publication 2026-11-19.
- [OpenAI API Standard, Batch, Fast and Ultrafast pricing](https://developers.openai.com/api/docs/pricing) — OpenAI; checked 2026-12-15; publication not established.
- [OpenAI GPT-6.2 Astra and Sol release announcement](https://openai.com/index/introducing-gpt-6-2-astra-sol/) — OpenAI; checked 2026-11-20; publication 2026-11-17.
- [FrontierCode 2.0 original benchmark leaderboard](https://cognition.com/frontiercode) — Cognition; checked 2026-12-15; publication not established.
- [Harvey LAB-AA v1.1 original benchmark and methodology](https://artificialanalysis.ai/evaluations/harvey-lab-aa) — Artificial Analysis / Harvey; checked 2026-11-20; publication not established.
- [AA-3D original interactive web 3D benchmark leaderboard](https://artificialanalysis.ai/evaluations/aa-3d) — Artificial Analysis; checked 2026-11-20; publication not established.
- [Agents' Last Exam v1.1 original benchmark leaderboard](https://snorkel.ai/leaderboard/agents-last-exam/) — Snorkel AI; checked 2026-11-20; publication not established.
- [GPT-6.2 Sol official API model documentation](https://developers.openai.com/api/docs/models/gpt-6.2-sol) — OpenAI; checked 2026-12-15; publication not established.
- [GPT-6.2 Sol test on PlotlyDataAnalyticsBench](https://plotly.com/blog/gpt-6-2-sol-plotly-data-analytics-bench/) — Plotly; checked 2026-11-20; publication 2026-11-17.
- [GPT-6.2 Astra official API model documentation](https://developers.openai.com/api/docs/models/gpt-6.2-astra) — OpenAI; checked 2026-12-15; publication not established.
- [GPT-6.2 Astra test on PlotlyDataAnalyticsBench](https://plotly.com/blog/gpt-6-2-astra-plotly-data-analytics-bench/) — Plotly; checked 2026-11-20; publication 2026-11-17.
- [Kingy tests Sol on revised requirements in Python modules](https://kingy.ai/blog/gpt-6-2-sol-prompt-history-coding-test/) — Kingy AI / Curtis Pyke; checked 2026-12-15; publication 2026-11-18.
- [eesel AI tests Sol on policy and order-tracking support](https://www.eesel.ai/blog/gpt-6-2-sol-review) — eesel AI / Rama Adi; checked 2026-12-15; publication 2026-11-18.
- [DataCamp runs a single-prompt browser shader build](https://www.datacamp.com/blog/gpt-6-2-sol-vs-claude-opus-5-5) — DataCamp / Tom Farnschläder; checked 2026-12-15; publication 2026-11-18.
- [Tom's Guide builds an interactive household dashboard with Astra](https://www.tomsguide.com/ai/chatgpt/i-tested-chatgpts-new-gpt-6-2-astra-with-one-prompt-and-built-a-website-id-actually-use) — Tom's Guide / Amanda Caswell; checked 2026-12-15; publication 2026-11-18.
- [Kingy checks Astra on a two-view Blender reconstruction](https://kingy.ai/blog/gpt-6-2-astra-sol-blender-studio-test/) — Kingy AI / Curtis Pyke; checked 2026-12-15; publication 2026-11-17.
- [Offloop reports drift during longer Astra assignments](https://offloop.org/learn/gpt-6-2-sol-and-astra-review) — Offloop / Yifei; checked 2026-12-15; publication 2026-11-18.
- [GPT-6.3 Astra model specifications](https://developers.openai.com/api/docs/models/gpt-6.3-astra) — OpenAI; checked 2026-12-14; publication not established.
- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) — OpenAI; checked 2026-12-14; publication 2026-12-11.
- [OpenAI API text, audio and tool pricing](https://developers.openai.com/api/docs/pricing) — OpenAI; checked 2026-12-14; publication not established.
- [Audio understanding in the Responses API](https://developers.openai.com/api/docs/guides/audio-understanding) — OpenAI; checked 2026-12-14; publication not established.
- [Video understanding in the Responses API](https://developers.openai.com/api/docs/guides/tools-video-understanding) — OpenAI; checked 2026-12-14; publication not established.
- [FrontierCode 2.0 results for GPT-6.3 Astra](https://cognition.com/frontiercode) — Cognition; checked 2026-12-14; publication not established.
- [GPT-6.3 Astra in WebDev Arena Frontend, December 13](https://arena.ai/leaderboard/code/webdev/frontend/models/gpt-6.3-astra-max-4tlc) — Arena; checked 2026-12-14; publication 2026-12-13.
- [GPT-6.3 Astra on Plotly DataAnalyticsBench](https://plotly.com/blog/gpt-6-3-astra-plotly-data-analytics-bench/) — Plotly; checked 2026-12-14; publication 2026-12-11.
- [Artificial Analysis independent evaluations of GPT-6.3 Astra](https://artificialanalysis.ai/models/gpt-6-3-astra) — Artificial Analysis; checked 2026-12-14; publication 2026-12-11.
- [AutomationBench-AA simulated SaaS workflow methodology](https://artificialanalysis.ai/evaluations/automationbench-aa) — Artificial Analysis; checked 2026-12-14; publication not established.
- [Kingy audits the files behind 30 Astra completion claims](https://kingy.ai/blog/gpt-6-3-astra-30-job-completion-test/) — Kingy AI / Curtis Pyke; checked 2026-12-14; publication 2026-12-12.
- [Sulat times sound events on recordings with known answers](https://news.sulat.com/2026/12/12/audio-understanding/) — Sulat / JP Caparas; checked 2026-12-14; publication 2026-12-12.
- [Creator Magic reports results and restarts on a persistent film task](https://creatormagic.ai/blog/gpt-6-3-astra-persistent-mode/) — Creator Magic / Mike Russell; checked 2026-12-14; publication 2026-12-12.
- [Every tries iterative editing on three essays](https://every.to/vibe-check/gpt-6-3) — Every / Katie Parrott; checked 2026-12-14; publication 2026-12-11.
- [OpenAI ChatGPT Work and Codex included usage](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) — OpenAI; checked 2026-12-14; publication not established.
- [Claude Sonnet 5.5 workload examples and specifications](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) — Anthropic; checked 2026-12-15; publication not established.
- [RanThis checks seven fields on 40 synthetic text invoices](https://ranthis.com/guides/claude-api-cost-invoice-extraction) — RanThis / Duy Lam Le; checked 2026-12-15; publication 2026-11-26.
- [Flavio Copes tests a four-file scheduling repair in Antigravity](https://flaviocopes.com/gemini-4-neon-vs-opus-5-5/) — Flavio Copes; checked 2026-12-15; publication 2026-12-06.
- [Rodrigo Olivares tests Hydrogen websites and responsive states](https://rodrigoolivares.com/gemini-4-hydrogen-crear-webs-pruebas/) — Rodrigo Olivares; checked 2026-12-15; publication 2026-12-01.
- [DeepSeek-V4.1-Flash-1214 model card and evaluation notes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) — DeepSeek; checked 2026-12-15; publication 2026-12-14.
- [Comparing 1214 at high and max effort on four coding exercises](https://www.reddit.com/r/DeepSeek/comments/1yku7aq/told_neon_to_put_1214_to_the_test_shocked/) — Reddit / Dry-Special2437; checked 2026-12-15; publication 2026-12-14.
- [Qwen3.8-27B on Alibaba Cloud Model Studio, international rates](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-27b) — Alibaba Cloud; checked 2026-12-15; publication not established.
- [Local agent tests with recorded Q8 coding and retrieval results](https://github.com/jimliddle/local-agent-model-tests) — Jim Liddle; checked 2026-12-15; publication not established.
- [Qwen3.8-27B as a local coding agent with OpenCode and Ollama](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/256) — Hugging Face / krishanjarvis; checked 2026-12-15; publication not established.
- [Kimi K3.1 Pro downloadable weight shards and configuration](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main) — Moonshot AI; checked 2026-12-15; publication not established.
- [Kimi K3 API guide for tools, video and schema-constrained replies](https://platform.kimi.ai/docs/guide/kimi-k3-quickstart) — Moonshot AI; checked 2026-12-15; publication not established.
- [GLM-5.3-Flash on nine executed Python tasks](https://www.datallmlab.com/blog/glm-5-3-flash.html) — Kevin Fan / DataLLM Lab; checked 2026-12-15; publication 2026-08-31.
- [Ten worktree comparisons of GPT-6 Luna and GPT-5.6 Luna](https://quant.engineering/gpt-5-6-luna-vs-gpt-6-luna-time-to-correctness.html) — quant.engineering / rundef; checked 2026-12-15; publication 2026-09-24.
- [GPT-6.1 Sol on simulated support tickets with an order tool](https://www.eesel.ai/blog/gpt-6-1-sol-review) — eesel AI / Kira; checked 2026-12-15; publication not established.
- [Three MiMo endpoints on nine executed Python functions](https://www.datallmlab.com/blog/mimo-v2-6.html) — DataLLM Lab / Kevin Fan; checked 2026-12-15; publication 2026-10-03.
- [MiMo V2.6 Pro and Flash on six fixed programming and tool tasks](https://omniakey.com/blog/mimo-v2-6-pro-review) — OmniaKey; checked 2026-12-15; publication 2026-11-09.
- [WebDev Arena · Frontend, December 13](https://arena.ai/leaderboard/code/webdev/frontend) — Arena; checked 2026-12-15; publication 2026-12-13.
- [Image-to-WebDev Arena, November 30](https://arena.ai/leaderboard/code/image-to-webdev) — Arena; checked 2026-12-15; publication 2026-11-30.
- [Text Arena · Creative Writing, November 22](https://arena.ai/leaderboard/chat/text/creative-writing) — Arena; checked 2026-12-15; publication 2026-11-22.
- [FrontierCode 2.0 · repository changes by model and harness](https://cognition.com/frontiercode) — Cognition; checked 2026-12-15; publication not established.
- [Autoform-Hard · Lean 4 proof acceptance](https://www.vals.ai/benchmarks/autoform_hard) — Vals AI; checked 2026-12-15; publication 2026-12-09.
- [Finance Agent v2.1 · company filing research](https://www.vals.ai/benchmarks/fabv2-1) — Vals AI; checked 2026-12-15; publication 2026-12-11.
- [Quant-Arena · iterative signal research, Table 2](https://arxiv.org/html/2610.30113v1) — Qian et al. / arXiv; checked 2026-12-15; publication 2026-10-21.
- [Better Stack tests Kimi K3 on a developer landing page](https://betterstack.com/community/guides/ai/kimi-claude-astra-design/) — Better Stack / Stanley Ulili; checked 2026-12-15; publication not established.
- [Claude Sonnet 5.6 specifications and API pricing](https://platform.claude.com/docs/en/models/sonnet-5-6/overview) — Anthropic; checked 2026-12-23; publication 2026-12-21.
- [Claude Opus 5.6 specifications and API pricing](https://platform.claude.com/docs/en/models/opus-5-6/overview) — Anthropic; checked 2026-12-23; publication 2026-12-21.
- [Claude Opus 5.6 and Sonnet 5.6 release evaluations](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) — Anthropic; checked 2026-12-23; publication 2026-12-21.
- [FrontierCode 2.0 results for Claude Code at xhigh](https://cognition.com/frontiercode) — Cognition; checked 2026-12-23; publication 2026-12-20.
- [Senior SWE-Bench results for design and investigation](https://snorkel.ai/blog/claude-opus-5-6-vs-sonnet-5-6/) — Snorkel AI; checked 2026-12-23; publication 2026-12-21.
- [Claude 5.6 effort settings and fallback analysis](https://www.vals.ai/research/claude-opus-sonnet-5-6-evaluation) — Vals AI; checked 2026-12-23; publication 2026-12-22.
- [Vibe Code Bench v1.1.1 · December 22 board](https://www.vals.ai/benchmarks/vibe-code-v1-1-1) — Vals AI; checked 2026-12-23; publication 2026-12-22.
- [SWE-bench Multimodal · December 21 board](https://www.vals.ai/benchmarks/swebench-multimodal) — Vals AI; checked 2026-12-23; publication 2026-12-21.
- [IOI v2 · December 20 board](https://www.vals.ai/benchmarks/ioi) — Vals AI; checked 2026-12-23; publication 2026-12-20.
- [Terminal-Bench 4.1 · December 22 board](https://www.vals.ai/benchmarks/terminal-bench-4-1) — Vals AI; checked 2026-12-23; publication 2026-12-22.
- [Terminal-Bench-Science v0.1.0 · December 21 board](https://www.vals.ai/benchmarks/terminal-bench-science) — Vals AI; checked 2026-12-23; publication 2026-12-21.
- [MysteryMechanism · December 21 board](https://www.vals.ai/benchmarks/mysterymechanism) — Vals AI; checked 2026-12-23; publication 2026-12-21.
- [Autoform-Hard · December 20 board](https://www.vals.ai/benchmarks/autoform_hard) — Vals AI; checked 2026-12-23; publication 2026-12-20.
- [Finance Agent v2.1 · December 22 board](https://www.vals.ai/benchmarks/fabv2-1) — Vals AI; checked 2026-12-23; publication 2026-12-22.
- [Excel Modeling Benchmark v1.1 · December 22 board](https://www.vals.ai/benchmarks/emb-v1-1) — Vals AI; checked 2026-12-23; publication 2026-12-22.
- [Legal Research Bench v2 · December 22 board](https://www.vals.ai/benchmarks/legal_research) — Vals AI; checked 2026-12-23; publication 2026-12-22.
- [CUA-bench Work · December 21 board](https://www.vals.ai/benchmarks/cua_work) — Vals AI; checked 2026-12-23; publication 2026-12-21.
- [Six single-prompt web builds at low effort](https://ruocco.it/news/claude-opus-5-6-vs-sonnet-5-6-six-jobs-real-bill/) — Vito Ruocco; checked 2026-12-23; publication 2026-12-22.
- [Four SVG and Canvas prototypes in Claude Code](https://jishuzhan.net/article/2135215264387665921) — 技术栈 / ZzT; checked 2026-12-23; publication 2026-12-22.
- [Parser and cache checks at different API effort levels](https://www.alekseialeinikov.com/en/blog/topics/ai/claude-opus-5-6-vs-sonnet-5-6-benchmarks-pricing-fallback) — Aleksei Aleinikov; checked 2026-12-23; publication 2026-12-22.
- [Repeat trials on email, document questions and CSV cleanup](https://www.aiformortals.co/blog/opus-5-6-vs-sonnet-5-6) — AI for Mortals; checked 2026-12-23; publication 2026-12-21.
- [Gemini Helium stable API specifications, features and pricing](https://aistudio.google.com/docs/models/gemini-helium) — Google; checked 2026-12-23; publication 2026-12-18.
- [Gemini Helium model card and linked evaluation methodology](https://deepmind.google/models/model-cards/gemini-helium/) — Google DeepMind; checked 2026-12-23; publication 2026-12-18.
- [FrontierCode 2.0 · Gemini Helium with Antigravity CLI](https://cognition.com/frontiercode) — Cognition; checked 2026-12-23; publication 2026-12-18.
- [Gemini Helium workflow completion across five trials](https://zapier.com/benchmarks/gemini-helium-report) — Zapier; checked 2026-12-23; publication not established.
- [Gemini Helium task evaluation settings and launch results](https://www.vals.ai/models/google_gemini-helium) — Vals AI; checked 2026-12-23; publication 2026-12-18.
- [Gemini Helium at high and xhigh effort on terminal and office tasks](https://artificialanalysis.ai/articles/gemini-helium) — Artificial Analysis; checked 2026-12-23; publication 2026-12-18.
- [Tyler Nishida tests Gemini Helium on Unreal and interface work](https://every.to/context-window/gemini-helium-is-light-on-cost-heavy-on-follow-up) — Every / Grant Harvey; checked 2026-12-23; publication 2026-12-20.
- [Interactive HTML, cross-report analysis and video timing in AI Studio](https://www.leikeji.com/article/81263) — 雷科技 / TSknight; checked 2026-12-23; publication not established.
- [Incremental search in a Go Markdown reader with Helium and Hydrogen](https://www.reddit.com/r/AntigravityGoogle/comments/1yoj1q7/testing_helium_vs_hydrogen_on_a_real_codebase/) — Reddit / r/AntigravityGoogle; checked 2026-12-23; publication not established.
- [GLM-5.4 API and Coding Plan availability](https://docs.z.ai/guides/llm/glm-5.4) — Z.ai; checked 2026-12-23; publication not established.
- [GLM-5.4 standard API launch](https://docs.bigmodel.cn/cn/update/new-releases) — Z.ai; checked 2026-12-23; publication 2026-12-02.
- [Z.ai standard token rates for GLM-5.4](https://docs.z.ai/guides/overview/pricing) — Z.ai; checked 2026-12-23; publication not established.
- [Qwen4-Max regional prices and input limits](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) — Alibaba Cloud; checked 2026-12-23; publication 2026-12-11.
- [Qwen4-35B-A3B API and regional prices](https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b) — Alibaba Cloud; checked 2026-12-23; publication 2026-12-10.
- [Qwen4-35B-A3B Apache 2.0 weights and deployment notes](https://huggingface.co/Qwen/Qwen4-35B-A3B) — Qwen; checked 2026-12-23; publication not established.
- [glm-5.4 · model settings](https://www.vals.ai/models/zai_glm-5.4) — Vals AI; checked 2026-12-23; publication not established.
- [qwen4-max · model settings](https://www.vals.ai/models/alibaba_qwen4-max) — Vals AI; checked 2026-12-23; publication not established.
- [glm-5.4 · task results in the model FAQ](https://artificialanalysis.ai/models/glm-5-4) — Artificial Analysis; checked 2026-12-23; publication not established.
- [qwen4-max · task results in the model FAQ](https://artificialanalysis.ai/models/qwen4-max) — Artificial Analysis; checked 2026-12-23; publication not established.
- [qwen4-35b-a3b · task results in the model FAQ](https://artificialanalysis.ai/models/qwen4-35b-a3b) — Artificial Analysis; checked 2026-12-23; publication not established.
- [Mobile information card from a group chat](https://www.woshipm.com/ai/6498783.html) — 沃垠AI; checked 2026-12-23; publication 2026-11-24.
- [Testing an interactive trade dashboard](https://m.leiphone.com/category/yanxishe/Xv7G7T9Xyq2i2IXh.html) — 雷峰网 / 李娜; checked 2026-12-23; publication 2026-12-01.
- [Qwen4-Max API trials on a source dump and invoice](https://news.sulat.com/2026/12/19/workbuddy-qwen4-max/) — Sulat / JP Caparas; checked 2026-12-23; publication 2026-12-19.
- [Qwen4-35B-A3B local trials with three seeds](https://ooo.run/post/qwen4-vs-muse-glimmer-1-5-rtx-5090.html) — O's World; checked 2026-12-23; publication 2026-12-20.
- [Kimi K3.2 Flash release, access and reported evaluations](https://www.kimi.ai/blog/kimi-k3-2-flash) — Moonshot AI; checked 2026-12-23; publication 2026-12-22.
- [Kimi K3.2 Flash capabilities and API access requirements](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) — Moonshot AI; checked 2026-12-23; publication not established.
- [Kimi API pricing and current availability](https://platform.kimi.ai/docs/pricing/chat) — Moonshot AI; checked 2026-12-23; publication not established.
- [Transcript of the Moonshot evaluation table and settings](https://news.flowsynt.com/kimi-k3-2-flash-moonshot-2026-12-22/) — FlowSynt; checked 2026-12-23; publication 2026-12-22.
- [Three.js scenes and a recording-to-web test in Kimi Code](https://www.ifanr.com/1703628) — 爱范儿; checked 2026-12-23; publication 2026-12-22.
- [Kimi K3.2 Flash at Max · task results](https://artificialanalysis.ai/models/kimi-k3-2-flash) — Artificial Analysis; checked 2026-12-23; publication not established.
- [WebDev Arena · Frontend, December 21](https://arena.ai/leaderboard/code/webdev/frontend) — Arena; checked 2026-12-23; publication 2026-12-21.
- [WebDev Arena · Reference-Based Design, December 21](https://arena.ai/leaderboard/code/webdev/reference-based-design) — Arena; checked 2026-12-23; publication 2026-12-21.
