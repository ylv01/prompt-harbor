# Price references

Every Top 3 table shows a price reference, including the question answer, project
PLAN and each complete handoff prompt. Use **USD per million standard text API
input / output tokens**, uncached rates, from the official provider. Include the
applicable input-length tier, source URL and actual price check date. Use the
user's language for labels and notes.

Prices are a reference for choosing among resources. They do not change task
weights, community influence, candidate order, `primary`, switching advice or
resource eligibility. The helper attaches `price_reference` only after selection.
Existing explicit budget caps and `priority: "cost"` still use the separate
`price_usd_per_million` field; display tiers do not expand those established budget
inputs. A long-input display rate can therefore be known while the legacy budget
filter remains unknown for that length. With cost priority, recommend a
primary only when a single candidate has the lowest verified rate on both
sides among equally covered options. Otherwise show the shortlist and
explain the pricing gap or tradeoff.

## Catalog format

An optional model record contains:

```json
"price_reference": {
  "currency": "USD",
  "unit": "per_million_tokens",
  "source_id": "claude-pricing",
  "verified_on": "2026-10-08",
  "tiers": [
    {"max_input_tokens": 100000, "input": 0.10, "output": 0.50},
    {"max_input_tokens": 1000000, "input": 0.50, "output": 2.50}
  ]
}
```

Tiers are contiguous upper bounds: the first applies through 100K input tokens;
the next applies above 100K through 1M. A provided input size selects its matching
tier; an unknown size shows all recorded tiers. Do not assume a token count or
quote the cheapest tier for an entire long request. Missing optional references
fall back to the legacy rate and its model verification date.

Optional `notes: {"en": "...", "zh-CN": "..."}` qualifies time-of-day, regional or
offer differences; `valid_until: "YYYY-MM-DD"` ends a temporary tariff. A reference
older than `metadata_max_age_days`, future-dated, expired or outside its recorded
range is shown as unknown. Empty `tiers` means no verified standard quote, not
free inference. `audit` reports stale priced records without making permanently
missing quotes overdue.

## Public clients ahead of API launch

A model marked `client_only` can participate in interactive recommendations.
Its `price_usd_per_million` is null and the reference has no active tiers.
Any announced rate appears in a dated note and cannot meet a budget cap.
Recheck access and rates before enabling API use.

[Moonshot released Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash)
in its clients. The [API platform](https://platform.kimi.ai/docs/pricing/chat)
still requires contacting sales as of December 23. The announced $0.30 / $1.20
per million tokens is separate from membership usage.

## ChatGPT plan usage

GPT-6.3 Astra has about 3× the included usage of GPT-6.2 Astra on the same
Plus, Pro, or eligible Business plan when using Standard speed in ChatGPT
Work and Codex. Actual task counts depend on workload. Purchased credits
have the same per-token rates for both models at Standard speed. Calls made
using an API key follow API pricing. [Plan usage](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) ·
[Credit rates](https://learn.chatgpt.com/docs/pricing)

## Scope and current distinctions

- Catalog OpenAI models apply 2× input and 1.5× output rates to the full request
  above 272K input tokens. GPT-6.2 Sol is $2 / $10 through 272K and $4 / $15
  above 272K. GPT-6.2 Astra and GPT-6.3 Astra are $8 / $40 through 272K
  and $16 / $60 above 272K. All three display long-input rates through
  the 922K API input limit.
  Legacy budget inputs cover the short tier.
  [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra),
  [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol),
  [GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra),
  [Sol 6.1](https://developers.openai.com/api/docs/models/gpt-6.1-sol),
  [Luna](https://developers.openai.com/api/docs/models/gpt-6-luna).

- For GPT-6.3 Astra, a minute of audio uses about 600 context tokens and
  1,200 billable input tokens after its 2× audio multiplier. [Audio pricing and limits](https://developers.openai.com/api/docs/guides/audio-understanding).
- [Claude Sonnet 5.6](https://platform.claude.com/docs/en/models/sonnet-5-6/overview)
  costs $2 / $10 and [Claude Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview)
  costs $4 / $20 per million standard API tokens across the 1M window.
  Both use adaptive thinking. Total cost depends on tokens consumed.
  [Anthropic's temporary increase in eligible subscription limits](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
  runs from December 21, 2026 through January 3, 2027 and affects plan usage only.
- Claude Haiku 5.5 uses $0.10 / $0.50 through 100K input and $0.50 / $2.50 above
  100K, through its 1M context. Other catalog Claude models use standard rates
  across 1M. [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- DeepSeek V4.1 Flash shows the peak reference $0.30 / $1.20, with off-peak
  $0.15 / $0.60 in the same cell. Peak hours are Mon–Fri 01:00–04:00 and
  06:00–10:00 UTC, excluding Chinese public holidays.
  [Official tariff](https://api-docs.deepseek.com/quick_start/pricing/).
- Google routes Gemini 4 Argon requests to Carbon at Carbon rates starting
  December 15, 2026. The catalog keeps Argon for historical queries only.
  [Google migration notice](https://aistudio.google.com/docs/models/gemini-4-argon).
- Gemini 3.8 Flash's $0.75 / $3.75 standard tariff ends on 2026-12-31; the offer
  expiration is recorded separately from the normal metadata freshness window.
  [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing).
- Gemini 4 Carbon costs $4 / $20 after its introductory offer. Gemini 4
  Hydrogen costs $1.50 / $7.50. Both have standard rates recorded for budget
  constraints and display. [Google pricing](https://aistudio.google.com/docs/pricing).
- Gemini 4 Neon standard paid API input/output is $3 / $15 per million tokens.
  Output includes thinking tokens. Implicit cache hits, Batch, Flex and Priority
  have separate rates. [Google pricing](https://aistudio.google.com/docs/pricing#gemini-4-neon).
- Claude Fable 5.2 standard input/output is $8 / $40 per million tokens across
  its 1M context. Optional Fast mode is $16 / $80 and is not the standard quote.
  [Official model pricing](https://platform.claude.com/docs/en/models/fable-5-2/overview).
- Kimi K3.1 Pro costs $2 / $10 per million tokens with a $0.20 cache-hit input
  rate. The standard Pro rate applies to explicit budget limits. Highspeed has
  its own rates. [Official Kimi pricing](https://platform.kimi.ai/docs/pricing/chat).
- Xiaomi references use the overseas USD tariff. Domestic RMB rates are distinct,
  and API balances are separate from Token Plan quota.
  [MiMo pricing](https://mimo.mi.com/docs/en-US/price/pay-as-you-go).
- Qwen3.8-27B shows the Alibaba Cloud Singapore reference of $0.50 / $3 up to
  the 262,144-token native window. Self-hosting costs depend on the runtime and
  hardware. [Alibaba Cloud Model Studio](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-27b).

Each price cell includes its own verification date. For an actual workload,
account for caching, service tiers, tool use, media and reasoning tokens.
Check subscription access separately from API billing.
