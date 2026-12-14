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
filter remains unknown for that length.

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
- Claude Haiku 5.5 uses $0.10 / $0.50 through 100K input and $0.50 / $2.50 above
  100K, through its 1M context. Other catalog Claude models use standard rates
  across 1M. [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- DeepSeek V4.1 Flash shows the peak reference $0.30 / $1.20, with off-peak
  $0.15 / $0.60 in the same cell. Peak hours are Mon–Fri 01:00–04:00 and
  06:00–10:00 UTC, excluding Chinese public holidays.
  [Official tariff](https://api-docs.deepseek.com/quick_start/pricing/).
- Gemini 4 Argon's standard $2 / $10 input/output reference runs through
  2026-11-30; the provider announces $4 / $20 from December 1. The offer expires
  in the display data and is never automatically renewed. Its legacy budget price
  is unknown: explicit price caps do not consume this display-only temporary quote.
  The shared input/thinking/output context budget is 1,048,576 tokens.
  [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing).
- Gemini 3.8 Flash's $0.75 / $3.75 standard tariff ends on 2026-12-31; the offer
  expiration is recorded separately from the normal metadata freshness window.
  [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing).
- Gemini 4 Carbon has a $2 / $10 introductory standard input/output reference
  through 2026-11-30; the provider announces $4 / $20 from December 1. Like Argon,
  its temporary display reference has an expiry and is not a legacy budget quote.
  Gemini 4 Hydrogen has a standard $1.50 / $7.50 quote with no published promotional
  deadline, recorded for
  explicit budget constraints and display; reasoning output and tool fees still
  affect total cost. [Google pricing](https://aistudio.google.com/docs/pricing).
- Gemini 4 Neon standard paid API input/output is $3 / $15 per million tokens.
  Output includes thinking tokens. Implicit cache hits, Batch, Flex and Priority
  have separate rates. [Google pricing](https://aistudio.google.com/docs/pricing#gemini-4-neon).
- Claude Fable 5.2 standard input/output is $8 / $40 per million tokens across
  its 1M context. Optional Fast mode is $16 / $80 and is not the standard quote.
  [Official model pricing](https://platform.claude.com/docs/en/models/fable-5-2/overview).
- Kimi K3.1 Pro standard uncached input/output is $2 / $10 per million tokens,
  checked on 2026-10-27. Cache-hit input is listed at $0.20; cache-write policy and
  tool fees are separate. Unlike Argon's expiring offer, this standard quote is
  recorded in both its legacy budget field and display reference, so explicit
  price constraints can use it. Display fields still do not affect ranking.
  Highspeed is a separate $4 / $20 service and is not the catalog's standard Pro
  candidate. [Official Kimi pricing](https://platform.kimi.ai/docs/pricing/chat).
- Xiaomi references use the overseas USD tariff. Domestic RMB rates are distinct,
  and API balances are separate from Token Plan quota.
  [MiMo pricing](https://mimo.mi.com/docs/en-US/price/pay-as-you-go).
- Open weights have provider-dependent hosted prices and local infrastructure
  costs. Qwen3.8-27B has no single verified standard hosted USD quote in this
  snapshot, so its column says unknown instead of $0.

GPT-6.3 Astra was checked on 2026-12-14. Neon and both GPT-6.2 models were checked on 2026-11-20. Carbon, Hydrogen
and Fable 5.2 were checked on 2026-11-13, Kimi K3.1 Pro on 2026-10-27, and
Argon on 2026-10-14. Other observations retain their own check
dates, including 2026-10-08. A new model does not renew older catalog prices. Cached tokens, batch/fast/priority service, audio/image billing,
server tools, extra reasoning/output volume, regional rates and consumer app
subscriptions can change the bill. A unit price is not an estimate of total task
cost or proof of subscription access. Verify the chosen endpoint before spending.
