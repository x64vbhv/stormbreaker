# Benchmarks

Every benchmark tested, measured 28 Dec 2026 unless noted. Differential
grading, negative controls, modeled versus measured labeled. Paper ceilings
are not our scores.

## Public benchmarks

| Benchmark | Result | Limit |
|---|---|---|
| JsDeObsBench hardest configs, AST gate | 720/720 both configs, 120 programs each | sandboxed, official evaluator not run, generic stdin cap |
| AgentRE-Bench full method | 1.0000/1.0 main, bonus 0.1417 | public samples, scorer-tuned, not blind, legacy scorer |
| SRE-Bench | not run, private/hosted | paper ceiling 31.5% full solve |
| Tigress | not run, no public artifacts | paper ceiling 78.8% virtualized |

## Own-sample brutal tests

| Test | Result |
|---|---|
| BLA bankrupt JS/Python/WASM | exact, decoy ratio up to 86.2% |
| Real-time fresh sample, 4 protectors | 237/237 per artifact |
| Native stripped + UPX double pack | 300/300 |
| State machine adversarial grid | 1482/1482 |
| VM variants + fake dispatcher | 557/557, fake rejected 0/18 vs 18/18 |
| Fresh random-constant suite | 300/300 |
| With vs without A/B | 1200/1200 vs 491/1200 held-out |
| Integrity-as-key | reconstruction 54/54, patch 0/54 |
| Exception-dispatch | reconstruction 2000/2000 |
| Checksum synthesis | 2000/2000, about 3.3k queries |
| PyArmor snapshot | constants 17/18, differential 300/300 |
| js-confuser witness | inner source captured, differential exposed |
| Inspector coverage vs debug protection | 610 ms clean exit |

## Open failures

- AgentRE-Bench bonus dropper 0.1417, blind score unproven.
- PyArmor bytecode internals, non-linear checksum synthesis.
- js-confuser inner readability, server-relocated logic.

## Long loop, 28 Dec 2026
- 33 global benchmarks cataloged. Next runnable: CREBench, DecBench sample,
  JsDeObsBench official evaluator, AgentRE PE plus vocabulary mapping.
- 7 residual failures measured and fixed into SKILL.md: computed sentinel,
  non-linear checksum, stateful decoder poisoning, profile-gradient vote,
  sanitizer delayed divergence, probe-budget decoy, t-way narrow rule.
- 12 new papers, 18 protection plus 11 opposing RE skills/tools found.

## Absorb-best loop, 28 Dec 2026
| Test | Result |
|---|---|
| SQLite trap recovery | exact, differential 600/600, mutant 0/600 |
| Firmware inflated header | 4 GB declared vs 13 KB actual rejected, config exact |
| Sealed decrypt-at-call oracle | rate exact, differential 500/500 |
| install.sh every-agent | 5/5 directories, verified in clean HOME |

## Toolchain loop, 28 Dec 2026
| Java ProGuard 7.7.0 | 400/400, constant pool leaks strings+doubles |
| Go garble -literals -tiny | 400/400, short keys in rodata, doubles plaintext |
| .NET IL obf style (manual, Obfuscar install failed) | 400/400, XOR strings, IL doubles plaintext |
