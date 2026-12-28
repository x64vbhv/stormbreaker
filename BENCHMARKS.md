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
| PyArmor audit+monitoring snapshot | constants 26/26, functions 11/11, differential 500/500, RFT/BCC trial license blocked |
| Non-linear checksum quadratic SMT | exact coefficients, differential 2000/2000, mutant valid 0/500 |
| Non-linear checksum rolling hash QF_BV | Bitwuzla solved about 108 s, held-out 5000/5000, Z3 unknown at 60 s, wrong template unsolved at 150 s |
| js-confuser witness | inner source captured, differential exposed |
| js-confuser inner readability | beautified 101,830 B/1,152 lines/strings 2/20 to simplified 7,095 B/226 lines/strings 20/20, differential 303/303, mutant 0/303; fresh sample strings 19/19, numbers 40/40, 303/303 | own samples, coverage-prune only as good as grid, encoded table line remains on fresh sample |
| Inspector coverage vs debug protection | 610 ms clean exit |

## Open failures

- AgentRE-Bench bonus dropper 0.1417, blind score unproven.
- PyArmor bytecode internals and RFT/BCC modes (trial license blocked generation), wrong-template checksum unsolved at stated solver budget.
- Server-relocated logic. js-confuser global-getter fallback branches can keep the encoded string table alive after simplification.

## Field notes
- 33 global benchmarks cataloged. Next runnable: CREBench, DecBench sample,
  JsDeObsBench official evaluator, AgentRE PE plus vocabulary mapping.
- 7 residual failures measured and fixed into SKILL.md: computed sentinel,
  non-linear checksum, stateful decoder poisoning, profile-gradient vote,
  sanitizer delayed divergence, probe-budget decoy, t-way narrow rule.
- 12 new papers, 18 protection plus 11 opposing RE skills/tools found.

## Field notes
| Test | Result |
|---|---|
| SQLite trap recovery | exact, differential 600/600, mutant 0/600 |
| Firmware inflated header | 4 GB declared vs 13 KB actual rejected, config exact |
| Sealed decrypt-at-call oracle | rate exact, differential 500/500 |
| install.sh every-agent | 5/5 directories, verified in clean HOME |

## Field notes
| Java ProGuard 7.7.0 | 400/400, constant pool leaks strings+doubles |
| Go garble -literals -tiny | 400/400, short keys in rodata, doubles plaintext |
| .NET IL obf style (manual, Obfuscar install failed) | 400/400, XOR strings, IL doubles plaintext |


## Real-gaps loop, 28 Dec 2026
| Test | Result | Limit |
|---|---|---|
| Blind analyst, fresh protected sample | reconstruction exact: held-out 6000/6000 vs original (valid 647/647, invalid 5353/5353), boundary sweep 4096/4096, analyst self-test 9080/9080, mutant cap +0.01 mismatched 2030/6900 | own sample, hand-built protection (encoded constants/strings, decoys, flattened dispatch), analyst same model family |
| Stranger install, clean HOME simulation | manual route 5/5 dirs complete (9 files each); fixed installer logic: clean machine 1 fallback dir, existing agents only, --all 5/5, re-run idempotent, no nesting | install logic simulated with an independent harness; npx route validated against published format rules, not executed |
| Distribution readiness | skills.sh format rules pass (name, 237-char description, license, README install); awesome-list targets and launch drafts in docs/distribution.md | nothing posted or submitted; SKILL.md about 744 lines, above the 500-line guideline, split pending |

## Server-relocated and blind fresh-sample, 28 Dec 2026
| Server-relocated own client+server | static leaks 0/20, offline 0/20, in-domain 297/300, known promo 98/100, secret coupon 0/100, extrapolation 40/200, invalid 100/100, mutant 0/300, 1,280 queries |
| Blind fresh protected sample | params 15/15, held-out 397/400, extrapolation 100/100, invalid 100/100, mutant 0/400 valid, leaks 0/11, 612 probes, parameter-blind only |

## Gaps 4+5 loop, 28 Dec 2026
| Test | Result |
|---|---|
| PyArmor PEP 578 audit hook pre-import | wrapper compile/exec/open provenance, no app bodies, late install sees none |
| PyArmor PEP 669 monitoring pre-import | 11/11 functions incl. nested, call graph, returns, branches, instruction offsets, about 5x exercise overhead |
| Monitoring filename trap | "<frozen app>" filter miss plus DISABLE blinded harness 1/15 code objects, fixed |
| dis/marshal armored functions | IndexError, unmarshallable, segfault exit 139, subprocess isolation required |
| Quadratic checksum SMT | exact, 2000/2000, axis-linear valid-only 11/500 |
| Rolling hash checksum Bitwuzla QF_BV | solved about 108 s, 5000/5000 held-out, mutant valid 4/500 |
| Rolling hash structural inversion | 28 s, exact multiplier, 15-seed equivalence class |
| Negative controls | random oracle rejected pre-SMT, wrong template unsolved at 150 s budget |

## Lean loop, 28 Dec 2026
| JsDeObsBench official evaluator, hardest configs | syntax 60/60, exe 59/60, CodeBLEU 0.508/0.504 | 60/36,260 programs, no leaderboard claim |
| Shuffled negative control | exe 0/60 | official gate discriminates |
| Combined dispatch plus integrity own sample | pristine 400/400, patched 0/400 | own sample |
| CREBench / DecBench | not run | approval and toolchain gates stated |

## Gaps 6+7 loop, 28 Dec 2026
| Test | Result | Limit |
|---|---|---|
| js-confuser AST simplification after inner capture, sample 1 | 101,830 B beautified to 7,095 B, 1,152 to 226 lines, nodes 14,584 to 1,361, strings 2/20 to 20/20, numbers 26/26, switch cases 32 to 0, differential 303/303, mutant 0/303 | own sample, analyst authored |
| js-confuser AST simplification, fresh sample 2 | 122,593 B to 29,807 B, 1,320 to 258 lines, strings 1/19 to 19/19, numbers 40/40, differential 303/303, mutant 0/303 | one 20,706 B encoded-table line remains via unexecuted fallback branch |
| Traction prep | skills.sh format pass, awesome targets verified and ranked, launch drafts internal only | nothing posted or submitted, SKILL.md length above 500-line guideline |
| Harder VM own sample | 3003/3003, mutant 332/3003 | own Python VM, not VMProtect |
| Server-relocated protocol | 297/300 in-domain, secrets 0/100 | honest cap measured |
| Blind fresh sample | 397/400 held-out, params 15/15 | parameter-blind, not structure-blind |
