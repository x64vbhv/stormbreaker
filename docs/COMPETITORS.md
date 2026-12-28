# Competitor analysis

Access date for all web sources: 2026-12-28. Sources are primary project
pages where available, otherwise the listing page that search returned.
URLs are copied verbatim from search results. No competitor code or text
was copied, and nothing was installed or run. Stars and activity are
stated only where a fetched page showed them, with the source named.
Where a field could not be verified from a primary page, it says
unverified instead of guessing.

Stormbreaker baseline for comparison, at HEAD `2d4db37`: a prompt skill,
`SKILL.md` 744 lines, plus `references/` catalogs, two scripts
(`scripts/coverage-summary.py`, `scripts/check-frontmatter.py`),
`install.sh`, README, BENCHMARKS, and plugin metadata. MIT license.
No versioned release, no measured installs, no public traction figure
verified in this audit. The audit branch (unmerged at writing) cuts the
core skill to 449 lines with on-demand references and adds an eval
harness; comparisons below use the audited HEAD baseline unless stated. Verification standard is differential grading
with negative controls on own samples. Reproducibility artifacts are
reports under `maintainer testing notes (not in this repo)/`, which are not
shipped in the repo, so a stranger cannot rerun the headline numbers
from the repo alone. That gap matters in every comparison below.

## Named competitors

### deobf (deobf-all dispatcher)

- What it is: agent skill collection. A dispatcher skill triages target
  type and protection family, then loads only relevant sub-skills from
  a 26 sub-skill inventory, with a stated goal of at most 5 read_skill
  calls per invocation. Sub-skills are aggregated from other collections,
  including hack-skills and xbsReverseSkill, per the installer listing.
  It is routing and playbooks, not a deobfuscation engine.
- URL: https://www.skills.sh/zeij-drive/deobf/deobf-all
- License: MIT per a secondary repository listing. Unverified from a
  primary page in this audit.
- Install route: `npx skills add zeij-drive/deobf --skill deobf-all`,
  or the repo installer for the full set.
- Context cost: dispatcher-first design is explicitly context-budgeted.
  Exact SKILL.md size was not measurable from the fetched listing page,
  which was truncated. The design cost is dispatcher plus 1 to 5
  sub-skills, which is structurally cheaper than loading one 744-line
  file plus references, if the sub-skills themselves are lean. That
  condition is unverified.
- Verification standard: workflow includes a verification step per
  secondary summaries. No measured differential grading, benchmark
  numbers, or negative controls were found on the fetched pages.
- Reproducibility artifacts: none found. No test corpus, grader, or
  published results located.
- Stars and activity: 16 stars per a secondary listing with a snapshot
  dated 2026-12-25. Low traction. Maintenance activity unverified from
  a primary page.

Assessment: deobf beats Stormbreaker on context architecture. A
dispatcher that loads 1 to 5 narrow skills is the correct shape for
this problem, and Stormbreaker currently loads a 744-line monolith
whose own docs admit it exceeds the roughly 500-line progressive
disclosure guideline. Stormbreaker beats deobf on measured evidence
and proof discipline, and on provenance: aggregated sub-skills with
overlapping origins create license and quality risk that a single
authored skill avoids. Neither has traction.

### decode-codex (deobfuscate-javascript skill)

- What it is: agent skill plus executable scripts, focused on restoring
  minified, obfuscated, packed, or bundled JavaScript into readable or
  typed TS/TSX, with a specific profile for restoring a desktop app
  bundle. Three stages: mechanical deobfuscation with Babel passes,
  rename and polish, then typed rewrite with acceptance review. Ships
  scripts with sibling tests and per-technique fixtures, a manifest and
  symbol ledger state machine, and a quality gate script.
- URL: https://skillsadd.com/jimliu/decode-codex/deobfuscate-javascript
- License: no license found, per a secondary review page. Unverified
  from a primary page. Treat as all rights reserved until proven
  otherwise.
- Install route: `npx skills add jimliu/decode-codex --skill deobfuscate-javascript`.
  The repo is archived, per the listing page fetched 2026-12-28.
- Context cost: SKILL.md is 35,346 B per the listing page, comparable
  to Stormbreaker skill-read cost measured at 35,860 B in the A/B
  report. Stage detail lives in separate files loaded on demand, which
  is better structure than a monolith at the same headline size.
