# Benchmarks

Measured results with method and limits. Every number below should be
read with the limit in its row. Rows without a stated attempt count are
reported case results, not success rates. Token and cost data were not
recorded unless a row says otherwise.

## Commit association

Early results were measured 28 Dec 2026 against pre-audit code at or
before commit `2d4db37`. Later dated loop sections at the end of this
file were measured the same day against the then-current skill; each
carries its own limit and supersedes earlier rows where they conflict. When a result is re-run, record the new date, the exact
commit, the evaluator, and the attempt budget with the new number. Do not
carry an old number forward as if it described newer code.

## Methodology

- **Differential grading.** A reconstruction is graded by comparing its
  behavior against the protected artifact or the original on held-out
  cases, including error cases where the sample has them. Passing a grid
  is evidence about that grid. It is not a proof of equivalence on
  untested inputs.
- **Negative controls.** Graded runs should include a control that is
  expected to fail, such as a one-constant mutant, a shuffled pairing, or
  a fake dispatcher, so a grader that cannot fail is caught. Where a
  control result is known, it is stated in the row.
- **Valid, invalid, boundary, and extrapolation splits.** Report valid
  cases first and separately. Invalid and error cases can dominate a
  grid and inflate a combined pass rate, so a combined total must never
  be headlined without the split. Boundary cases at thresholds are
  reported separately where they were swept. Extrapolation means cases
  outside the probed ranges or distributions. If extrapolation was not
  tested or not reported, say so instead of implying coverage.
- **Single vs multiple attempts.** A single attempt per condition is an
  illustration, not a controlled comparison. Comparative claims need
  repeat attempts, equal time budgets, equal token or cost budgets, the
  same model and tools, and the same stopping rules. Report attempts,
  elapsed time, and token or cost data for each condition.
- **Official vs unofficial evaluators.** A run that does not use the
  benchmark's official evaluator is unofficial, however it was graded.
  Unofficial runs are not leaderboard scores and must not be compared
  with published leaderboard means as if they were the same measurement.
- **Public data, tuning, and contamination.** Public samples may already
  be in model training data. Tuning a method or its vocabulary to a
  scorer changes what the score means. State both risks next to any
  public-benchmark number.
- **Own samples.** Own-sample and hand-built protection results show what
  happened on those samples. They do not estimate performance on unseen
  protectors, other formats, or other agents.
- **Paper-reported numbers.** Numbers from papers are labeled
  paper-reported. They come from different tasks and setups, are not
  Stormbreaker scores, and are not comparable to the rows here.
- **Modeled vs measured.** Modeled numbers are labeled modeled. Vendor
  numbers are labeled claims until reproduced.

## Public benchmarks, unofficial runs

Neither run below used an official leaderboard submission. Do not quote
either number without its limit.

| Benchmark | Result | Limit, read with the result |
|---|---|---|
| JsDeObsBench hardest configs, official test cases | Syntax and execution 117/117 in both configs, shuffled control 0/117, CodeBLEU about 0.499-0.500 after renaming | Unofficial subset, not a leaderboard score. Earlier generic 720/720 gate retired: most originals read stdin and sandbox crash-matching inflated it. CodeBLEU gap is original-author exact names, not execution. Public data contamination risk. |
| AgentRE-Bench full method | 1.0000/1.0 main, bonus 0.1417 | Unofficial. Public samples, scorer-tuned, not blind, legacy scorer. Not a leaderboard score. Scorer tuning and public-data contamination risk apply. The bonus result is an open failure, see below. |
| JsDeObsBench official evaluator, small sample | Syntax 60/60, execution 59/60, shuffled control execution 0/60 | Unofficial small sample, not a leaderboard score. Gate can fail on shuffled pairings; does not prove general quality. |
| SRE-Bench | Not run | Private or hosted benchmark. A paper-reported full-solve result of 31.5% for the strongest frontier agent in that paper is not a Stormbreaker score and is not comparable to rows here. |
| Tigress | Not run | No public artifacts used here. A paper-reported virtualized result of 78.8% is not a Stormbreaker score and is not comparable to rows here. |

