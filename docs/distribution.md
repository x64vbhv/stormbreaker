# Distribution readiness

Prepared 28 Dec 2026. Nothing here is posted or submitted yet; each step
needs a maintainer go-ahead.

## skills.sh

No submission form exists. A skill appears on skills.sh when people install
it with the CLI from a public GitHub repo, and climbs by install count.

Readiness check against the published format rules:

| Rule | State |
|---|---|
| Public GitHub repo, `SKILL.md` at root | yes |
| Frontmatter `name`, lowercase/hyphens, max 64 chars, matches repo name | `stormbreaker`, passes |
| Frontmatter `description`, what and when, max 1024 chars | 237 chars, passes |
| Open-source license stated | MIT in `LICENSE` and frontmatter |
| README says how to install and use | yes, Quick start first |
| Install command | `npx skills add x64vbhv/stormbreaker` |

First real install registers the listing. Optional badge once listed:
`[![skills.sh](https://skills.sh/b/x64vbhv/stormbreaker)](https://skills.sh/x64vbhv/stormbreaker)`

Known gap: `SKILL.md` is about 715 lines, above the roughly 500-line
guideline for progressive disclosure. The dated lesson sections are the
bulk. Splitting them into `references/` is the next structural step; the
routing table and stages stay in the main file.

## Awesome-list targets

Ready-to-paste entry, one line, no inflated claims:

> Stormbreaker - Anti-obfuscation agent skill: recover real logic from
> protected code you own by execution, coverage, and differential proof,
> with measured benchmarks and stated limits. Authorized artifacts only.

| Target | Why it fits | Submission route |
|---|---|---|
| Sagargupta16/awesome-skills | CI-checked agent skills list, Security category, no minimum stars, own-skill submissions welcome | one form or one table row; needs SKILL.md frontmatter, license, recent push, README install steps, all satisfied |
| Prat011/awesome-llm-skills | LLM/agent skills for Claude Code, Codex, Gemini CLI | quick contribution steps in its README |
| m-fyi/awesome-skills | curated agent skills across agents | contribution guide in its README |
| reacher-z/Awesome-REA | reverse-engineering tools, cases, papers; source-reviewed | resource suggestion issue template |
| alexgaoth/awesome-reverse-engineered | index of open-source RE-built tools, nightly refresh | contributing section in its README |
| brunnojob/revscope | RE field guide catalog, authorized-use framing matches | issue or pull request per its CONTRIBUTING |

Order: awesome-skills first (rules already satisfied), Awesome-REA second
(audience match), the rest after first installs land.

## Launch post drafts

Short post (X / Threads):

> Protection tools now blind AI reverse-engineering agents with decoys,
> honey source maps, and token tar pits.
>
> Stormbreaker is the counter-skill: execute first, measure coverage,
> slice from sinks, prove the reconstruction with differential tests.
>
> Measured, not claimed: 1200/1200 held-out with the skill vs 491/1200
> without. Limits published too.
>
> npx skills add x64vbhv/stormbreaker
> Authorized artifacts only.

Long post (LinkedIn / blog):

> Agents reading protected code top to bottom burn their budget on decoys
> that never run, trust planted names, and reconstruct logic that was
> never real. That is now a product category: anti-LLM shields for shipped
> artifacts.
>
> Stormbreaker is an open-source agent skill built as the counter-method.
> It executes before reading, uses coverage as a witness for what actually
> decides, slices backwards from sinks, treats decoders as oracles, and
> ships a reconstruction only with differential proof and a negative
> control.
>
> Every number in the repo is measured on samples we own, with the limit
> stated next to it: JsDeObsBench hardest configs 720/720 on both,
> AgentRE-Bench full method 1.0000/1.0 on public samples (scorer-tuned,
> not blind), with-vs-without held-out grading 1200/1200 against 491/1200.
> Failures are published in BENCHMARKS.md, including what it cannot do:
> server-relocated logic is absent from the client, and full VM lifting is
> priced, not promised.
>
> Install: npx skills add x64vbhv/stormbreaker
> Authorized artifacts only: your own builds, scoped engagements, CTFs.

Show HN style title, if used later:

> Show HN: Stormbreaker, an agent skill that recovers logic from protected
> code by execution and differential proof

## Claims discipline for launch

- Say measured, name the sample class, state the limit in the same breath.
- Never claim a leaderboard score we did not earn on an official evaluator.
- Authorized-use framing in every post; no cloning or bypass language.
- No personal name in listing copy; the project stands on evidence.