- Verification standard: acceptance review against a quality bar,
  quality-gate script, manifest completion audit, per-script tests and
  fixtures. This is restoration quality gating, not differential
  behavior grading against the original artifact.
- Reproducibility artifacts: fixtures per technique and script tests
  are named in the skill. No public benchmark score found.
- Stars and activity: 115 stars, archived status, 5 installs at the
  September 2026 snapshot, per the listing page. Archived means no
  maintenance. That is a decisive weakness despite strong engineering.

Assessment: decode-codex is objectively better engineered as a
restoration pipeline: executable scripts, tests, fixtures, resumable
state, and a quality gate, where Stormbreaker is mostly prose that
directs an agent to improvise commands. Its scope is narrower and
partly tied to one app bundle, its license is unclear, and it is
archived. Stormbreaker is broader, licensed MIT, and behavior-graded,
but a user restoring bundled JS today gets more working machinery
from decode-codex than from Stormbreaker prose.

### xbsReverseSkill

- What it is: agent skill repository for web and JavaScript reverse
  engineering, three modules: AST deobfuscation, pure algorithm and
  protocol reversal, and browser environment patching. The AST module
  ships Babel transform scripts for dispatcher inlining, control-flow
  unflattening, literal inlining, and identifier renaming. Focused on
  web signing and challenge logic, which is a different center of
  gravity from authorized artifact auditing.
- URL: https://www.skillsclub.club/en/skill/2117/xbsreverseskill
- License: MIT per the listing page. Unverified from a primary page.
- Install route: clone and copy module folders into Codex or Claude
  skill directories, per listing summaries. One listing marks Agent
  Skills spec conformance as unconfirmed.
- Context cost: three narrow modules loaded separately is structurally
  lean. Exact SKILL.md sizes were not measurable from fetched pages.
- Verification standard: no test cases, effectiveness evaluation, or
  grading standard found on fetched pages. One summary states this
  absence explicitly.
- Reproducibility artifacts: transform scripts exist. No benchmark,
  grader, or published results found.
- Stars and activity: 392 stars and 79 forks on the listing page
  fetched 2026-12-28, last commit 2026-07-21 per the same page.
  Real traction, stale by about five months.

Assessment: xbsReverseSkill beats Stormbreaker on traction and on
focused, script-backed JS AST work for its niche. It loses on scope,
verification, authorization framing, and freshness. Its protocol and
environment-patching focus also sits closer to defeating site
protections than to auditing artifacts the user owns, which is a
different product with different risk.

### webcrack

- What it is: deterministic executable tool, not a skill. TypeScript
  CLI and library that deobfuscates obfuscator.io output, unminifies,
  transpiles, and unpacks webpack and browserify bundles. Online
  playground and documentation site. This is the engine Stormbreaker
  routes to for JS, and the engine behind its JsDeObsBench subset run.
- URL: https://github.com/j4k0xb/webcrack
- License: MIT, verified on the primary repository page.
- Install route: `npm install -g webcrack@latest` for CLI,
  `npm install webcrack@latest` for API. Requires Node.js 22 or 24
  due to isolated-vm.
- Context cost: zero skill context. An agent runs one command and
  reads bounded output. This is categorically cheaper than any
  prompt skill for the JS deobfuscation step.
- Verification standard: scope-aware transforms, auto-detection, test
  suite with CI badge, 41 releases. It does not grade behavior
  equivalence for the user; that gate remains the caller's job, which
  is exactly the role Stormbreaker claims.
- Reproducibility artifacts: versioned releases, changelog through
  tags, test suite, playground for trying samples without install.
- Stars and activity: 3,118 stars, 371 forks, 599 commits, not
  archived, on the primary page crawled 2026-12-28.

Assessment: webcrack is objectively better than Stormbreaker at the
thing it does, because it does it deterministically, in seconds,
without model tokens, with tests and releases. Stormbreaker does not
compete with webcrack; it depends on it. Any Stormbreaker claim that
implies JS deobfuscation capability without naming webcrack-class
engines as the mechanism is misleading. The honest relationship is
orchestration and proof around engines like this.

