---
name: free-tier-verification
description: "Verify 'free API key' and free-tier claims."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Research, Pricing, FreeTier, Verification, APIs]
    category: research
    related_skills: [grounded-citations, blocked-page-recovery]
---

# Free-Tier Verification

When the ask is "find sites that give free API keys and check whether their
claims are true", the work is not discovery — it is verification. Search
surfaces the candidates; only the provider's own pricing and rate-limits pages
settle a claim. Most lists in circulation are months out of date, and a real
slice of "free API key" sites are scams or stolen keys.

## When to Use

- The user asks for "free API keys", free AI APIs, or "which of these still work".
- A vendor's free plan, credit, or quota claim needs a true/false verdict.
- A build depends on a free tier staying free and needs checking before committing.
- Someone offers a key, credential list, or "free proxy", and its legitimacy is
  in question — including requests to use one.

## Hard rule

Two pages per provider, both on the provider's own domain: the **pricing** page
and the **rate-limits** or **billing** doc. Listicles, "free credits" blogs and
aggregator trackers generate candidates only. They lag retirements by months and
routinely mislabel a paid minimum as a giveaway.

## Classify into five buckets

| Bucket | Test on the provider's page | Verdict |
|---|---|---|
| Standing free tier | stated free quota, no payment method required | ✅ |
| Trial credits | fixed credit + expiry + card verification | ⚠️ |
| Promo | "free through <date>", launch offer, hackathon credit | ⚠️ |
| Retired | retirement/deprecation notice in docs or changelog | ❌ |
| Paid-only | price list with no free row at all | ❌ |

"Free" on a pricing page can also mean *free models* — variants priced at $0
per token, sponsored by a host — rather than free account credit. Those are
different claims; say which one the provider actually offers.

## Procedure

1. **Build the candidate list** from search plus aggregators. Keep names and URLs only.
2. **Fetch the pricing page and the limits page.** Pricing pages are usually
   JS-heavy or Cloudflare-fronted; when the extractor refuses, work the
   `blocked-page-recovery` ladder (direct curl with a desktop UA → r.jina.ai →
   archives). Vendor docs on Mintlify/GitBook are plain HTML and curl fine.
3. **Grep, don't read.** Filter for `free|trial|credit|permanently free|no credit
   card|expire|region`. Collapsed FAQ accordions are still in the raw HTML:
   `grep -oE 'permanently free[^<]{0,300}' page.html` usually returns the answer
   verbatim, including a flat "No".
4. **Answer four questions per provider**: card required? expiry? region-limited?
   still offered?
5. **Record only numbers you saw on that page** — RPM/RPD/TPM/TPD, calls per
   month, credit amount plus expiry. Never carry a figure over from a blog.
6. **Write the verdict table**, one row per provider, official URL on every row.

## Deliverable shape

- Lead with the conclusion, not the list. When it applies: "no site gives away a
  working OpenAI key; what exists is official free tiers."
- Three groups: ✅ standing free · ⚠️ trial or promo only · ❌ false or retired.
- Columns: service · real limit · verdict, with the provider page linked.
- A separate section for the grey market: key generators, leaked-key repos,
  "free proxy" relays, reverse-engineering libraries. Describe the category and
  the risk. Never link stolen credentials; naming a public OSS project is fine
  when paired with the ToS/security caveat.
- Close with the practical blockers — card requirement, region/IP restrictions,
  quotas that move without notice — and one short snippet against an
  OpenAI-compatible endpoint.
- Answer in the user's language; keep service names, model IDs and field names
  in English.

## Pitfalls

- **A marketing headline is not a quota.** "$X in free credits" usually means
  "$X minimum purchase"; the funding article or billing doc is where that is
  settled.
- **Trial credits are not a free tier.** Card verification plus an expiry date
  silently breaks anything built on top of it — bucket it ⚠️ however generous
  the credit looks.
- **Retirements hide in docs, not pricing.** A product can be fully shut down
  while its pricing page still ranks and reads normally.
- **Every sweep turns up at least one tier that a dozen blogs still call free.**
  Budget a re-check of each candidate instead of trusting a consensus.
- **Don't probe eligibility with a keyless request.** A 401/403 from an API host
  proves nothing about tiers; only the docs do.
- **Never recommend a leaked key.** Using one is unauthorized access, breaches
  the provider's terms, and it is revoked within hours anyway.

## References

- `references/ai-api-providers.md` — verified snapshot of AI API free tiers,
  with the per-provider re-check URL and the exact wording that decided each row.
