# AI API free tiers — verified snapshot

Snapshot, not policy. Re-read the re-check URL before quoting any row; tiers in
this market are retired or converted to paid within months, and the row below
may describe a state that no longer exists. Verified 2026-12.

## Standing free tier — no payment method

| Provider | What the official page says | Re-check |
|---|---|---|
| Google Gemini (AI Studio) | Free usage tier tied to an active project; spend-based limits marked N/A for Free; per-model RPM/TPM/RPD shown in AI Studio, not on the docs page | ai.google.dev/gemini-api/docs/rate-limits |
| Groq | Free plan at $0; large models ~30 RPM / 1K RPD / 8K TPM / 200K TPD; 8B models ~14.4K RPD | console.groq.com/docs/rate-limits · console.groq.com/settings/billing/plans |
| OpenRouter | `:free` model variants: 20 RPM, 50 RPD; 1,000 RPD after ≥$10 credits purchased once; free router `openrouter/free` | openrouter.ai/docs/api_reference/limits |
| Cohere | Trial key free on signup: 20 req/min, 1,000 API calls/month | docs.cohere.com/docs/rate-limits |
| Cloudflare Workers AI | 10,000 Neurons/day on Workers Free; $0.011 per 1K Neurons beyond that; some frontier models need a paid plan | developers.cloudflare.com/workers-ai/platform/pricing |
| SambaNova Cloud | Free tier applies when no payment method is linked; RPD limits plus TPD (TPD is free-tier only) | docs.sambanova.ai/docs/en/models/rate-limits |
| Alibaba Model Studio (Qwen) | Per-model new-user quota (typically 1M tokens), 90-day validity, Singapore region only; "Free Quota Only" switch prevents overage | alibabacloud.com/help/en/model-studio/new-free-quota |
| NVIDIA build.nvidia.com | "Free inference with leading models" via developer API key; credit allowance is capped and raised on request through the forum | build.nvidia.com · forums.developer.nvidia.com |

## Trial credits or promo — not a standing free tier

| Provider | What the official page says | Re-check |
|---|---|---|
| Cerebras | $5 free credits, expire 30 days after grant, requires a verified payment method; FAQ answers "Is there a permanently free tier?" with **No** | inference-docs.cerebras.ai/support/rate-limits |
| OVHcloud AI Endpoints | Free sandbox for testing models; $200 Public Cloud trial credit for a first project | ovhcloud.com/en/public-cloud/ai-endpoints/ |
| Azure / AWS Bedrock / Vertex AI | Welcome credits only; no recurring free inference | respective pricing pages |

## Claims that are false or retired

| Provider | What the official page says | Re-check |
|---|---|---|
| OpenAI API | No free API tier; the free ChatGPT plan is a different product | platform.openai.com/docs/pricing |
| Anthropic Claude API | No free tier; console requires credits | docs.anthropic.com |
| Mistral | Free mode covers the Vibe/Studio apps only — API calls with a free key fail with HTTP 402 until prepaid credits are enabled | docs.mistral.ai/deployment/laplateforme/tier/ |
| Hugging Face Inference Providers | Free users get **no** monthly credits; PRO ($2/mo) gets $2 | huggingface.co/docs/inference-providers/pricing |
| GitHub Models | Fully retired; playground, catalog and inference API withdrawn | docs.github.com/en/github-models |
| Together AI | No free trial: the "$5" is a minimum credit purchase, not a grant | support.together.ai ("Does Together AI offer a free trial?") |
| Fireworks | Prepaid credits only; no standing free tier | fireworks.ai/pricing |

## Grey market — describe, never link

- **Key generators**: impossible by construction. Keys are minted in the
  provider console; anything a generator returns is fabricated or stolen.
- **Leaked key dumps** (GitHub, Pastebin, Telegram): real keys, wrong owner,
  revoked fast, and using one is unauthorized access — OpenAI's terms forbid
  sharing account credentials at all.
- **Free proxy relays**: log the prompts, degrade silently, unverifiable
  provenance.
- **Reverse-engineering libraries** (e.g. gpt4free): no keys involved; they
  scrape provider endpoints, which breaks the providers' terms and fails often.
- **Extortion pattern**: "install the extension / verify your card to receive
  your free key" — phishing or an unwanted subscription.