### deobfuscate-js

- What it is: no distinct current product was verified under this
  exact name. Search returned three different things: the
  deobfuscate-javascript skill in decode-codex, covered above; an old
  npm package named deobfuscate at version 0.0.0, published about
  13 years ago, targeting minified code readability; and executable
  JS deobfuscators with similar names, covered below as synchrony and
  kuizuo/js-deobfuscator.
- URL: https://npm.io/package/deobfuscate for the old npm package.
  No primary page for a current deobfuscate-js competitor was found.
- License, install route, verification, reproducibility, activity:
  unverified for any current product under this name. The old npm
  package is effectively abandoned on the evidence fetched.

Assessment: do not list deobfuscate-js as a competitor. The name is
ambiguous and no current rival was verified. If a specific project
was intended, it needs a URL before it can be compared.

### rea-anti-evasion

- What it is: agent skill, the closest direct competitor. It explicitly
  counters BLA, AREA, ANTI-REA, anti-rea-forge, and DeRea. Four-phase
  pipeline: preflight sanitization with a shipped sanitizer script,
  dynamic witness correlation, targeted deobfuscation, behavioral
  verification. Ten reference playbooks loaded by protection layer,
  covering JS AST, honey traps, Electron, WASM, native VM and OLLVM,
  anti-debug and anti-Frida, SQLite and model traps, mobile, CDP, and
  Python packaging.
- URL: https://github.com/smartworldarafath/REA_Skill/blob/main/skills/rea-core/rea-anti-evasion/SKILL.md
- License: unverified from the fetched primary SKILL.md page.
- Install route: skills CLI install of the rea-anti-evasion skill
  from its repository, per secondary listing. The skill assumes REA
  MCP tools in several steps, so full use depends on that stack.
- Context cost: main SKILL.md rendered to about 136 lines on the
  fetched page, with depth in 10 reference files loaded on demand.
  Total cost with references was not measurable, but the main-file
  discipline is visibly better than a 744-line monolith.
- Verification standard: behavioral and equivalence verification is
  required before accepting a reconstruction, stated as identical
  outputs, exit codes, and side effects on positive and negative
  inputs. That is the same standard Stormbreaker claims. No measured
  differential numbers, benchmark results, or negative controls were
  found on the fetched primary page.
- Reproducibility artifacts: a shipped preflight sanitizer script and
  reference playbooks. No test corpus, grader, or published results
  found.
- Stars and activity: repository-level figures conflict across
  secondary listings, and the repository makes inflated collection
  claims, 21 skills in one place and 549 in another, per search
  results. No star count is stated here because none was verified
  from a primary page in this audit.

Assessment: rea-anti-evasion got there first on the exact positioning
Stormbreaker claims, with better context structure and a shipped
sanitizer script. Stormbreaker currently beats it on published
measured evidence, failure reporting, and authorization framing, and
loses to it on structure, prior art, and dependence-free routing.
Calling Stormbreaker the anti-obfuscation agent skill while this
exists is the single most damaging wording error in the repo.

## Stronger current rivals found

### REA (Reverse Engineer Anything)

- What it is: MCP server plus CLI plus routing skill for reverse
  engineering shipped artifacts across native, JVM, managed,
  Electron and JS, packaged, firmware, and browser targets, with
  retained evidence and evidence IDs. Not an anti-obfuscation skill
  as such; it is the platform the shield ecosystem and rea-anti-evasion
  both revolve around, and the strongest distribution rival for any
  RE-adjacent skill.
- URL: https://skillhub.build/morluto/rea/reverse-engineer-anything/
- License: MIT per secondary sources. Unverified from a primary page
  in this audit.
- Install route: `npx rea-agents setup` for the MCP server and skill,
  or skills CLI for instructions only. Native analysis needs an
  existing Ghidra, IDA, or Kuna install, which it does not provide.
- Context cost: routing skill with summary-first evidence paging and
  a stated result budget. The skill itself is large and changes
  frequently; one listing notes a 3,788-word change since a summarized
  revision. Cost is managed by paging evidence, not by a small skill.
- Verification standard: findings separated as observed, inferred, or
  unknown, tied to evidence IDs, static analysis never presented as
  observed execution. Strong epistemic discipline, comparable to
  Stormbreaker proof framing and backed by retained artifacts.
