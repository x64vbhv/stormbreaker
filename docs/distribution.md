# Distribution readiness

Prepared 28 Dec 2026, re-verified same day. Nothing here is posted or
submitted yet; each step needs a maintainer go-ahead. Launch post drafts
are kept internal and are not in this repository.

## skills.sh

No submission form exists. A skill appears on skills.sh when people install
it with the CLI from a public GitHub repo, and climbs by install count.
First real install registers the listing; the badge is only meaningful
after that.

Readiness check against the published format rules, verified locally:

| Rule | State |
|---|---|
| Public GitHub repo, `SKILL.md` at root | yes |
| Frontmatter `name`, lowercase/hyphens, max 64 chars, matches repo name | `stormbreaker`, passes |
| Frontmatter `description`, what and when, max 1024 chars | 237 chars, passes |
| Open-source license stated | MIT in `LICENSE` and frontmatter |
| README says how to install and use | yes, Quick start first, anchors verified |
| Install command | `npx skills add x64vbhv/stormbreaker` |
| Plugin manifests | `.claude-plugin/plugin.json` and `marketplace.json` valid JSON |
| Personal names in public files | none found by grep; handle only in install paths |

Known gap: `SKILL.md` is 952 lines, above the roughly 500-line guideline
for progressive disclosure. The dated lesson sections are the bulk.
Splitting them into `references/` is the next structural step before a
traction push; the routing table and stages stay in the main file. This
is a guideline, not a listing blocker.

## Awesome-list targets, verified 28 Dec 2026

Ready-to-paste entry, one line, no inflated claims:

> Stormbreaker - Anti-obfuscation agent skill: recover real logic from
> protected code you own by execution, coverage, and differential proof,
> with measured benchmarks and stated limits. Authorized artifacts only.

| Order | Target | Fit verdict | Submission route |
|---|---|---|---|
| 1 | Sagargupta16/awesome-skills | Strong. CI-checked list, Security category, no minimum stars, own-skill submissions welcome; every stated rule already satisfied (frontmatter, license, recent push, README install steps) | one form or one table row, disclose affiliation |
| 2 | reacher-z/Awesome-REA | Strong audience match. Source-reviewed RE resources, cases and papers; entries need evidence, a measured case beats a bare link | resource suggestion issue template |
| 3 | brunnojob/revscope | Good. RE field guide catalog, authorized-use framing matches, small curated set | issue or pull request per its CONTRIBUTING, with task, platform, license, authoritative links |
| 4 | m-fyi/awesome-skills | Plausible. Curated agent skills across agents, contribution route is generic GitHub guidance, no stated quality gate found | pull request per its README |
| 5 | Prat011/awesome-llm-skills | Weak now. Mostly in-repo skill folders, external entries exist, activity appears stale in search results | quick contribution steps in its README, after first installs |
| skip | alexgaoth/awesome-reverse-engineered | Scope mismatch. Its rule is projects that exist because someone reverse engineered a closed product; a counter-skill does not meet that scope and submitting risks a rejection on record | do not submit unless scope changes |

Order: awesome-skills first (rules already satisfied), Awesome-REA second
(audience match, evidence-led entry), revscope third, the rest after
first installs land.

## Distribution moves worth copying from REA and BLA

Extracted from the public record of the two projects that created this
category, adapted to a counter-skill with an authorized-use frame:

1. **One-command install is the product.** REA spread as a dependency:
   `npx` setup plus `npx skills add`, not a methodology essay. Keep the
   install command above the fold everywhere; every post ends with it.
2. **Name the enemy category, not a vendor.** BLA positioned against
   AI reverse-engineering agents as a class and rode REA's launch wave.
   Stormbreaker positions against anti-LLM shields as a class; the
   counter-position is the hook, benchmark evidence is the proof.
3. **Showcase cases beat feature lists.** REA's showcase library and the
   Awesome-REA case index drive discovery. Publish measured cases with
   limits stated, one per protector family, each reproducible on an own
   sample.
4. **Before/after numbers in the first screen.** BLA led with runtime
   exactness counts; REA led with recovered-feature cases. Lead with
   with-vs-without held-out grading and the mutant control, not with
   the primitive count.
5. **Be listed where agents search.** skills.sh installs, awesome lists,
   and plugin marketplaces are machine-readable discovery. A skill that
   agents can find and install in one command compounds; a README alone
   does not.
6. **Honest limits as differentiation.** Both ecosystems are full of
   inflated claims. Publishing failures, paper ceilings labeled as
   paper, and authorized-use framing is the trust signal that survives
   source review on curated lists.
7. **Release cadence over launch spike.** Frequent measured updates
   (new protector, new benchmark row, chart refreshed) keep the repo
   in the recently-pushed window that list CI checks require.

## Claims discipline for launch

- Say measured, name the sample class, state the limit in the same breath.
- Never claim a leaderboard score we did not earn on an official evaluator.
- Authorized-use framing in every post; no cloning or bypass language.
- No personal name in listing copy; the project stands on evidence.
- Nothing is posted or submitted without a maintainer go-ahead.
