![Stormbreaker](assets/hero.png)

# Stormbreaker

### Execute. Slice. Prove. Recover real logic from protected code without reading the decoys.

An anti-obfuscation agent skill. Protection tools now blind AI
reverse-engineering agents with decoy functions, honey source maps, giant
identifiers, token-budget tar pits, and prompt bait. Stormbreaker executes
first, measures coverage, slices backwards from sinks, treats decoders as
oracles, and tests reconstructions with differential tests.

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2200&pause=900&color=38BDF8&center=true&vCenter=true&width=640&height=30&lines=Execute+first.+Read+what+ran.;Slice+backwards+from+the+sink.;Prove+it+with+differential+tests." alt="Execute first. Read what ran. Slice backwards from the sink. Prove it with differential tests." />

<a href="https://github.com/x64vbhv/stormbreaker/stargazers"><img src="https://custom-icon-badges.demolab.com/github/stars/x64vbhv/stormbreaker?style=for-the-badge&logo=star&logoColor=white&color=2563EB&labelColor=0D1117" alt="GitHub stars" /></a>
<a href="https://github.com/x64vbhv/stormbreaker/blob/main/LICENSE"><img src="https://custom-icon-badges.demolab.com/github/license/x64vbhv/stormbreaker?style=for-the-badge&logo=law&logoColor=white&color=8B5CF6&labelColor=0D1117" alt="License" /></a>
<a href="https://github.com/x64vbhv/stormbreaker/commits/main"><img src="https://custom-icon-badges.demolab.com/github/last-commit/x64vbhv/stormbreaker?style=for-the-badge&logo=git-commit&logoColor=white&color=059669&labelColor=0D1117" alt="Last commit" /></a>
<a href="https://github.com/x64vbhv/stormbreaker/forks"><img src="https://custom-icon-badges.demolab.com/github/forks/x64vbhv/stormbreaker?style=for-the-badge&logo=repo-forked&logoColor=white&color=D97706&labelColor=0D1117" alt="GitHub forks" /></a>

<img src="https://skillicons.dev/icons?i=js,ts,py,wasm,java,kotlin,go,rust,cs,cpp&theme=dark&perline=10" alt="Formats covered: JavaScript, TypeScript, Python, WebAssembly, Java, Kotlin, Go, Rust, C#, C++" height="42" />

