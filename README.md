<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img alt="Stormbreaker: Execute. Slice. Prove. Recover real logic from protected code without reading the decoys" src="assets/hero-dark.svg" width="100%">
</picture>

**The anti-obfuscation agent skill.** Protection tools blind AI
reverse-engineering agents with decoy functions, honey source maps, giant
identifiers, token-budget tar pits, and prompt bait. Stormbreaker executes
first, measures coverage, slices backwards from sinks, treats decoders as
oracles, and proves every reconstruction with differential tests.

[![GitHub stars](https://img.shields.io/github/stars/x64vbhv/stormbreaker?style=for-the-badge&color=1f6feb)](https://github.com/x64vbhv/stormbreaker/stargazers)
[![License](https://img.shields.io/github/license/x64vbhv/stormbreaker?style=for-the-badge&color=8957e5)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/x64vbhv/stormbreaker?style=for-the-badge&color=238636)](https://github.com/x64vbhv/stormbreaker/commits/main)

[Quick Start](#quick-start) · [Demo](#demo) · [Showcases](#showcases) · [Benchmarks](#benchmarks) · [How It Works](#how-it-works) · [Evidence and Limits](#evidence-and-limits) · [FAQ](#faq)

```bash
npx skills add x64vbhv/stormbreaker
```

</div>

> [!WARNING]
> **Authorized use only.** Artifacts you own or are authorized to test: your
> own builds, scoped engagements, CTF and crackme challenges, open-source
> artifacts, malware in an isolated sandbox. Not for cloning products,
> bypassing licensing, or extracting other people's secrets.

| Without Stormbreaker | With Stormbreaker |
|---|---|
| Agent reads top to bottom, burns budget on decoys that never run, trusts planted names and comments, reconstructs logic that was never real. | Pre-pass strips bait before reading. Coverage shows what decides. Slicing discards the rest. Reconstruction ships only with differential proof and a negative control. |

<img alt="Features: coverage witness, sink slicing, decoder oracles, VM pricing, differential proof, fail-closed" src="assets/features.svg" width="100%">

## Quick start

```bash
npx skills add x64vbhv/stormbreaker
```

Then prompt your agent:

```text
Use the stormbreaker skill on this artifact I own. Recover the pricing logic,
prove the reconstruction with differential tests, and report what you could
not recover and why.
```

<details>
<summary><strong>Manual install for every agent</strong></summary>

Clone and run the installer. It installs into the agent skills directories
that already exist on your machine (Muse, Codex, Cursor, OpenCode, agents)
and creates none you do not use:

```bash
git clone https://github.com/x64vbhv/stormbreaker /tmp/stormbreaker
cd /tmp/stormbreaker && ./install.sh
```

`./install.sh --all` creates and installs into every common agent directory
instead. Re-running is safe; it overwrites the skill copy.

Project-local instead of global: copy the whole skill folder contents
(`SKILL.md`, `skill.yaml`, `references/`, `scripts/`) into your repo at
`.claude/skills/stormbreaker/` or `.agents/skills/stormbreaker/`. Copying
`SKILL.md` alone leaves the reference catalogs behind.

</details>

## Demo

<img alt="Terminal demonstration: install Stormbreaker, recover pricing logic, prove 1200 of 1200 held-out with a mutant control" src="assets/terminal-demo.svg" width="100%">

*Animated summary of the measured A/B run below. Numbers are from that run,
not a live recording.*

## Showcases

Named cases from brutal testing on our own samples, differential-graded:

| Case | What the protector did | Result |
|---|---|---|
| **WASM balloon** | 552 B to 6.88 MB, 253 exports, 12,024-char names | Exact recovery, aliases grouped by behavior signature |
| **Coverage poisoning** | 64/64 decoy outputs under instrumentation, self-consistent checksums | Multi-profile differential exposed it |
| **Debug-protection hang** | javascript-obfuscator maximum never exits, coverage never flushes | Inspector-protocol coverage closed it in 610 ms |
| **PyArmor snapshot** | Best static hiding tested, zero leaks | Runtime snapshot constants 17/18, differential 300/300 |
| **Checksum synthesis** | Linear checksum hidden behind encoding | Exact from about 3.3k oracle queries, 2000/2000 |
| **Blind analyst** | Fresh protected sample, analyst never saw the original | Exact, held-out 6000/6000, boundary 4096/4096 |

## In the box

| | |
|---|---|
| **15 mechanism primitives** | Every protection tool maps to one of fifteen primitives, each with a counter and a stop condition. |
| **17 format playbooks** | JS/TS/Electron, WASM, Python, Android/DEX, iOS, Java/Kotlin, .NET, Go/Rust, Flutter/React Native, native, model files, SQLite, firmware, packaged apps, captures, archives. |
| **158 cataloged tools and skills** | Defensive shields, opposing RE skills, web and native protectors, each verified or labeled claim. See `references/`. |
| **86 papers absorbed** | Classic deobfuscation plus LLM-era evidence, each turned into a decision rule. |
| **Measured benchmarks** | Differential grading and negative controls on every run. Paper ceilings labeled, never claimed. |

## Use it when

| Situation | Stormbreaker move |
|---|---|
| Your own shipped artifact reads as decoys | Coverage witness, sink slice, differential proof |
| A protector hangs or poisons analysis | Inspector coverage, in-process route, profile diffing |
| Constants are encoded or sealed | Decoder oracle, constant folding, checksum synthesis |
| A VM hides the logic | Oracle pricing first, trace-free lifting branch, I/O equivalence |
| Names lie | Behavior signature vectors, never name plausibility |

## Works with

Any agent that reads `SKILL.md`. One install command, no runtime dependency.

| Agent | Route |
|---|---|
| Muse, Codex, Cursor, OpenCode | `npx skills add x64vbhv/stormbreaker` or `./install.sh` |
| skills.sh compatible agents | `npx skills add x64vbhv/stormbreaker` |
| Anything else | Copy `SKILL.md`, `skill.yaml`, `references/`, `scripts/` into its skills directory |

## Evidence: with vs without

Fresh own sample, pricing plus checksum, javascript-obfuscator high:
1,806 B to 28,136 B, one line. Two independent agent attempts, same model,
neither saw the original or grader. Held-out grading on 1,200 cases.

![Protected code in, proven logic out: 491/1200 without skill, 1200/1200 with Stormbreaker](assets/before-after.png)

<details>
<summary><strong>Terminal evidence cards</strong></summary>

![Without Stormbreaker: 491/1200, strings guessed wrong, no self-proof](assets/evidence-without.png)

![With Stormbreaker: 1200/1200, all exact via decoder oracle, self-proof 32930/32930](assets/evidence-with.png)

</details>

| Measure | Without skill | With Stormbreaker |
|---|---|---|
| Held-out grade | 491/1200 = 40.92% | **1200/1200 = 100%** |
| String keys and errors | guessed wrong | all exact via decoder oracle |
| Self-proof | none | 32,930/32,930 vs protected |
| Elapsed | 38 s, stuck, stopped early | 182 s |

What the agent actually faces, first 500 bytes of the protected artifact:

```js
const _0x1d36fd=_0x1752;(function(_0x391566,_0x5d7311){const _0x3298d4=_0x1752,
_0x1096f5=_0x391566();while(!![]){try{const _0x54b29b=parseInt(_0x3298d4(0x11c,
'aHsC'))/(-0x8b*-0x20+-0xda0+-0x3bf*0x1)+parseInt(_0x3298d4(0xc8,'5&BE'))/...
// 28,136 bytes, one line, RC4 strings, control-flow flattening, dead code
```

What Stormbreaker recovered, graded 1200/1200 held-out:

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
> Honest caveat: the naive attempt was faster. The skill won on completeness
> and proof, not speed, and skill-read overhead outweighs text saving on one
> small artifact. One-constant mutant grades 960/1200, so the grader can fail.

## Benchmarks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/benchmark-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/benchmark-light.svg">
  <img alt="Benchmark standing: blind analyst 6000/6000, AgentRE-Bench main 1.0000, with-skill A/B 1200/1200, JsDeObs official exe 59/60, js-confuser simplified 303/303, without-skill 491/1200" src="assets/benchmark-dark.svg" width="100%">
</picture>

*Measured 28 Dec 2026, differential-graded with negative controls. Green:
public benchmark and blind runs. Blue: own-sample brutal tests. Paper
ceilings are in the table, not plotted as scores. Full list with limits:
[BENCHMARKS.md](BENCHMARKS.md).*

| Benchmark | Result | Limit |
|---|---|---|
| JsDeObsBench hardest, official evaluator | exe 59/60, syntax 60/60, shuffled control 0/60 | 60 programs, no leaderboard claim |
| Blind analyst, fresh protected sample | exact, held-out 6000/6000, boundary 4096/4096 | own sample, hand-built protection |
| AgentRE-Bench full method | 1.0000/1.0 main, bonus 0.1417 | public samples, scorer-tuned, not blind |
| Real-time fresh sample, 4 protectors | 237/237 per artifact | own sample, not blind |
| State machine adversarial grid | 1482/1482 | own sample |
| VM variants + fake dispatcher | 557/557, fake rejected 0/18 vs 18/18 | own sample, readable handlers |
| Java ProGuard / Go garble / .NET IL | 400/400 each | own samples, constants leak plaintext |

Paper ceilings, labeled paper: Tigress virtualized 78.8 percent, SRE-Bench
full solve 31.5 percent for the strongest frontier agent.

## How it works

<img alt="Pipeline: pre-pass, behavior map, coverage, sink slice, decoder oracle, reconstruct, differential proof" src="assets/architecture.svg" width="100%">

Built from a public catalog of about 45 agent skills, 44 web tools, 69
native/mobile tools, and 86 research papers, organized by **15 mechanism
primitives** with a counter each: renaming, string encoding, control-flow
flattening, MBA arithmetic, decoys, virtualization, packing, bytecode,
anti-debug, integrity seals, polymorphism, anti-LLM budget layers, RASP,
server relocation, watermarking.

<details>
<summary><strong>The counter-method in detail</strong></summary>

1. **Scope first.** Authorization, baseline behavior, the exact question.
2. **Pre-pass.** Strip prompt bait, quarantine names, cap identifier length.
3. **Behavior map.** Black-box probing before reading protected text.
4. **Coverage witness.** What actually runs decides; decoys do not.
5. **Sink-backward slice.** Keep only what feeds an observable output.
6. **Decoder oracle.** Exact constants from execution, never from guessing.
7. **Reconstruct.** Rename by evidence, behavior signatures over names.
8. **Differential proof.** Held-out grid, negative control, fail-closed.

</details>

## Evidence and limits

| Evidence | Result | Limit |
|---|---|---|
| BLA bankrupt JS/Python/WASM | exact recovery | own samples |
| Native stripped, UPX double packed | 300/300 adversarial | own sample |
| Fresh random-constant suite | 300/300, negative control failed 15/60 | template contamination stated |
| Custom bytecode VM | constants in 5 oracle queries, I/O equivalence | full lifting priced, not done |
| js-confuser maximum | inner captured, AST pipeline simplified 101,830 B to 7,095 B, strings 20/20, differential 303/303 | own samples, coverage-prune grid-bound, encoded table can remain |
| PyArmor audit + monitoring | constants 26/26, functions 11/11, 500/500 | RFT/BCC modes trial-blocked |
| Non-linear checksum SMT | quadratic 2000/2000, rolling hash 5000/5000 | wrong template unsolved at budget |

Honest ceilings: server-relocated logic is not in the client; full VM lifting
and white-box crypto are routinely uneconomic; no claim without differential
tests; modeled numbers are labeled modeled.

## Why this exists

1. **Decoys eat the budget.** Problem: agents read what never runs. Fix:
   coverage witness and sink-backward slicing.
2. **Names lie.** Problem: planted identifiers steer summarization. Fix:
   behavior fingerprints, rename by evidence.
3. **Instrumentation gets poisoned.** Problem: analyst-aware artifacts serve
   decoys under coverage. Fix: multi-profile differential, 3+ profiles.
4. **Restoration breaks semantics.** Problem: deobfuscation by default
   degrades working analysis. Fix: AST pipeline with execution gate and
   rollback, direct analysis first.
5. **False done claims.** Problem: protectors optimize for models claiming
   success. Fix: fail-closed gating, held-out differential tests.

## FAQ

<details>
<summary><strong>Is this a deobfuscator tool?</strong></summary>

No, it is a skill: the counter-method, the order to apply it, reference
catalogs, and scripts. The agent runs the tools.

</details>

<details>
<summary><strong>Does it beat virtualization?</strong></summary>

It prices it. Oracle-first recovery and I/O equivalence usually answer the
real question; full lifting is last resort with handler coverage reported.

</details>

<details>
<summary><strong>Why publish failures?</strong></summary>

A counter-skill hiding failures is marketing. Open failures are listed in
[BENCHMARKS.md](BENCHMARKS.md).

</details>

## Repository layout

- `SKILL.md` the skill playbook
- `BENCHMARKS.md` every measured result with limits
- `references/` research catalogs
- `scripts/` coverage summarizer and checks
- `assets/` hero, logo, demo, diagram, evidence, benchmark chart
- `install.sh` installer for existing agent directories, `--all` for every agent

## Contributing

New mechanisms, measured counter-results on your own samples, failure reports
with reproduction. Claims need deterministic grading and a negative control.
See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

Authorized analysis only. See [SECURITY.md](SECURITY.md).

## Status

Active development. Commits and edits; no versioned releases until stable.

## License

MIT. See [LICENSE](LICENSE).

<div align="center">

<img alt="Stormbreaker: Execute. Slice. Prove. Authorized artifacts only" src="assets/footer.svg" width="100%">

</div>