## Own-sample tests

| Test | Result | Limit, read with the result |
|---|---|---|
| BLA-protected JS/Python/WASM | Exact on graded cases, decoy ratio up to 86.2% | Own samples. Exact means exact on the graded cases for those samples. |
| Real-time fresh sample, 4 protectors | 237/237 per artifact | Own sample, not blind |
| Native stripped + UPX double pack | 126/126 subset | Own sample; subset grid, corrected from an earlier 300/300 statement that did not match the raw report |
| State machine adversarial grid | 1482/1482 | Own sample |
| VM variants + fake dispatcher | 557/557, fake rejected 0/18 vs 18/18 | Own sample, readable handlers. The fake-dispatcher row is the negative control. |
| Fresh random-constant suite | 300/300, negative control failed 15/60 | Own sample. Template contamination stated. |
| Integrity-as-key | Reconstruction 54/54, patch 0/54 | Own sample. The patch row shows the integrity coupling, not a recovery failure. |
| Exception-dispatch | Reconstruction 2000/2000 | Own sample |
| Checksum synthesis | 2000/2000, about 3.3k queries | Own sample, linear checksum. Non-linear checksum synthesis remains open. |
| PyArmor snapshot | Constants 17/18, differential 300/300 | Own sample. One constant not recovered. PyArmor bytecode internals remain open. |
| js-confuser witness | Inner source captured, differential exposed the behavior | Own sample. Inner readability not recovered in that test. |
| Inspector coverage vs debug protection | 610 ms clean exit | Own sample, javascript-obfuscator maximum case |
| SQLite trap recovery | Exact, differential 600/600, mutant 0/600 | Own sample. Mutant row is the negative control. |
| Firmware inflated header | 4 GB declared vs 13 KB actual rejected, config exact | Own sample |
| Sealed decrypt-at-call oracle | Rate exact, differential 500/500 | Own sample |
| Harder own VM | 3003/3003, mutant 332/3003, constants 9/9 | Own sample only. Real VMProtect demo run separately below; Themida/DexGuard untested. |
| Server-relocated logic | Client leak 0/20, protocol 297/300 in-domain, secret coupons 0/100, extrapolation 40/200 | Own sample. Ceiling measured. |
| PyArmor PEP 578/669 monitoring | Constants 26/26, functions 11/11, differential 500/500 | Own sample, trial license. RFT/BCC untested. |
| Non-linear checksum SMT | Quadratic 2000/2000, rolling hash held-out 5000/5000 | Own sample, valid-only reporting mandatory. |
| js-confuser AST simplification | 101,830B to 7,095B, strings 20/20, 303/303, mutant 0/303 | Own sample. One encoded-table line remains. |
| Blind fresh sample | Params 15/15, held-out 397/400, extrapolation 100/100, mutant 0/400 valid | Own sample, parameter-blind not structure-blind. |
| AgentRE bonus dropper | 0.1417, open | Dynamic witness not completed. Open failure. |
| Head-to-head, 5 attempts per arm, one unseen benign sample | Vanilla, Stormbreaker, and competitor-proxy all 144/144 valid, 10/10 invalid, 35/35 boundary, 6/6 extrapolation per attempt | Sample too easy to separate arms. Stormbreaker attempts self-reported about 2-4 minutes vs about 1 minute vanilla, so it lost on time with no accuracy gain here. Token and cost data unavailable. Competitor arm used a local anti-BLA skill as proxy, not rea-anti-evasion itself. No superiority claim. |
| Java ProGuard 7.7.0 | 400/400, constant pool leaks strings and doubles | Own sample. Result depends on those leaks. |
| Go garble -literals -tiny | 400/400, short keys in rodata, doubles plaintext | Own sample. Result depends on those leaks. |
| .NET IL obfuscation style, manual sample | 400/400, XOR strings, IL doubles plaintext | Own sample. Manual sample because the Obfuscar install failed. Not a test of Obfuscar itself. |

