# Stormbreaker

### Execute. Slice. Prove. Recover real logic from protected code without reading the decoys.

**The open-source anti-obfuscation agent skill.** Modern protection tools blind
AI reverse-engineering agents with decoy functions, honey source maps, giant
identifiers, token-budget tar pits, and prompt bait in comments. Stormbreaker
is the counter: it executes first, measures coverage, slices backwards from
sinks, treats decoders as oracles, fingerprints behavior instead of trusting
names, and proves every reconstruction with differential tests.

![License](https://img.shields.io/badge/license-MIT-blue)
![Formats](https://img.shields.io/badge/formats-JS%20%7C%20WASM%20%7C%20Python%20%7C%20Native%20%7C%20Android%20%7C%20.NET-orange)
![Method](https://img.shields.io/badge/method-execution--first-green)
![Evidence](https://img.shields.io/badge/evidence-differential--graded-purple)

Quick Start · How It Works · Evidence and Limits · Format Coverage · FAQ · Contributing

---

> **Authorized use only.** Run Stormbreaker on artifacts you own or are
> authorized to test: your own code, scoped security engagements, CTF and
> crackme challenges, open-source artifacts, and malware analysis in an
> isolated sandbox. Not for cloning other people's products, bypassing
> licensing or entitlement checks, or extracting other people's secrets.

| Without Stormbreaker | With Stormbreaker |
|---|---|
| The agent reads the artifact top to bottom, burns its token budget on decoys that never run, trusts names and comments that were planted to mislead it, and reconstructs plausible logic that was never real. | Deterministic pre-pass strips bait before the model reads anything. Coverage shows which code actually decides. Sink-backward slicing discards the rest. Reconstruction ships only with differential proof and a negative control. |

## Quick start

Stormbreaker is an agent skill: a `SKILL.md` playbook plus reference catalogs
and a coverage summarizer script. Install it into your agent's skills
directory:

```bash
git clone https://github.com/x64vbhv/stormbreaker
cp -r stormbreaker ~/.your-agent/skills/stormbreaker
```

Then prompt your agent:

```text
Use the stormbreaker skill on this artifact I own. Recover the pricing logic,
prove the reconstruction with differential tests, and report what you could
not recover and why.
```

## How it works

Built from a full public catalog, organized by mechanism, not brand:

- about 45 agent skills, defensive and opposing
- 44 web, Electron, WASM and Python protection tools
- 69 native, mobile, Java, .NET and Go tools
- 71 research papers, classic obfuscation theory to LLM-era benchmarks

Everything reduces to **15 mechanism primitives**, each with a counter:
renaming, string encoding, control-flow flattening, MBA arithmetic, decoys,
virtualization, packing, bytecode compilation, anti-debug, integrity seals,
polymorphism, anti-LLM budget layers, RASP, server relocation, watermarking.

The universal counter order:

1. Scope, authorization, baseline behavior, named questions
2. Deterministic pre-pass: strip comments and hidden text, substitute bait
   identifiers, truncate giant names, summarize locally
3. Black-box behavior map over an adversarial input grid
4. Coverage and differential coverage: find code that actually decides
5. Sink-backward slicing: keep what affects outputs, discard the rest
6. Decoder oracles and constant folding, not opaque math by eye
7. Unpack, deflatten, decompile only the surviving slice
8. VM and white-box work last, priced explicitly
9. Reconstruction proven by differential tests with negative controls
10. Feedback loop: every failure recorded, fixed into the skill

## Benchmarks

![Stormbreaker benchmark standing](assets/benchmark-standing.png)

Measured, differential-graded, with negative controls. Paper ceilings are
labeled paper; pre-pass-only scores are labeled pre-pass only.

| Benchmark | Result | Note |
|---|---|---|
| JsDeObsBench hardest configs, AST gate | 240/240 on both configs | sandboxed, official evaluator not run |
| Real-time fresh sample, 4 protectors | 237/237 per artifact | BLA, javascript-obfuscator, js-confuser, PyArmor |
| AgentRE-Bench, deterministic pre-pass only | 0.5728/1.0 | zero model reasoning, gap stated plainly |

## Evidence and limits

Measured on our own samples, differential-graded. Modeled vendor numbers are
labeled modeled, never presented as measured.

| Target | Result | Limit |
|---|---|---|
| JS + BLA bankrupt | exact recovery | own sample |
| Python + BLA | exact recovery | own sample |
| WASM + BLA, 552 B to 6.88 MB, 253 exports | exact, aliases grouped by signature | own sample |
| Native O3 stripped | 300/300 adversarial cases | own sample |
| UPX best LZMA, double packed | exact, one-command unpack | own sample |
| State machine with error paths | 1482/1482 cases | own sample |
| Fresh random-constant suite, BLA bankrupt | 300/300, negative control failed 15/60 | template contamination stated |
| Custom bytecode VM | constants via 5 oracle queries, I/O equivalence | full lifting not done, priced |
| Anti-analysis sample under coverage | 64/64 outputs poisoned decoys | multi-profile differential now mandatory |

Paper-reported ceilings we work against, not our scores: Tigress virtualized
reconstruction 78.8 percent, JsDeObsBench execution pass 62.6 percent average,
SRE-Bench full solve 31.5 percent for the strongest frontier agent.

Honest ceilings:

- Server-relocated logic is not in the client. Protocol analysis is the limit.
- Full VM lifting and white-box crypto are routinely uneconomic. Black-box or
  I/O equivalence is often the correct deliverable, named as such.
- No recovery claim without differential tests. A grader that cannot fail
  proves nothing.

## Format coverage

JS/TS and Electron, WASM, Python, Android, iOS, Java/Kotlin, .NET, Go/Rust,
Flutter and React Native, native binaries, model and database files. Each
format has its own playbook in the skill.

## Repository layout

- `SKILL.md` the skill playbook
- `references/` research catalogs the skill draws on
- `scripts/` coverage summarizer

## FAQ

**Is this a deobfuscator tool?** No. It is a skill that teaches an agent the
counter-method and the order to apply it in, with reference catalogs and one
coverage script. The agent runs the tools.

**Does it beat virtualization?** It prices it. Oracle-first recovery and I/O
equivalence usually answer the real question; full lifting is the last resort,
with handler coverage reported.

**Why publish failures?** Because a counter-skill that hides its failures is
marketing. Every failure found in testing has a fix folded back into the skill.

## Contributing

Issues and pull requests welcome: new protection mechanisms, measured
counter-results on your own samples, failure reports with reproduction.
Claims need deterministic grading and a negative control, same standard as
the reports here.

## Status

Active development. Work lands as commits and edits; no versioned releases
until a stable release is ready.

## License

MIT. See [LICENSE](LICENSE).