- Reproducibility artifacts: versioned npm releases, retained
  evidence bundles, setup and doctor diagnostics. Far beyond a
  prompt skill.
- Stars and activity: 511,888 repository stars and 27,400 total
  skills.sh downloads on the listing page fetched 2026-12-28, last
  skill change 2026-12-27. Traction is not comparable; it is orders
  of magnitude ahead.

Assessment: REA is objectively better on distribution, tooling,
evidence retention, format breadth, and release machinery.
Stormbreaker cannot win a breadth or traction comparison and should
not try. Its only defensible wedge against REA is narrow: measured
counter-method against anti-LLM shields with differential proof,
which REA does not publish. Even that wedge is contested by
rea-anti-evasion.

### synchrony

- What it is: deterministic executable JS cleaner and deobfuscator,
  primarily for javascript-obfuscator output, with hosted web version
  and API reference. Published to npm as deobfuscator.
- URL: https://github.com/relative/synchrony
- License: GPL-3.0, verified on the primary repository page.
- Install route: `npm install --global deobfuscator`, or use the
  hosted version.
- Context cost: zero skill context. One command, bounded output.
- Verification standard: automatic string decoder, no user
  configuration, transformer errors reported with an issue process.
  No behavior grading for the caller.
- Reproducibility artifacts: 17 releases, API docs, hosted version.
- Stars and activity: 1,273 stars, 153 forks, 142 commits, not
  archived, on the primary page crawled 2026-12-28.

Assessment: same class as webcrack. Deterministic, focused, proven
distribution. GPL-3.0 is a real constraint webcrack MIT does not have.
Stormbreaker adds nothing to this step except routing and the
execution gate, and should say so.

### kuizuo/js-deobfuscator

- What it is: deterministic executable Babel AST deobfuscator with
  CLI, browser playground, and TypeScript API. Decoder discovery,
  string decoding, control-flow recovery, cleanup, protection removal,
  repeated passes. Inspired by webcrack, per its own README.
- URL: https://github.com/kuizuo/js-deobfuscator
- License: MIT, verified on the primary repository page.
- Install route: clone, pnpm install, run the deob CLI, or use the
  playground. No global npm install route was shown on the fetched
  README, which is weaker distribution than webcrack.
- Context cost: zero skill context.
- Verification standard: example directory with input and output pairs
  per sample, test configuration present. No behavior grading for the
  caller.
- Reproducibility artifacts: examples with expected outputs, 7
  releases, playground.
- Stars and activity: 1,199 stars, 270 forks, 166 commits, not
  archived, on the primary page crawled 2026-12-28.

Assessment: another deterministic engine that beats prompt prose at
JS deobfuscation, with example-based reproducibility Stormbreaker
lacks in-repo. Weaker install route than webcrack. Still not a
competitor Stormbreaker can out-claim; it is a dependency class.

## Comparison table

Ratings are qualitative, from the evidence above, accessed 2026-12-28.
Better means objectively stronger on that dimension today.

| Dimension | Stormbreaker | deobf | decode-codex | xbsReverseSkill | rea-anti-evasion | webcrack / synchrony / js-deobfuscator | REA |
|---|---|---|---|---|---|---|---|
| Documentation | Broad README and benchmarks, headline counts wrong, limits present but buried | Dispatcher docs clear, provenance messy | Deep stage docs, narrow scope | Module docs, niche scope | Short main file, 10 references | Focused README, docs site or API docs, playground | Extensive, versioned, evidence model documented |
| Usability | One install command claimed, not yet proven by a real install, agent must improvise most commands | Dispatcher routing, aggregated quality varies | Scripts and state machine, archived, unclear license | Copy folders, spec conformance unconfirmed | Needs REA MCP stack for full pipeline | One command, deterministic output, playgrounds | Setup command, diagnostics, needs external engines for native |
| Context efficiency | Weak: 744-line monolith plus references, about 35.9 KB skill read measured | Strong design: dispatcher plus at most 5 sub-skills | Medium: 35,346 B main file, stages on demand | Strong design: 3 narrow modules | Strong: short main file, references on demand | Best: zero skill context | Managed: large skill, evidence paging with budgets |
| Maintainability | Single authored skill, dated lesson sections accreting, counts already stale | Aggregation drift, overlap, provenance risk | Archived, unmaintained | Stale since 2026-07-21 | Collection claims inflated, freshness unverified | Versioned releases, tests, CI | Frequent releases, large surface, breaking changes reported in catalog |
| Verification | Differential grading and negative controls on own samples, published failures | No measured grading found | Quality gate, script tests, fixtures, no behavior grading | None found | Equivalence required in prose, no published numbers | Transform tests, no caller behavior grading | Observed vs inferred separation, retained evidence |
| Reproducibility | Reports exist but are not shipped in repo, headline numbers not rerunnable by strangers | None found | Fixtures and script tests shipped | Scripts shipped, no results | Sanitizer script shipped, no results | Releases, tests, examples, playgrounds | Versioned packages, retained evidence bundles |
| Traction | None verified | 16 stars, secondary source | 115 stars, archived | 392 stars, stale | Unverified, conflicting claims | 1,199 to 3,118 stars, active | 511,888 stars, 27,400 skill downloads |

