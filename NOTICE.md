# Notice — provenance and licenses

This repository is a **snapshot of one Hermes Agent profile's `skills/` directory**, published as a
backup and as a browsable library. It is not a product and it does not relicense anything.

## Where the content comes from

| Group | Origin |
|---|---|
| Profile-authored skills | Written or heavily edited in this Hermes profile (for example `persian-academic-report-writing`, `persian-seminar-deck`, `lan-messenger`-style tooling notes, `ruflo`, `ecc-engineering`) |
| Upstream open-source bundles | Vendored from third-party projects, e.g. **Ruflo** (`ruvnet/ruflo`, MIT), the **ECC** engineering system (`affaan-m/ECC`, MIT) |
| Agent-vendor skills | e.g. Anthropic's document skills (`docx`, `pdf`, `pptx`, `xlsx`) — see `LICENSE.txt` next to those skills |
| Community / hub skills | Installed from the Hermes skills catalog and community sources; each keeps its own author and license |

## Licensing

- Every skill keeps the `author`, `license` and `source` fields it shipped with in its own `SKILL.md`
  frontmatter. Where a skill has no declared license, treat it as "all rights reserved by its author".
- The packaging added by this repository — `install.sh`, `install.ps1`, `tools/build_index.py`,
  `tools/sync.sh`, `tools/sync.ps1`, `README.md`, `index.json` — is MIT licensed.
- If you reuse a skill from here, check that skill's own frontmatter or `LICENSE` file first.
  Nothing in this repository grant you rights that the original author did not grant.

## Privacy

Before publishing, this snapshot was scanned for credentials (GitHub tokens, AWS keys, private keys,
generic API-key patterns). Only placeholder values such as `ghp_xx...xxxx` in documentation examples
were found. Personal paths (`C:\Users\...`) appear inside skill notes because these are personal notes;
they are not secrets but they are not portable either — the install scripts rewrite nothing, so adjust
paths if you clone this to another machine.

## Taking it down

If you are an upstream author and want a skill removed from this mirror, open an issue on the
repository and it will be dropped in the next sync.