**[Quick Start](#quick-start)** &nbsp;·&nbsp; **[Showcases](#showcases)** &nbsp;·&nbsp; **[Benchmarks](#benchmarks)** &nbsp;·&nbsp; **[How It Works](#how-it-works)** &nbsp;·&nbsp; **[Evidence and Limits](#evidence-and-limits)** &nbsp;·&nbsp; **[FAQ](#faq)**

</div>

> [!TIP]
> **Find Stormbreaker useful?** Please consider [giving it a star](https://github.com/x64vbhv/stormbreaker) ⭐ — stars are how other agent builders find this project.

<div align="center">

<a href="https://github.com/x64vbhv/stormbreaker"><img src="https://img.shields.io/badge/Star_this_repo-on_GitHub-2563EB?style=for-the-badge&logo=github&logoColor=white&labelColor=0D1117" alt="Star Stormbreaker on GitHub" /></a>

</div>

---

> [!WARNING]
> **Authorized use only.** Artifacts you own or are authorized to test: your
> own builds, scoped engagements, CTF and crackme challenges, open-source
> artifacts, malware in an isolated sandbox. Not for cloning products,
> bypassing licensing, or extracting other people's secrets.

| Without a method like this | With Stormbreaker |
|---|---|
| Agent reads top to bottom, burns budget on decoys that never run, trusts planted names and comments, reconstructs logic that was never real. | Pre-pass strips bait before reading. Coverage shows what executes. Slicing discards the rest. The aim is to ship a reconstruction only with differential tests and a negative control, and to label partial recovery as partial. |

## Quick start

```bash
npx skills add x64vbhv/stormbreaker
```

Then prompt your agent:

```text
Use the stormbreaker skill on this artifact I own. Recover the pricing logic,
test the reconstruction with differential tests, and report what you could
not recover and why.
```

<details>
<summary>Manual install</summary>

Clone and run the installer. By default it installs into the skills
directories of agents whose config directory already exists on your
machine (`~/.claude`, `~/.codex`, `~/.cursor`, `~/.config/opencode`,
`~/.agents`). If none of those exist, it falls back to creating
`~/.agents/skills/stormbreaker`. It copies `SKILL.md`, `skill.yaml`,
`references/`, and `scripts/`:

```bash
git clone https://github.com/x64vbhv/stormbreaker /tmp/stormbreaker
cd /tmp/stormbreaker && ./install.sh
```

`./install.sh --all` creates and installs into every one of those agent
directories instead. Re-running copies over same-name files in the skill
copy; it does not delete stale files that are no longer in the repo.

Project-local instead of global: copy the whole skill folder contents
(`SKILL.md`, `skill.yaml`, `references/`, `scripts/`) into your repo at
`.claude/skills/stormbreaker/` or `.agents/skills/stormbreaker/`. Copying
`SKILL.md` alone leaves the reference catalogs behind.

The manual installer route was tested in a clean-HOME simulation. The
`npx skills` route follows the published skills.sh format rules and was
not executed in that simulation. See [BENCHMARKS.md](BENCHMARKS.md).

</details>

## Showcases

Named cases from testing on our own samples. These are individual case
results, not success rates. Attempt counts and token or cost data were not
reported for these rows, so do not read them as comparative benchmarks.

| Case | What the protector did | Result, with limit |
|---|---|---|
| **WASM balloon** | 552 B to 6.88 MB, 253 exports, 12,024-char names | Exact on the graded cases for that own sample, aliases grouped by behavior signature |
| **Coverage poisoning** | 64/64 decoy outputs under instrumentation, self-consistent checksums | Multi-profile differential exposed it in that own sample |
| **Debug-protection hang** | javascript-obfuscator maximum never exits, coverage never flushes | Inspector-protocol coverage closed that case in 610 ms |
| **PyArmor snapshot** | Strongest static hiding in that own-sample set, no plaintext leaks found in that test | Runtime snapshot constants 17/18, differential 300/300 on that sample |
| **Checksum synthesis** | Linear checksum hidden behind encoding | Exact on 2000/2000 graded cases for that sample, from about 3.3k oracle queries. Non-linear checksums are not solved by this route |

## In the box

Counts below were checked against the files in this repo. Catalog rows
overlap between files and some rows bundle several tools, so there is no
honest summed total of distinct tools and skills.

| | |
|---|---|
| **15 mechanism primitives** | Mechanisms encountered so far are grouped into fifteen primitives in `SKILL.md`, each with a counter. A new mechanism may not fit the current grouping. |
| **11 main format playbooks, plus format notes** | Main playbooks: JS/TS/Electron, WASM, Python, Android, iOS, Java/Kotlin, .NET, Go/Rust, Flutter/React Native, native, model and database files. Additional format notes cover DEX, SQLite, firmware, packaged apps, captures, and archives. Some notes overlap the main playbooks, so they are not counted as separate playbooks. |
| **Reference catalogs in `references/`** | 34 agent-skill catalog entries (some entries are collections), 46 web protection rows plus 6 counter-tool rows, and 69 native/mobile rows, counted by heading or table row. Inclusion in a catalog is not independent verification of every claim in the entry. See the verification labels in each file. |
| **72 cataloged papers** | 38 classic and 34 LLM-era paper entries, counted by heading in `references/research-papers-classic.md` and `references/research-papers-llm-era.md`. Selected findings were turned into decision rules. Paper-reported results were not independently reproduced unless a result below says so. |
| **Measured case results** | Differential grading and negative controls on the graded runs reported here, with limits next to the numbers. Paper-reported numbers are labeled as paper-reported and are not Stormbreaker scores. |

The catalogs are a dated snapshot from 28 Dec 2026. New shields ship
often and the catalog will lag them. Treat catalog entries as leads to
verify, not as a complete or current census.

## Use it when

| Situation | Stormbreaker move |
|---|---|
| Your own shipped artifact reads as decoys | Coverage witness, sink slice, differential tests |
| A protector hangs or poisons analysis | Inspector coverage, in-process route, profile diffing |
| Constants are encoded or sealed | Decoder oracle, constant folding, checksum synthesis where the checksum is linear |
| A VM hides the logic | Oracle pricing first, trace-free lifting branch, I/O equivalence, with lifting cost stated |
| Names lie | Behavior signature vectors, never name plausibility |

## Works with

Agents that read the `SKILL.md` skill format. The skill text itself has
no runtime dependency, but analyzing an artifact may still need local
runtimes and tools for that artifact format.

| Agent | Route |
|---|---|
| Muse, Codex, Cursor, OpenCode | Install command at the top, or `./install.sh` |
| skills.sh compatible agents | Install command at the top |
| Anything else | Copy `SKILL.md`, `skill.yaml`, `references/`, `scripts/` into its skills directory |

## Evidence: with vs without, single attempt each, unequal time

Fresh own sample, pricing plus checksum, javascript-obfuscator high:
1,806 B to 28,136 B, one line. One agent attempt without the skill and
one with it, same model, neither saw the original or grader. These were
agent-attempt proxies, not OpenCode runs (OpenCode was not installed for
this comparison). Held-out grading used 1,200 cases. The valid and
invalid split of those 1,200 cases was not reported for this run.

This is an illustration from a single attempt per condition, not a
controlled benchmark. The without-skill attempt got stuck and was stopped
early at 38 s. The with-skill attempt ran 182 s. Time budgets were not
equal, there were no repeat attempts, and no token or cost data was
recorded. Do not read the gap as an effect size or as a general success
rate.

![Protected code in, recovered logic out, single attempt each with unequal time: 491/1200 without skill in 38 seconds stopped early, 1200/1200 with Stormbreaker in 182 seconds, no token or cost data](assets/before-after.png)

![Without Stormbreaker, single attempt stopped early at 38 seconds: 491/1200, strings guessed wrong, no self-proof](assets/evidence-without.png)

![With Stormbreaker, single attempt in 182 seconds: 1200/1200 on that held-out set, strings exact via decoder oracle, self-proof 32930/32930](assets/evidence-with.png)

| Measure | Without skill, 1 attempt | With Stormbreaker, 1 attempt |
|---|---|---|
| Held-out grade | 491/1200 = 40.92% | 1200/1200 = 100% on that set |
| String keys and errors | guessed wrong | all exact via decoder oracle in that attempt |
| Self-proof | none | 32,930/32,930 vs protected |
| Elapsed | 38 s, stuck, stopped early | 182 s |
| Token and cost data | not recorded | not recorded |

What the agent actually faces, first 500 bytes of the protected artifact:

```js
const _0x1d36fd=_0x1752;(function(_0x391566,_0x5d7311){const _0x3298d4=_0x1752,
_0x1096f5=_0x391566();while(!![]){try{const _0x54b29b=parseInt(_0x3298d4(0x11c,
'aHsC'))/(-0x8b*-0x20+-0xda0+-0x3bf*0x1)+parseInt(_0x3298d4(0xc8,'5&BE'))/...
// 28,136 bytes, one line, RC4 strings, control-flow flattening, dead code
```

What the with-skill attempt recovered, graded 1200/1200 on that held-out
set in that single attempt:

```js
const BASE = { starter: 41.37, growth: 118.73, scale: 347.19 };
const REGION = { us: 1.27, eu: 1.14, in: 0.83, apac: 0.96 };
const COUPON = { NONE: 0, LAUNCH13: 0.13, LOYAL8: 0.08, PARTNER27: 0.27 };
const TAX_FACTOR = 1.176;
const DISCOUNT_CAP = 0.41;

function quote(input) {
  const { tier, seats, months, region, coupon } = input ?? {};
  if (!has(BASE, tier)) throw new Error('bad tier');
  // ... validation for seats, months, region, coupon
  const seatDiscount = seats >= 100 ? 0.18 : seats >= 25 ? 0.11 : seats >= 10 ? 0.05 : 0;
  const monthDiscount = months >= 24 ? 0.16 : months >= 12 ? 0.09 : months >= 6 ? 0.04 : 0;
  const discountRate = Math.round(Math.min(DISCOUNT_CAP,
    seatDiscount + monthDiscount + COUPON[coupon]) * 100) / 100;
  const total = Math.round(BASE[tier] * seats * months * REGION[region]
    * (1 - discountRate) * TAX_FACTOR * 100) / 100;
  const checksum = (Math.round(total * 100) * 31 + seats * 17 + months * 101 + 57) % 997;
  return { total, discountRate, checksum };
}
```

> [!NOTE]
> Honest caveat: the naive attempt was faster because it stopped early.
> The skill attempt was more complete on this sample and carried a
> self-proof, at higher elapsed time. One-constant mutant grades
> 960/1200 on the same set, so the grader can fail. A controlled version
> would need repeat attempts, equal time and token budgets, and a
> reported valid and invalid split.

## Benchmarks

<img alt="Benchmarks best first failing last with limits: blind valid 647 of 647 invalid 5353 of 5353 separate, VMProtect demo valid 300 of 300 invalid 58 of 58 boundary 80 of 80 demo build, CREBench key fresh 72 of 72 IV 3 of 18, AgentRE bonus 0.2000, BLA head-to-head valid 150 of 300 vs vanilla 75 of 300 boundary 38 of 53 vs 51 of 53 one attempt per arm, enumeration retest 300 of 300 boundary 53 of 53 same sample not blind, Themida DexGuard not run" src="assets/benchmark.png" width="100%">

*Every number carries its limit in the chart. The table below is the
controlling summary. Full method and limits are in
[BENCHMARKS.md](BENCHMARKS.md).*

Results were measured 28 Dec 2026. Unless a row says otherwise, attempt counts and token or cost data were not reported, so rows are case results, not rates.

| Run | Result | Limit, read with the result |
|---|---|---|
| JsDeObsBench hardest configs, official test cases | Syntax and execution 117/117 in both configs, shuffled control 0/117, CodeBLEU about 0.499-0.500 | Unofficial subset, not a leaderboard score. Earlier generic gate retired for stdin crash-matching. Execution passes; exact author names do not recover. |
| AgentRE-Bench full method, unofficial run | 1.0000/1.0 main, bonus 0.2000 (was 0.1417) | Public samples, scorer-tuned, not blind, legacy scorer. Not a leaderboard score. Scorer tuning and public-data contamination risk apply. |
| Real-time fresh sample, 4 protectors | 237/237 per artifact | Own sample, not blind |
| State machine adversarial grid | 1482/1482 | Own sample |
| VM variants + fake dispatcher | 557/557, fake rejected 0/18 vs 18/18 | Own sample, readable handlers |
| JsDeObsBench official evaluator, small sample | Syntax 60/60, execution 59/60, shuffled control execution 0/60 | Unofficial small sample, not a leaderboard score. Proves the evaluator gate can fail on shuffled pairings; does not prove general deobfuscation quality. |
| Harder own VM | 3003/3003, mutant 332/3003 | Own sample only. VMProtect official demo run: valid 300/300, invalid 58/58, boundary 80/80, mutant differs; demo build, behavior equivalence only. Themida/DexGuard untested. |
| Server-relocated logic | Fresh full-domain probing in-domain 298/300, extrapolation 400/400, secret coupons 0/100 ceiling | Own sample. Ceiling measured: server secrets do not leak to client. |
| PyArmor monitoring | Constants 26/26, differential 500/500 | Own sample, trial license limits apply. |
| Non-linear checksum | Rolling hash held-out 5000/5000 | Own sample, valid-only reporting. |
| js-confuser simplification | 101,830B to 7,095B, 303/303, mutant 0/303 | Own sample. One encoded-table line remains. |
| Blind fresh sample, parameter-blind | Held-out 397/400, extrapolation 100/100 | Own sample, parameter-blind not structure-blind, no scorer feedback. |
| Head-to-head, 5 attempts per arm, one unseen benign sample | Vanilla, Stormbreaker, and competitor-proxy all 144/144 valid, 10/10 invalid, 35/35 boundary, 6/6 extrapolation per attempt | Sample too easy to separate arms. Stormbreaker attempts self-reported about 2-4 minutes vs about 1 minute vanilla, so it lost on time with no accuracy gain here. Token and cost data unavailable. Competitor arm used a local anti-BLA skill as proxy, not rea-anti-evasion itself. No superiority claim. |
| BLA head-to-head, bla-agents bankrupt own sample, 1 attempt/arm | Stormbreaker valid 150/300, invalid 17/18, boundary 38/53, extrapolation 25/100; vanilla valid 75/300, invalid 16/18, boundary 51/53, extrapolation 25/100 | Coupon-heavy grid, no token/cost, no superiority claim. Enumeration-fix retest arm (same sample, fresh context): valid 300/300, invalid 18/18, boundary 53/53, extrapolation 100/100, mutant 4/300; 1 attempt, sample now known to method, not a blind score |
| CREBench static subset, post-hoc retest | L1 family 15/24, Speck 0/6, shuffled 4/24; fresh key extraction 72/72, IV 3/18 | L1 post-hoc same subset; key fresh algorithm-blind 8 algorithms, IV partial. Unofficial, no leaderboard comparison. |
| Blind analyst, fresh protected sample | Valid cases 647/647. Invalid cases 5353/5353, stated separately because invalid cases are 89.22% of that held-out set. Boundary sweep 4096/4096 | Own sample, hand-built protection, analyst never saw the original or grader, analyst from the same model family. Do not headline the combined total without the valid and invalid split. |

Paper-reported numbers, not Stormbreaker scores and not comparable to
the rows above because the tasks and setups differ: a Tigress
virtualization result of 78.8 percent and an SRE-Bench full-solve result
of 31.5 percent for the strongest frontier agent in that paper. Neither
benchmark was run here.

## How it works

```mermaid
flowchart LR
  A[Pre-pass sanitize] --> B[Behavior map]
  B --> C[Coverage witness]
  C --> D[Sink-backward slice]
  D --> E[Decoder oracle]
  E --> F[Reconstruct]
  F --> G[Differential tests]
  classDef strip fill:#1f6feb,color:#fff,stroke:#1f6feb
  classDef witness fill:#8957e5,color:#fff,stroke:#8957e5
  classDef prove fill:#238636,color:#fff,stroke:#238636
  class A,B strip
  class C,D,E witness
  class F,G prove
```

Built from catalogs dated 28 Dec 2026: 34 agent-skill catalog entries
(some are collections), 46 web protection rows plus 6 counter-tool rows,
69 native/mobile rows, and 72 cataloged papers (38 classic, 34 LLM-era),
counted by heading or table row in `references/`. Rows overlap between
catalogs and some bundle several tools, so no summed distinct total is
claimed. The method is organized by **15 mechanism primitives** with a
counter each: renaming, string encoding, control-flow flattening, MBA
arithmetic, decoys, virtualization, packing, bytecode, anti-debug,
integrity seals, polymorphism, anti-LLM budget layers, RASP, server
relocation, watermarking. That grouping covers mechanisms encountered so
far. It is not a claim that every future protection tool fits it.

## Evidence and limits

| Evidence | Result | Limit |
|---|---|---|
| BLA-protected JS/Python/WASM samples | Exact on the graded cases for those samples | Own samples |
| Native stripped, UPX double packed | 126/126 subset cases | Own sample; subset, not the full 300-case grid used for unpacked variants |
| Fresh random-constant suite | 300/300, negative control failed 15/60 | Template contamination stated |
| Custom bytecode VM | Constants in 5 oracle queries, I/O equivalence on tested cases | Full lifting priced, not done |
| js-confuser maximum | Logic by probing, checksum partial | Inner readability not recovered in that test |

Honest ceilings: server-relocated logic is not in the client, so protocol
analysis is the ceiling there. Full VM lifting and white-box crypto are
often uneconomic. Recovery claims should be downgraded when differential
tests cannot run. Modeled numbers are labeled modeled, and measured
numbers keep their sample and attempt limits next to them.

Claim-by-claim status is tracked in [docs/CLAIMS.md](docs/CLAIMS.md).
Known comparable skills and tools are tracked in
[docs/COMPETITORS.md](docs/COMPETITORS.md).

## Format coverage

<div align="center">

<img alt="JavaScript, TypeScript, Python, Java, Kotlin, .NET, Go, Rust, Swift, and Android" src="https://skillicons.dev/icons?i=js,ts,py,java,kotlin,dotnet,go,rust,swift,android&theme=dark">

</div>

Main playbooks: JS/TS and Electron, WASM, Python, Android, iOS,
Java/Kotlin, .NET, Go/Rust, Flutter and React Native, native binaries,
model and database files. Additional format notes: DEX, SQLite, firmware,
packaged apps, captures, archives. Coverage means a playbook or note
exists. It does not mean every protector for that format has been tested.

## Why this exists

1. **Decoys eat the budget.** Problem: agents read what never runs. Move:
   coverage witness and sink-backward slicing.
2. **Names lie.** Problem: planted identifiers steer summarization. Move:
   behavior fingerprints, rename by evidence.
3. **Instrumentation gets poisoned.** Problem: analyst-aware artifacts
   serve decoys under coverage. Move: multi-profile differential, 3 or
   more profiles where profiles disagree.
4. **Restoration breaks semantics.** Problem: deobfuscation by default can
   degrade working analysis. Move: direct analysis first, AST pipeline
   with execution gate and rollback where restoration is used.
5. **False done claims.** Problem: protectors and prompts can push models
   toward claiming success. Move: fail-closed gating and held-out
   differential tests before a recovery claim.

## FAQ

**Is this a deobfuscator tool?** No, it is a skill: the counter-method, the
order to apply it, reference catalogs, and scripts. The agent runs the
tools. Results depend on the agent, the artifact, and the budget.

**Does it beat virtualization?** No guarantee is claimed. It prices the
work first. Oracle-first recovery and I/O equivalence often answer the
real question on tested samples. Full lifting is a last resort, with
handler and branch coverage reported when it is attempted.

**Is 1200/1200 vs 491/1200 a controlled benchmark?** No. It is one attempt
per condition on one own sample, with unequal elapsed time (182 s vs
38 s stopped early), agent-attempt proxies rather than OpenCode runs, and
no token or cost data. See the evidence section above.

**Are the JsDeObsBench and AgentRE-Bench numbers leaderboard scores?**
No. The JsDeObsBench run used a custom AST gate and did not run the
official evaluator. The AgentRE-Bench run used public samples, was
scorer-tuned, was not blind, and used a legacy scorer. Both carry
public-data contamination risk.

**What does the blind analyst result mean?** On that own sample, valid
cases graded 647/647 and invalid cases graded 5353/5353, with invalid
cases making up 89.22% of the held-out set. The boundary sweep graded
4096/4096. The combined total should not be quoted without that split.

**Is the catalog complete?** No. It is a dated snapshot with overlaps and
bundled rows. Counts in this README state how they were counted.

**Why publish failures?** A counter-skill hiding failures is marketing.
Open failures are listed in [BENCHMARKS.md](BENCHMARKS.md).

## Repository layout

- `SKILL.md` the skill playbook
- `BENCHMARKS.md` measured results with method and limits
- `references/` research catalogs, field notes, and benchmark history
- `evals/` evaluation harness and fixtures
- `scripts/` coverage summarizer and checks
- `assets/` logo, evidence screenshots, and benchmark graphic
- `install.sh` installer for existing agent directories, `--all` for
  every listed agent directory
- `docs/CLAIMS.md` claim-by-claim status
- `docs/COMPETITORS.md` comparable skills and tools

## Contributing

New mechanisms, measured counter-results on your own samples, and failure
reports with reproduction are welcome. Evidence standards, including raw
logs, negative controls, valid and invalid splits, and equal budgets for
comparative claims, are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

Authorized analysis only. See [SECURITY.md](SECURITY.md).

## Status

Active development. No versioned releases until a stable release is
declared. Benchmark results are tied to their measurement date and commit
in [BENCHMARKS.md](BENCHMARKS.md), not to a release version.

## License

MIT. See [LICENSE](LICENSE).

<img alt="" src="assets/divider.svg" width="100%">

<div align="center">

<img alt="Stormbreaker lightning bolt logo" src="assets/logo.svg" width="96">

**Execute. Slice. Test.** Authorized artifacts only.

</div>