## Where competitors are objectively better

1. Deterministic executable tools beat a prompt skill at their step.
   webcrack, synchrony, and kuizuo/js-deobfuscator deobfuscate JS in
   seconds with no model tokens, no variance between runs, tests,
   releases, and playgrounds. Stormbreaker prose cannot match that
   and should position itself as routing plus proof around engines,
   never as the deobfuscation capability itself.
2. Context architecture. deobf, rea-anti-evasion, and xbsReverseSkill
   all load narrow modules on demand. Stormbreaker loads a 744-line
   monolith that its own distribution doc admits exceeds the
   progressive disclosure guideline, in a domain where context budget
   is the attack surface. This is a self-inflicted contradiction.
3. Shipped machinery. decode-codex ships tested scripts, fixtures, a
   manifest state machine, and a quality gate. rea-anti-evasion ships
   a sanitizer script. REA ships an MCP server, CLI, diagnostics, and
   retained evidence. Stormbreaker ships two small scripts and prose
   that tells the agent to improvise the rest.
4. Traction and distribution. REA, webcrack, synchrony,
   js-deobfuscator, and xbsReverseSkill all have verified users.
   Stormbreaker has no verified install, no listing, no release.
   Distribution claims must stay at routes provided until that changes.
5. Focused scope. Each rival above does one thing with a clear user.
   At the audited HEAD Stormbreaker claimed 17 formats and every
   protection family across 15 primitives; the audit branch narrows
   this to 11 main playbooks plus format notes, while measured depth is concentrated in JS,
   Python, WASM, and native own samples. Breadth without depth per
   format reads as catalog inflation, especially with wrong counts.
6. Prior art. rea-anti-evasion already occupies the counter-counter
   positioning with the same pipeline shape. Stormbreaker novelty
   claims in that space are false on arrival.

## Where Stormbreaker is defensibly stronger

1. Published measured evidence with negative controls and failure
   reporting, which deobf, xbsReverseSkill, and rea-anti-evasion do
   not publish. This holds only while limits travel with numbers;
   see `docs/CLAIMS.md`.
2. Authorization framing as a hard gate, which several rivals lack or
   invert.
3. MIT license and single-author provenance, against decode-codex
   unclear license and archived status, synchrony GPL-3.0, and deobf
   aggregation risk.
4. Cross-format mechanism routing in one place, against JS-only
   engines and web-only skills, provided breadth claims are cut to
   measured depth.

## Implications

- Split SKILL.md into a short routing core plus on-demand references,
  matching deobf and rea-anti-evasion structure. Until then, context
  efficiency claims are not credible.
- Ship reproducibility artifacts in the repo: sample generators,
  graders, and result files for headline numbers, or downgrade those
  numbers to internal reports.
- Name engine dependencies, webcrack class first, wherever JS
  deobfuscation results are claimed.
- Run one shared-sample comparison against rea-anti-evasion before
  any differentiation claim. Same artifacts, same grading, both
  results published.
- Do not compete on breadth or traction with REA. Compete on measured
  counter-method and proof discipline, with counts that reproduce.