## With vs without comparison, single attempt each

| Item | Without skill | With Stormbreaker | Limit, read with the result |
|---|---|---|---|
| Held-out grade | 491/1200 | 1200/1200 | One attempt per condition on one fresh own sample. Agent-attempt proxies, not OpenCode runs, because OpenCode was not installed for this comparison. |
| Elapsed time | 38 s, stuck, stopped early | 182 s | Time budgets were unequal and stopping rules differed in effect. |
| Token and cost data | Not recorded | Not recorded | No cost comparison can be made. |
| Valid and invalid split | Not reported for the 1,200 cases | Not reported for the 1,200 cases | Do not compare this combined total with split-reported results. |
| Negative control | Not applicable | One-constant mutant graded 960/1200 | Shows the grader can fail on that set. |

This comparison is an illustration, not a controlled benchmark. It does
not support an effect size, a general success rate, or a speed claim. A
controlled version needs repeat attempts, equal time and token budgets,
the same stopping rules, and a reported valid and invalid split.

## Blind analyst test, own sample

Fresh protected sample with hand-built protection (encoded constants and
strings, decoys, flattened dispatch). The analyst never saw the original
or the grader. The analyst was from the same model family as the sample
authors, which limits how blind the test is in practice.

| Split | Result | Limit, read with the result |
|---|---|---|
| Valid held-out cases | 647/647 | Read this first. This is the valid-case result. |
| Invalid held-out cases | 5353/5353 | Invalid cases are 89.22% of the held-out set, so the combined total is dominated by invalid cases. Never headline the combined total alone. |
| Boundary sweep | 4096/4096 | Boundary cases only, own sample |
| Analyst self-test | 9080/9080 | Self-test grid chosen during analysis, not held-out grading |
| Negative control | Mutant with cap +0.01 mismatched 2030/6900 | Shows the grading can detect that mutation on that grid |

Extrapolation beyond the held-out and boundary distributions was not
reported for this test.

## Installer and distribution checks, not benchmarks

| Check | Result | Limit, read with the result |
|---|---|---|
| install.sh, every-agent route | 5/5 directories in a clean-HOME simulation | Simulated install logic, not a test on five real agent installs |
| Stranger install, clean-HOME simulation | Manual route installed complete copies in 5/5 directories, 9 files each at the time of the test. Clean machine fell back to 1 directory, existing agents only by default, `--all` installed 5/5, re-run was idempotent in the simulation, no nesting observed | File count reflects the repo layout at test time and will change as references are added. The `npx skills` route was checked against published format rules and was not executed. |
| Distribution readiness | skills.sh format rules checked | Internal listing material is not in the public tree. Recheck format rules against current files before submitting. |

## Working-note counts, not verified catalog totals

These counts came from working notes and cannot be verified from catalog
files in this repo, so they are not used as headline claims:

- 33 global benchmarks were cataloged in working notes. Next runnable
  candidates named there: CREBench, a DecBench sample, the JsDeObsBench
  official evaluator, and AgentRE-Bench PE plus vocabulary mapping. None
  of those has been run for this file yet.
- 7 residual failures were measured and addressed in SKILL.md: computed
  sentinel, non-linear checksum, stateful decoder poisoning,
  profile-gradient vote, sanitizer delayed divergence, probe-budget
  decoy, and t-way narrow rule. Addressed means a counter or detection
  rule was added. It does not mean each failure class is solved.
- 12 new papers and 18 protection plus 11 opposing RE skills or tools
  were reported found in a later research round. Those items are not
  added to the catalog counts in the README until they appear as entries
  in `references/`.

## Open failures

- AgentRE-Bench bonus dropper result 0.2000 after static vocabulary
  gates in the unofficial, scorer-tuned, public-sample run (was
  0.1417). Techniques field complete; decoded strings/C2 and key
  fields still zero. A blind AgentRE-Bench score is unproven.
