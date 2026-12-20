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

Before publishing, the snapshot was scanned for credentials (GitHub tokens, AWS keys,
private keys, generic API-key patterns); only placeholder values were found. Personal
identifiers (Windows user name, e-mail, student ids, chat ids, account handle in skill
text) were removed and replaced with placeholders such as `<user>`, `<username>`,
`<email>`, `<student-id>`. Machine-specific paths use the same placeholders; adjust them
if you clone this to another machine.