- JsDeObsBench CodeBLEU about 0.500 on the hardest-config subset.
  Execution passes, exact author names do not recover by usage inference.
- With vs without comparison not replicated under equal time and token
  budgets, with repeat attempts and a valid and invalid split.
- PyArmor bytecode internals not recovered. Runtime snapshot recovered
  constants 17/18 and behavior on that sample, not the bytecode.
- Non-linear checksum synthesis detected by linearity checks, not solved.
- js-confuser inner readability not recovered in the tested case.
- Server-relocated logic is absent from the client. Protocol analysis is
  the ceiling, not a recovery route.
- Full VM lifting remains priced, not generally done. I/O equivalence on
  tested cases is the usual deliverable and must be named as such.
- CREBench Speck family identification 0/6 on the earlier post-hoc
  subset. Key extraction now 72/72 on fresh algorithm-blind cases
  across 8 other algorithms; IV only 3/18. Speck L1 and O3/constxor
  IV remain open.
- Themida/DexGuard untested: no legitimate sample route. VMProtect official Linux demo run 28 Dec 2026 (below).

## Related files

- [README.md](README.md) summary with the same limits
- [docs/CLAIMS.md](docs/CLAIMS.md) claim-by-claim status
- [docs/COMPETITORS.md](docs/COMPETITORS.md) comparable skills and tools
- [references/field-notes.md](references/field-notes.md) dated field notes
- [references/benchmark-history.md](references/benchmark-history.md)
  benchmark history
- [evals/](evals/) evaluation harness and fixtures

## Loop next, 28 Dec 2026
| JsDeObsBench official evaluator, hardest configs | syntax+exe 117/117 both, shuffled 0/117, CodeBLEU 0.499 | subset, no leaderboard claim; generic 720/720 retired, stdin crash-matching |
| AgentRE-Bench ELF vocabulary mapped | 0.5728 to 0.6332 main | post-hoc rename, deranged control max 0.5911 |
| AgentRE-Bench PE static L14-L22 | 0.4136 main, bonus 0.1890 | static only, post-hoc rules |
| CREBench static sample | L1 family 9/24, shuffled 4/24, L2 0/24 | unofficial subset, decompile text only, no binary executed, algorithm universe known, not leaderboard comparable |
| DecBench | not run | no cargo/Java/Ghidra/Joern locally, scoring external |

## Weakness loop, 28 Dec 2026
| SKILL core split | 995 to 268 lines | dated logs moved to references/field-notes.md, frontmatter ok |
| Crypto structure fingerprint, own synthetic records | 100/100, constants-only unknown 2/2 | synthetic feature records only, not CREBench, not decompiled code, no key recovery claimed |
| Evals grader sanity rerun | PASS, mutant FAIL expected | grader sanity only, not agent performance |
| Head-to-head harder tier | protocol added | previous sample saturated, no ranking claimed |

## Remaining gaps loop, 28 Dec 2026
| Harder head-to-head sample1 finite domain, 1 attempt/arm | Vanilla/Stormbreaker/proxy all valid 180/180, invalid 14/14, boundary 12/12, extrapolation 24/24 | Saturated, finite domain exhaustive probing; proxy is local anti-BLA skill not rea-anti-evasion; self-reported times 3-6 min, no token/cost, no ranking claim |
| Harder head-to-head sample2 hash-gate continuous, 1 attempt/arm | All arms valid 300/300, invalid 13/13, boundary 12/12, extrapolation 60/60 | Saturated via decoder oracle; Stormbreaker fastest self-reported ~90s vs vanilla ~3min proxy ~2min, 1 attempt only, no superiority claim; next tier needs stateful/anti-hook/VM |
| BLA head-to-head, own sample bla-agents 3.15.0 bankrupt, 1 attempt/arm simultaneous | Vanilla valid 75/300, invalid 16/18, boundary 51/53, extrapolation 25/100; Stormbreaker valid 150/300, invalid 17/18, boundary 38/53, extrapolation 25/100 | Coupon-heavy valid grid; vanilla missed optional coupon field, Stormbreaker missed AE region and 2 coupons; enumeration fix integrated, arms not re-run; self-reported times ~1 vs ~1.5 min, no token/cost, no superiority claim |
| CREBench structure rules retest, same 24 subset | L1 15/24 (was 9/24), AES 6/6, RC4 6/6, DES 3/6, Speck 0/6, shuffled 4/24, L2 key 0/24 | Post-hoc tuning on same subset, not fresh blinded, unofficial, no leaderboard comparison; key recovery unclaimed |
| VMProtect official Linux demo 3.12.0 build 2903 | Valid 300/300, invalid 58/58, boundary 80/80, mutant differs 4/4 | Own ELF, SDK virtualization marker on pricing logic, sandboxed runs, demo banner stripped for comparison. Demo build, not paid Ultimate config; behavior equivalence only, VM internals not lifted. Themida/DexGuard still not run: Windows-only / quote-only. |
| AgentRE bonus | 0.1417 open | Blocked, not routed around |

## Continuous loop, 28 Dec 2026
| Stateful decoder + anti-hook profile gradient, own sample | Naive cached/hooked 10/15, fresh-state plain-anchor 15/15, mutant 10/15 | Own hand-built sample, deterministic mechanism test, not agent head-to-head; next separating tier still needs blind attempts |
| Crypto two-witness classifier, fresh synthetic feature records | Old block-size rule 300/400 (Speck 0/100), ARX rotation-pair + Feistel/perm/S-box rule 400/400 | Synthetic feature records only, not CREBench decompiled code; CREBench Speck 0/6 and L2 key 0/24 remain open until fresh blinded cases |
| Evals sanity + frontmatter rerun | PASS, mutant FAIL expected, frontmatter ok, skill copies synced 279 lines | Grader sanity only, not agent performance |

## Renaming loop, 28 Dec 2026
| JsDeObsBench hardest configs + deterministic semantic renaming | exe 117/117 both configs (unchanged), shuffled renamed 0/117, CodeBLEU 0.4969 to 0.4994 (C77-0) and 0.4986 to 0.5004 (high), n-gram +0.005 both, syntax match unchanged | subset, no leaderboard claim; usage-inferred names only, original never consulted; 2/117 programs per config use eval and were left unrenamed; CodeBLEU dataflow component is nondeterministic across processes unless PYTHONHASHSEED is pinned, unpinned mean swing about 0.001 exceeds the renaming delta; renaming buys readability, not similarity score |

## Zero-rows loop, 28 Dec 2026
| CREBench L2 key extraction, fresh 8 algorithms (ARIA, Camellia, ChaCha20, IDEA, LEA, SEED, Serpent, TEA) x 3 key modes x 3 difficulties | Key 72/72 (every algorithm, key mode and difficulty 24/24 or 9/9), mode inferred 72/72, IV 3/18 | Unofficial, public samples, algorithm-blind case dirs, predictions hashed before grading. Static read of challenge ELF bytes in sandbox, binary never executed. Root cause of prior 0/24: decompile text holds only the builder expression referencing a DAT_ rodata table; text-only control here 0/72, shifted-table control 0/72. IV emitted only for O0 immediate-block cases; O3/constxor IV not recovered. Not a leaderboard score. |
| Server-relocated logic, fresh own sample, full-domain probing | In-domain 298/300, known promo 99/100, extrapolation 121-2000 200/200 and 2001-10000 200/200 (was 40/200), invalid/double-invalid 100/100, client leak 0/20, secret coupons 0/100 | Own sample, 15,231 queries. Domain discovered by boundary probing, kinks and cap recovered exactly, minimum never bound (floor bound only). Secret coupons remain ceiling: exact-match oracle, no case/space/prefix leak, dictionary 1,334 plus 5,000 random guesses 0 hits at about 3,000 queries/s measured; exhaustive search bound stated, not attempted. Mutant control 0/300 in-domain; cap-plateau mutant passes by construction. |
| AgentRE-Bench bonus L13 static vocabulary gates | Bonus 0.1417 to 0.2000, main stays 1.0000, techniques field 1.0, no hallucinations | Unofficial, public samples, legacy scorer, thresholds post-hoc on these samples, samples compiled and stripped in sandbox and never executed. Seven missing labels recovered by global evidence gates; false C2 replaced with null. Shuffled-feature control: bonus stays 0.1417, main drops to 0.925. Remaining bonus fields (decoded C2/strings, encryption key/algorithm/storage, anti-analysis, protocol) still 0; static XOR/RC4 decoder attempt with 119 candidate keys found no string table. Not a leaderboard score. |
| Themida/DexGuard | Not run | No legitimate sample route; VMProtect demo now run, see above. |

## A-Z regression sweep, 28 Dec 2026
| Frontmatter, evals sanity, install, links, badges | Frontmatter ok; evals sanity PASS with mutant FAIL expected; install.sh clean HOME default 1 dir, rerun idempotent, --all 5 dirs; 0 broken local links, 6/6 nav anchors resolve; 7/7 external badge/icon URLs HTTP 200 SVG | Regression checks only, not agent performance. npx route not re-executed in this sweep. |
| Fresh own-sample differential, encoded constants + decoys | Valid 600/600, invalid 200/200 separate, boundary 72/72, extrapolation 200/200; mutant valid 127/600, boundary 48/72, extrapolation 0/200 | Own analyst-authored sample, mechanism regression, not blind, not a success rate. |
| Native stripped O2 differential | 400/400, mutant 0/400 | Own trivial sample, grader regression only. |
| Catalog count consistency | SKILL counts aligned to README reproducible counts: 34 agent-skill entries, 46+6 web rows, 69 native rows, 72 papers | Earlier SKILL wording said about 45/44 and conflicted with README; fixed same cycle. |
| Heavy benchmarks in this sweep | JsDeObsBench, AgentRE-Bench, CREBench not re-run; VMProtect demo and BLA head-to-head completed as separate tracks, rows above | Earlier rows stand with their limits; do not carry them forward as describing newer code. Docker not needed for this light sequential battery; no Mac storage touched. |

| BLA lessons enumeration retest, fresh own shipping sample, black-box only | Regions 4/4, promos 3/3, fields promo/tier/loyalty found in 848 probes; valid 300/300, invalid 60/60 separate, boundary 96/96, extrapolation 100/100 | Analyst-authored, method test not blind arm, no BLA hardening on this sample, no improved head-to-head claim |

## Final free-skill tests, 28 Dec 2026
| BLA enumeration-fix retest arm, same bla-agents bankrupt sample, fresh context, black-box only | Valid 300/300, invalid 18/18, boundary 53/53, extrapolation 100/100; mutant control valid 4/300; self-check 8585/8585 | 1 attempt, same sample the enumeration rule was derived from, not blind, not a superiority claim; 1,437,138 probes, about 6 min. Boundary loss from first arm (38/53) closed on this sample. |
| Final regression | Frontmatter ok, evals sanity PASS mutant FAIL expected, skill copies synced 365 lines, no personal name in README/SKILL/BENCHMARKS, internal paths scrubbed from docs/CLAIMS.md and docs/COMPETITORS.md | Regression only, not agent performance. Divider asset exists locally, missing on GitHub main at last check, upload pending. |
| Open at free stop point | CodeBLEU about 0.500, AgentRE bonus 0.2000 partial, CREBench Speck 0/6 IV 3/18, server secret coupons 0/100 ceiling, Themida/DexGuard not run | Stated limits, not hidden. Further improvement is Pro-scope work, free skill frozen at this point except README minor edits. |
