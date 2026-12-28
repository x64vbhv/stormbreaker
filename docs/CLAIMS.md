# Claims audit

Audit date: 2026-12-28. Scope: `README.md`, `SKILL.md`, `BENCHMARKS.md`
(67 lines at HEAD `2d4db37`), `docs/distribution.md`, `CHANGELOG.md`,
`skill.yaml`, and `.claude-plugin/plugin.json` plus
`.claude-plugin/marketplace.json`. Reference catalogs were read to verify
counts. Raw evidence was read only under
`maintainer testing notes (not in this repo)/`. Nothing was rerun in this audit. Claims are inventoried as they stood at
HEAD `2d4db37`; the audit branch removes or downgrades the unsupported
ones, so a claim listed here may no longer appear in the branch text.

## Status definitions and counting unit

- **demonstrated**: a raw report or artifact under
  `maintainer testing notes (not in this repo)/` supports the claim as scoped.
  This does not mean independently reproduced by this audit.
- **documented-only**: a paper, vendor, catalog, or internal summary states
  it, but no raw local evidence was located, or it was not reproduced.
- **theoretical**: a design rule, conditional method, ceiling, or plan.
  It may be sound, but it is not a measured result.
- **unsupported**: contradicted by files in scope, universal where the
  evidence is partial, stale, or not reproducible from the stated count
  method. Remove or downgrade these first.

Counting unit: one distinct claim. The same number repeated in README,
SKILL, BENCHMARKS, CHANGELOG, or launch copy is one row with multiple
locations. Closely related numbers from one experiment are grouped where
splitting them would inflate the count. Paper numbers are grouped by
source claim, not by every percentage in the reference catalogs.

## Count by status

| Status | Claims |
|---|---:|
| demonstrated | 37 |
| documented-only | 26 |
| theoretical | 9 |
| unsupported | 16 |
| Total inventoried | 88 |

The defensible core is real: many own-sample experiments have reports,
negative controls, and stated limits. The credibility risk is concentrated
in headline counts, universal wording, originality framing, and numbers
whose sample design is weaker than the headline suggests.

## Verified counts

Counting method: count distinct headed entries or table rows in the
reference files at HEAD, then check for duplicates and bundled entries.
A row that names several products is one catalog row, not one distinct
tool. A subsection that repeats an existing format is not a new playbook.

| Claim | Verified result | Evidence and ambiguity | Correction |
|---|---|---|---|
| 86 papers, README | Unverifiable, remove | Reference files contain 72 headed paper entries, see below. SKILL says 15 papers beyond the cataloged 71, which gives 86 only if the base is 71 and all 15 exist. The round 2 section names about 7 items, not 15 cataloged papers. BENCHMARKS separately says 12 new papers. 72 plus 12 is 84, 72 plus 15 is 87. | Remove 86. State the cataloged entry count only after fixing it. |
| 71 papers = 38 classic + 33 LLM-era, SKILL and README | Wrong as stated | `references/research-papers-classic.md` has 38 numbered entries, 1.1 to 9.38, distinct titles. `references/research-papers-llm-era.md` has 34 headed entries: A1-A12, B1-B10, C1-C2, D1-D2, E1-E5, F1-F3. No title overlap between files was found. Total is 72 headed entries, not 71. Ambiguity: some entries are surveys, preprints, vendor-authored, or missing authors in the catalog, so 72 entries is not the same as 72 peer-reviewed papers. Classic header itself says 34 verified from a primary listing and 4 verified via citation. | Change to 72 cataloged entries, 38 classic and 34 LLM-era, or remove one entry and recount. Do not call every entry a paper without qualification. |
| 158 cataloged tools and skills, README | Unverifiable as distinct items, remove or downgrade | 158 is only arithmetic: 45 plus 44 plus 69. The inputs do not reproduce, and the catalogs overlap. Examples: BLA appears as a skill and a web tool, Hermes appears in web and native files, Tigress and OLLVM/Hikari appear in web and native files, Digital.ai and Verimatrix appear in both. Distinct tools and skills are therefore fewer than the row sum, while bundled rows name more than one product. | Say reference catalogs, not 158. If a number is kept, publish the deduplication method and the list it was counted from. |
| About 45 agent skills, README and SKILL | Unverifiable, remove or downgrade | `references/research-agent-skills.md` has 34 headed entries: A1-A16, B1-B14, C1-C2, D1-D2. Its own summary says 16 defensive entries, 14 opposing RE skills, 2 collections covering 30 named sub-skills with overlap, and 2 auditing skills, then says about 45 distinct named skills plus collection sub-skills. That does not reproduce: 16 plus 14 plus 2 plus 2 is 34 entries. Counting collection sub-skills gives 26 named deobf sub-skills plus a dispatcher, with the 4 hack-skills items overlapping that list, which pushes the named total well past 45. Three A entries are tools with unverified skill status, and A15 bundles two listings. | Say 34 catalog entries, including collections, or recount distinct skills with overlaps removed. Do not use 45. |
| 44 web tools, README and SKILL | Unverifiable, remove or downgrade | `references/research-web-tools.md` header says 44 protection tools or mechanisms plus 6 counter tools. The tables contain 46 protection rows: 7 AI-era, 14 JavaScript and web, 5 Electron and React Native, 8 WASM, 12 Python. Which 2 rows the header excludes is not stated. Several rows bundle multiple named tools, and several rows are minifiers, packagers, engines, or plain bytecode rather than protectors. Distinct named products are more than 46, protection-only rows are fewer. | Say 46 catalog rows, or define the exclusion rule and recount. Do not use 44. |
| 69 native tools, README and SKILL | Verified as 69 rows, not 69 distinct tools | `references/research-native-mobile-tools.md` rows are numbered 1 to 69 with no gaps. Several rows bundle products, for example Themida and WinLicense, Bangcle and SecNeo and SecShell, and Alibaba, Baidu, and NetEase hardening. Some rows are not obfuscators, for example UPX packing, Rust stripping, Hermes bytecode, Flutter obfuscate flag, freeRASP, and Approov. | Say 69 catalog rows. Do not imply 69 distinct native or mobile protectors. |
| 15 mechanism primitives, README, SKILL, CHANGELOG | Verified as a 15-row taxonomy, not as complete coverage | SKILL table rows 1 to 15 exist. The web catalog uses a 12-mechanism taxonomy and the native catalog uses a different 12-mechanism taxonomy. The testing report for exception-dispatch says that mechanism was not named in the 15 primitives. A taxonomy with a known missing mechanism cannot support a completeness claim. | Keep 15 as the current taxonomy size. Remove completeness wording. |
| 17 format playbooks, README and CHANGELOG | Unverifiable as 17 distinct playbooks, downgrade | SKILL Format playbooks section has 11 bullets: JS/TS/Electron, WASM, Python, Android, iOS, Java/Kotlin, .NET, Go/Rust, Flutter/React Native, native, model and database files. Later field notes add DEX/Android, SQLite, firmware, packaged apps, captures, and archives. That reaches 17 only by counting DEX separately from Android and SQLite separately from model and database files. README lists 16 names because it merges Android/DEX and splits model files and SQLite. Genuinely new formats beyond the 11 are firmware, packaged apps, captures, and archives: 15 topics, with DEX and SQLite as subsections of existing topics. CHANGELOG says both 11 and 17 on the same date. | Say 11 format playbooks plus field notes, or list 15 topics. Do not use 17. |

## Claim inventory

### Positioning, originality, and superiority

| # | Claim | Location | Status | Evidence | Limit or correction needed |
|---:|---|---|---|---|---|
| 1 | The anti-obfuscation agent skill | README | unsupported | `references/research-agent-skills.md` B2 and SKILL itself name rea-anti-evasion as an existing counter-counter skill. See `docs/COMPETITORS.md`. | Remove the definite article claim. Say an anti-obfuscation agent skill. |
| 2 | Proves every reconstruction with differential tests | README | unsupported | BENCHMARKS and SKILL record partial recovery: PyArmor bytecode, non-linear checksum, js-confuser readability, server-relocated logic, VM lifting priced not done. | Say reconstructions are graded where a differential oracle exists, and partial recovery is named. |
| 3 | Evidence-backed anti-obfuscation, unqualified | README hero alt text, marketplace.json | unsupported | Evidence exists for specific own samples and subsets. Counts, paper numbers, and universal claims in the same files are not evidence-backed. | Qualify by scope, or remove from short metadata where the limit cannot travel with it. |
| 4 | Protection tools now blind AI agents with decoys, honey maps, giant identifiers, tar pits, prompt bait | README, distribution.md | documented-only | Catalog entries for BLA-like tools and LLM-era papers support the category. No prevalence measurement is in the repo. | Keep as a category description. Do not imply measured prevalence. |
| 5 | Execute, slice, prove; recover real logic without reading decoys | README, skill.yaml, plugin.json | theoretical | Method is described in SKILL stages 0 to 9. Experiments show it working on own samples and failing or stopping at partial recovery on others. | Present as method, not outcome guarantee. |
| 6 | Every protection tool maps to one of fifteen primitives | README | unsupported | Exception-dispatch was found outside the 15 in `maintainer testing notes (not in this repo)/REPORT-loop3.md`. New tools are also recorded as not in prior catalogs. | Say tools are organized by 15 primitives. Remove every. |
| 7 | Each primitive has a counter and a stop condition | README | unsupported | SKILL table gives counters. It does not give a stop condition per primitive. Stop rules appear scattered in budgets and lessons. | Add stop conditions to the table or remove that half of the claim. |
| 8 | VM question usually answered by oracle pricing and I/O equivalence; full lifting last resort | README FAQ, SKILL stage 7 | theoretical | Own VM samples support the route. Usually is a frequency claim with no denominator. | Remove usually, or state the sample count behind it. |
| 9 | Fixes for decoy budget, lying names, poisoned instrumentation, semantic breakage, false done claims | README Why this exists, SKILL stages | theoretical | Each fix has at least one own-sample demonstration, listed below. As general fixes they are unproven, especially AST rollback and fail-closed gating, which are rules rather than shipped, tested code in this repo. | Label as countermeasures with named test scope, not solved problems. |
| 10 | Differentiation is measured multi-format testing; best points absorbed from rea-anti-evasion, deobf, hack-skills, REAShield | SKILL stages 9 and absorbed-points section | documented-only | Attribution is present and correct in direction. Differentiation is self-assessed; no head-to-head run against rea-anti-evasion or deobf on shared samples was located. | Keep attribution. Remove self-certifying differentiation wording until a shared-sample comparison exists. |
| 11 | Every number in the repo is measured; measured, not claimed | distribution.md launch drafts | unsupported | Paper ceilings, catalog counts, modeled amplification, and vendor numbers are in the repo and are not measured here. Several counts above do not reproduce. | Remove. Say measured numbers name their sample and limit. |
| 12 | skills.sh readiness passes; description 237 chars; SKILL about 744 lines, above 500-line guideline | distribution.md, BENCHMARKS.md | documented-only | `maintainer testing notes (not in this repo)/REPORT-real-gaps.md` records the format check and the size gap. The npx route was validated against format rules, not executed. External rules were not rechecked in this audit. | Keep the size admission. State that no real install has registered the listing. |

### Counts and catalog claims

| # | Claim | Location | Status | Evidence | Limit or correction needed |
|---:|---|---|---|---|---|
| 13 | About 45 agent skills cataloged | README, SKILL | unsupported | 34 headed entries in `references/research-agent-skills.md`. See verified counts. | Recount or remove. |
| 14 | 44 web tools cataloged | README, SKILL | unsupported | 46 protection rows in `references/research-web-tools.md`. See verified counts. | Recount or remove. |
| 15 | 69 native and mobile tools cataloged | README, SKILL | demonstrated | Rows numbered 1 to 69 in `references/research-native-mobile-tools.md`. | Say 69 catalog rows, with bundled and non-obfuscator rows noted. |
| 16 | 71 papers, 38 classic and 33 LLM-era | README, SKILL | unsupported | 38 classic entries and 34 LLM-era entries, total 72. See verified counts. | Correct to 72 entries or remove an entry and recount. |
| 17 | 86 papers absorbed, each turned into a decision rule | README | unsupported | No 86-entry catalog exists in the repo. Round 2 papers are summarized in SKILL, not cataloged, and BENCHMARKS says 12 new papers where SKILL says 15 beyond 71. Decision-rule conversion is asserted, not traceable per paper. | Remove 86 and each. |
| 18 | 158 cataloged tools and skills, each verified or labeled claim | README | unsupported | Arithmetic sum of three non-reproducing counts, with overlaps across catalogs. Verification labels are uneven: some entries are vendor claims, some are unverified skill status, some lack authors or primary listings. | Remove 158 and each verified. |
| 19 | 15 mechanism primitives | README, SKILL, CHANGELOG | demonstrated | SKILL table rows 1 to 15. | Keep as taxonomy size only. |
| 20 | 17 format playbooks | README, CHANGELOG | unsupported | 11 playbook bullets, 15 topics including genuinely new field-note formats, 16 names in the README list. See verified counts. | Downgrade to 11 plus field notes, or 15 topics. |
| 21 | 33 global benchmarks cataloged | BENCHMARKS.md, SKILL | documented-only | `maintainer testing notes (not in this repo)/REPORT-long-loop.md` says 33 benchmarks or datasets cataloged in a testing file that is not in this repo. | Ship the catalog or remove the count from public files. |
| 22 | 12 new papers, 18 protection plus 11 opposing RE skills and tools found | BENCHMARKS.md | documented-only | `maintainer testing notes (not in this repo)/REPORT-long-loop.md` records the finds. They are not merged into `references/`, so public counts that exclude them and claims that include them cannot both be current. | Merge into references with deduplication, or label as unmerged research. |
| 23 | 7 residual failures measured and fixed into SKILL | BENCHMARKS.md, SKILL field notes | demonstrated | `maintainer testing notes (not in this repo)/REPORT-long-loop.md` lists all 7 with fixes and negative controls, on same-author constructed samples. | Keep with own-sample scope. Fixed means counter added, not proven in the wild. |
| 24 | Format breadth absorbed from BLA 26 shields and REA formats | SKILL field notes | documented-only | 26 is a vendor claim recorded in `references/research-agent-skills.md` A1. Absorbed playbooks are short field notes, several untested. | Label 26 as vendor-claimed. Do not imply parity with BLA or REA breadth. |
| 25 | SKILL 744 lines; description 237 chars | BENCHMARKS.md, distribution.md | documented-only | Line count matches HEAD. Description length is recorded in `maintainer testing notes (not in this repo)/REPORT-real-gaps.md`. Both go stale on any edit. | Date these numbers or drop them from BENCHMARKS. |
| 26 | install.sh 5 of 5 directories, 9 files each, idempotent, existing dirs only | BENCHMARKS.md, README | demonstrated | `maintainer testing notes (not in this repo)/REPORT-real-gaps.md`: logic simulated file for file in clean HOME scenarios. The script itself was not executed end to end in that session, and the npx route was not executed. | Say simulated. Do not claim stranger install proven until a real clean install runs. |

### Measured results: own samples and public subsets

| # | Claim | Location | Status | Evidence | Limit or correction needed |
|---:|---|---|---|---|---|
| 27 | WASM balloon 552 B to 6.88 MB, 253 exports, 12,024-char names, exact recovery, aliases grouped | README showcases, BENCHMARKS via BLA line | demonstrated | `maintainer testing notes (not in this repo)/REPORT-native.md`: 552 B to 6,880,945 B, 253 exports, 3 behavior signatures, max name 12,024. | Exact means behavior grouping on 8 probe inputs, not source recovery. SKILL server evidence says 252 exports for a different sample; do not merge the two. |
| 28 | Coverage poisoning 64 of 64 decoy outputs, self-consistent checksums, multi-profile differential exposed it | README, SKILL | demonstrated | `maintainer testing notes (not in this repo)/v2/REPORT-v2-hard.md`. | Own hand-built anti-analysis sample. Keep that scope next to the number. |
| 29 | Debug-protection hang closed by inspector coverage in 610 ms | README, BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/improve/REPORT-improve.md`: 241 functions, 610 ms, clean exit, second seed 719 ms. | One protector, own sample, Node inspector route. Keep scope. |
| 30 | PyArmor best static hiding tested, zero leaks, snapshot constants 17 of 18, differential 300 of 300 | README, BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-web.md` and `improve/REPORT-improve.md`. | Best and zero leaks are scoped to the protectors and sample tested. Bytecode internals remain armored and disassembly can segfault. Say so wherever the headline appears. |
| 31 | Checksum synthesis exact from about 3.3k oracle queries, 2000 of 2000 | README, BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/improve/REPORT-improve.md`: 3,250 queries on the original, variants 3,536 and 4,045, negative controls detected by linearity check. | Linear checksums only. Non-linear is detected, not solved. Keep that limit in the same sentence. |
| 32 | A/B 1200 of 1200 with skill vs 491 of 1200 without, self-proof 32,930 of 32,930, 182 s vs 38 s | README, BENCHMARKS, distribution.md | demonstrated | `maintainer testing notes (not in this repo)/REPORT-ab-evidence.md`, artifacts in `ab-evidence/`. | See confirmation bias section. Single attempt per side, proxies, unequal rules, stopped-early baseline. |
| 33 | One-constant mutant grades 960 of 1200, grader can fail | README | demonstrated | `maintainer testing notes (not in this repo)/REPORT-ab-evidence.md` card 4. | Proves the grader detects that mutant. It does not prove grid completeness; the price floor was unreachable and untested. |
| 34 | JsDeObsBench hardest configs 720 of 720 on both, 120 programs each | README, BENCHMARKS, SKILL, distribution.md | demonstrated | `maintainer testing notes (not in this repo)/REPORT-jsdeobs-large.md`, raw results in `sandbox-run/out-js-large/results.json`. | See confirmation bias section. Weak generic-input gate, shuffled control matched 350 of 360, official evaluator not run. This is no-observed-breakage by webcrack, not a Stormbreaker leaderboard score. |
| 35 | Real-time fresh sample, 4 protectors, 237 of 237 per artifact | README, BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/realtime/REPORT-realtime.md`: 237-case grid, mutant matched 105 of 237. | Report lists 5 artifact variants across 4 protector families, analyst authored the sample, checksum internals partial for js-confuser and PyArmor. 237 of 237 is artifact behavior preservation plus recovery grading as defined there, not full recovery of every internal. |
| 36 | AgentRE-Bench full method 1.0000 main, bonus 0.1417 | README, BENCHMARKS, SKILL, distribution.md | demonstrated | `maintainer testing notes (not in this repo)/REPORT-agentre-full.md`, artifacts in `sandbox-run/out-agentre-full/`. | See confirmation bias section. Public samples, scorer-tuned, legacy scorer, not blind. Full method overstates it; it is a tuned static extractor. |
| 37 | State machine adversarial grid 1482 of 1482 | README, BENCHMARKS | demonstrated | `maintainer testing notes (not in this repo)/REPORT-native.md` v2 grid, naive oracle differed on 118 cases. | Own sample, behavior equivalence over the grid, not proof over all inputs. |
| 38 | VM variants plus fake dispatcher 557 of 557, fake rejected 0 of 18 vs 18 of 18 | README, BENCHMARKS | demonstrated | `maintainer testing notes (not in this repo)/REPORT-loop-benchmarks.md`, evidence in `loop/vm/`. | Own Python VM, readable handlers, same-author template, one clamp inferred and unverified. Keep those limits. |
| 39 | Blind analyst exact, held-out 6000 of 6000, boundary 4096 of 4096 | README, BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-real-gaps.md`. | See confirmation bias section. 5,353 of 6,000 held-out cases were invalid inputs. Valid-only was 647 of 647. Hand-built protection, same model family. |
| 40 | BLA bankrupt JS, Python, WASM exact recovery | README, BENCHMARKS, CHANGELOG | documented-only | JS exact and WASM grouping have reports above. The combined JS, Python, WASM claim rests on SKILL server test evidence with no matching raw report located in the testing folder for the Python part. | Split the claim by format and cite the report for each, or downgrade Python to documented. |
| 41 | Native stripped, UPX double packed, 300 of 300 adversarial | README, BENCHMARKS | unsupported | `maintainer testing notes (not in this repo)/REPORT-native.md`: double-packed variant graded on a 126 of 126 subset. The 300 of 300 grid was the v1 reconstruction against plain baseline. UPX v2 graded 1482 of 1482. No 300 of 300 double-pack run is in the report. | Correct to the run that exists: double pack 126 of 126 subset, or rerun at 300 and publish the report. |
| 42 | Fresh random-constant suite 300 of 300, negative control failed 15 of 60 | README, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-benchmarks.md` section 7. | Template structure was known to the analyst. README states template contamination; keep it. |
| 43 | Custom bytecode VM constants in 5 oracle queries, I/O equivalence, full lifting priced not done | README, SKILL | demonstrated | `maintainer testing notes (not in this repo)/v2/REPORT-v2-hard.md`. | Honest as stated. Keep priced, not done. |
| 44 | js-confuser maximum logic by probing, checksum partial, inner readability not recovered | README | demonstrated | `maintainer testing notes (not in this repo)/REPORT-web.md` and `realtime/REPORT-realtime.md`. | Stale in one respect: later witness work captured inner source. Readability still partial. Update wording to match BENCHMARKS. |
| 45 | BLA bankrupt exact, decoy ratio up to 86.2 percent | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-benchmarks.md`: 152 functions, 131 never called, 86.2 percent. | One JS sample at bankrupt intensity. Up to needs that scope. |
| 46 | Integrity-as-key reconstruction 54 of 54, patch 0 of 54 | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-loop2.md`, harness in `loop2/test.cjs`. | Own reconstruction of a vendor-described pattern, not a PrimeVeil artifact. Grid of 54 is small. |
| 47 | Exception-dispatch reconstruction 2000 of 2000 | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-loop3.md`. | Literal sentinels made static extraction easy. Computed sentinels and .NET filters were researched, not tested. |
| 48 | js-confuser witness inner source captured, differential exposed | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/improve/REPORT-improve.md`: 88,630-byte inner source captured, inner coverage 83 functions. | Captured source is still obfuscated. Do not let witness closed imply readability solved. |
| 49 | SQLite trap exact, differential 600 of 600, mutant 0 of 600 | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-absorb-best.md`, artifacts in `absorb-best/`. | Own trap database. Keep scope. |
| 50 | Firmware inflated header 4 GB declared vs 13 KB actual rejected, config exact | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-absorb-best.md`, artifact `absorb-best/fw.bin`. | Own sample. Header validation only, not firmware recovery in general. |
| 51 | Sealed decrypt-at-call oracle rate exact, differential 500 of 500 | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-absorb-best.md`. | Own sealed-function sample. Key recovery not claimed; keep it that way. |
| 52 | Java ProGuard 7.7.0 reconstruction 400 of 400, constant pool leaks | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-toolchains.md`. | Own sample, ProGuard renaming only, no R8 Android, no string encryption. |
| 53 | Go garble literals and tiny reconstruction 400 of 400, keys and doubles leak | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-toolchains.md`. | Own sample, no seed variation tested. |
| 54 | .NET IL obfuscation style reconstruction 400 of 400, XOR strings, IL doubles plaintext | BENCHMARKS, SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-toolchains.md`. Obfuscar install failed, so the sample was manual IL-style obfuscation. | BENCHMARKS labels it manual. Keep that label everywhere; it is not a ConfuserEx or Obfuscar result. |
| 55 | BLA showcase 16 of 16 | SKILL benchmark standing | demonstrated | `maintainer testing notes (not in this repo)/REPORT-benchmarks.md`: 16 fixture checks pass, amplification modeled by BLA. | Fixture checks prove hardened artifacts still work. They do not prove agent cost. Modeled multipliers must stay labeled modeled. |
| 56 | Server test evidence: JS 530 B to 188 KB, 155 functions, 129 never called; Python plus WASM 841 B to 6.6 MB, exports 2 to 252, grouped correctly, zero outputs changed | SKILL | documented-only | No matching raw report was located under `maintainer testing notes (not in this repo)/` for these exact figures. The WASM figure also differs from the 253-export native report, suggesting a different sample. | Publish the report or remove the figures. Do not present as measured without a citable artifact. |
| 57 | Budgets: probe timeout 5 s, grid 200 plus cases, raw read cap 200 lines, names truncated to 48 chars | SKILL | theoretical | Defaults are stated without validation that they are optimal or sufficient. The 200-case grid is below several grids actually used. | Label as defaults. Do not imply measured optimality. |

### Paper, vendor, and catalog numbers

| # | Claim | Location | Status | Evidence | Limit or correction needed |
|---:|---|---|---|---|---|
| 58 | Paper ceilings: Tigress virtualized 78.8 percent, SRE-Bench full solve 31.5 percent, frontier reconstruction up to 91.7 percent, token swing 59.7 percent | README, BENCHMARKS, SKILL | documented-only | `references/research-papers-llm-era.md` A3 and C1, paper-reported, not reproduced. SKILL labels them paper-reported. | Keep the paper label in every surface, including chart captions and launch copy. Never place beside own scores without the label. |
| 59 | Classic results: Loki synthesis cut to 19 percent, CaDeCFF success 39.77 to 99.62 percent, symbolic devirtualization 920 of 920 Tigress binaries | SKILL paper-backed rules | documented-only | `references/research-papers-classic.md` entries 4.22, 2.8, 4.19. | Paper-reported. Ranges need their original conditions; do not quote the top of a range alone. |
| 60 | Acoda refusal or misinterpretation up to 70 percent across 7 LLMs | SKILL | documented-only | `references/research-papers-llm-era.md` A1. | Up to is a maximum across settings. Keep up to and the model count. |
| 61 | Direct inference often matches or beats restored code, strong models keep about 90 percent Pass@1, restoration degrades succeeding cases | SKILL | documented-only | `references/research-papers-llm-era.md` A2. | Paper conditions: specific models, languages, and obfuscators. Do not generalize to all protected code. |
| 62 | Failure predictable at 0.866 balanced accuracy, resistance in monolithic conditional-dense functions | SKILL | documented-only | `references/research-papers-llm-era.md` A4. | Classifier result on one dataset. Triage heuristic, not a law. |
| 63 | LLMs simplify 1.72x better than rule tools but fail execution 37.4 percent on average | SKILL | documented-only | `references/research-papers-llm-era.md` C2, JsDeObsBench paper. | Different method and gate from the local webcrack run. Not a head-to-head score; the local report says this and public copy must too. |
| 64 | Comment injection 77.4 to 92.3 percent vulnerable vs 1.7 to 5.1 percent benign; delegation 171 of 286 vs 9 of 285 scoped | SKILL | documented-only | `references/research-papers-llm-era.md` E2 and E5. | Paper conditions and model sets apply. Keep ranges whole. |
| 65 | Exact name recovery peaks at 16.42 percent | SKILL | documented-only | `references/research-papers-llm-era.md` A9. | Peak under studied context settings. Supports rename-by-behavior, not a universal ceiling. |
| 66 | Embeddings and behavior fingerprints beat LLM judgment by up to 20 points on hard sets | SKILL | documented-only | `references/research-papers-llm-era.md` D1 and D2. | Up to, dataset dependent. Keep both qualifiers. |
| 67 | Sponge examples raise cost about 30x, ThinkTrap cuts throughput to 1 percent | SKILL | documented-only | `references/research-papers-llm-era.md` F1 and F2. | Attack demonstrations, not measured cost on Stormbreaker samples. |
| 68 | BLA modeled amplification 1293.6x vs independent measurement 1.86x to 3.58x | SKILL | documented-only | Modeled figure is in `maintainer testing notes (not in this repo)/REPORT-benchmarks.md`. The independent measurement range is cited there and in SKILL without a located raw report for the range itself. | Publish the measurement artifact or downgrade the range to an internal estimate. |
| 69 | Papers round 2 results: Pushan complete CFG, Chisel 86 percent, YARA 94 techniques in 9 categories, ProbeGen disproved 18 percent | SKILL | documented-only | Summarized in SKILL only. These papers are not in `references/`, so a reader cannot check them from the repo. | Add catalog entries with URLs or remove the numbers. |
| 70 | Papers round 2 is 15 beyond the cataloged 71 | SKILL | unsupported | Base count is 72 entries, round 2 names about 7 items, BENCHMARKS says 12 new papers. | Remove the count until the catalog is merged and deduplicated. |
| 71 | Compiler optimization shrinks over half of MBA expressions; compile-only repair near-total compilation, under half re-executable; debuggers counter about 27 percent of anti-debugging techniques | SKILL field notes | documented-only | No source is named in SKILL and no matching reference entry was located. | Cite the source in place or remove the numbers. |
| 72 | BLA 3.13 and 3.14 counters, tarpit seed enumeration dead at 28 bits, REA attacker model budget-aware and retry-guided | SKILL field notes | documented-only | Version-specific vendor and competitor behavior, recorded without a citable artifact in the repo. | Date and source these, or they rot silently on the next release. |
| 73 | Papers and tools tested: e-graph MBA, per-API timing virtualization, identifier quarantine 6 of 6, redacted mirror, rolling bytecode | SKILL field notes | documented-only | `maintainer testing notes (not in this repo)/REPORT-long-loop.md` summarizes own-sample tests. Full artifacts for each were not located. | Link artifacts or label as summary-level. |

### Lessons, generalisations, and plans

| # | Claim | Location | Status | Evidence | Limit or correction needed |
|---:|---|---|---|---|---|
| 74 | Failure lessons: single-probe alias grouping misclassifies, 2 of 4 XOR strings leaked, UPX one-command unpack, memfd leaked to strace, MBA bug 7004 vs 7000 | SKILL, BENCHMARKS context | demonstrated | `maintainer testing notes (not in this repo)/REPORT-native.md` and `FAILURES.md`. | Own samples. Lessons are sound; scope them. |
| 75 | Floats 0.18 and 1.21 leaked at maximum settings; double-invalid failure 248 of 5280 | SKILL | demonstrated | `maintainer testing notes (not in this repo)/v2/REPORT-v2-hard.md`. | One protector and sample. Per-literal-type grep is the transferable rule. |
| 76 | Native hardening trigger plaintext, score 68, two probes recovered formula | SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-benchmarks.md` native section. | BLA native sample only. Do not generalize to commercial virtualizers, which are untested here. |
| 77 | Web lessons: debug tax 3 s per query, 130 probes 399 s, js-confuser defeated webcrack and coverage, BLA 141 of 180 never called, checksum density about 1 of 97, .pyc not protection | SKILL | demonstrated | `maintainer testing notes (not in this repo)/REPORT-web.md`. | Own sample, analyst authored. Best static hiding and similar superlatives stay scoped to this track. |
| 78 | Real-time lessons: oracle recovery 0.91 s with 10,000 probes at 118.4x blowup, coverage 33 of 176, floats leak at 1,392x, 2.88 MB artifact never read raw | SKILL | demonstrated | `maintainer testing notes (not in this repo)/realtime/REPORT-realtime.md`. | Analyst authored, not blind. Token discipline held is a process observation, not a measured token saving. |
| 79 | Long-loop failure fixes: computed sentinel 12.6 percent to 16000 of 16000 with epoch, non-linear checksum 97 of 2000 random vs 500 of 500 structured, stateful decoder, t-way narrow rule | SKILL field notes | demonstrated | `maintainer testing notes (not in this repo)/REPORT-long-loop.md`, same-author constructed samples. | Adversarial thresholds chosen by the tester. Wild prevalence unmeasured, as the report states. |
| 80 | Executable pipeline upgrades: CDP coverage polling 100 to 250 ms, checksum sweep promotion on 100 plus held-out payloads, proof tiers, fail-closed gating | SKILL | theoretical | These are prescribed upgrades. The repo ships `scripts/coverage-summary.py` and `scripts/check-frontmatter.py`; no shipped pipeline implements the full list, and no test report covers the list as a whole. | Label as prescribed, not implemented or measured. |
| 81 | Integrity-as-key and exception-dispatch counters as general methods | SKILL | theoretical | Own-sample demonstrations are rows 46 and 47. Generalisation to real protectors, computed sentinels, and .NET filters is untested. | Keep the own-sample label on the general sections. |
| 82 | Capture points for .NET, Kotlin metadata, Flutter object pool; Unity decoy ranking; point-function pivot | SKILL field notes | theoretical | No test report for these formats was located. Mobile and RASP coverage is thinner than JS, Python, WASM, and native. | Label as untested guidance. Do not count toward format coverage claims. |
| 83 | Open failures: AgentRE bonus 0.1417, blind score unproven, PyArmor bytecode, non-linear checksum, js-confuser readability, server-relocated logic | BENCHMARKS, README | documented-only | Consistent with the reports above. This is the strongest credibility section in the repo. | Keep it, and mirror it in README at the same prominence as the wins. |
| 84 | Next runnable: CREBench, DecBench, official JsDeObsBench evaluator, AgentRE PE plus vocabulary mapping | BENCHMARKS, SKILL | theoretical | Plan only. None has run. | Label as plan with no implied score. |
| 85 | Changelog: 11 format playbooks and 17 format playbooks on 2026-12-28 | CHANGELOG | unsupported | Both numbers appear for the same date. Verified count is 11 playbooks plus field notes, 15 topics. | Correct the changelog entry. A changelog that contradicts itself on a headline count damages every other number. |
| 86 | Manual install for every agent; works with Muse, Codex, Cursor, OpenCode, skills.sh agents, anything else | README, CHANGELOG | documented-only | Installer logic simulated for 5 directories. No real install in any agent, and no skills.sh listing, has happened yet per distribution.md. | Say install routes provided, not verified in every agent. |
| 87 | One install command, no runtime dependency | README | theoretical | The skill text has no runtime dependency. Using it needs an agent, plus tools such as Node, coverage, deobfuscators, and sandboxes that the skill directs the agent to run. | Say no skill runtime dependency; analysis tools are external. |
| 88 | New shields ship weekly, catalog chases them, catalog maintained against current releases | README | unsupported | The repo is one day old at audit date. No release cadence, update log, or freshness check per catalog entry exists. Several catalog entries already lag the long-loop finds. | Remove weekly and maintained claims until a cadence exists and is visible. |

## Confirmation bias analysis

Four headline numbers need their sample design stated wherever they
appear. None is fabricated. Each supports less than its headline form.

### A/B: 1200 of 1200 vs 491 of 1200

Evidence: `maintainer testing notes (not in this repo)/REPORT-ab-evidence.md`
and `ab-evidence/` artifacts.

What it can support: on one fresh own sample, javascript-obfuscator high,
1,806 B to 28,136 B, a method using execution, decoder oracle, coverage,
and differential proof recovered exact logic including RC4 strings,
while naive static reading recovered every numeric constant and guessed
the encrypted vocabulary wrong. The grader can fail: mutant 960 of 1200.

What it cannot support:

- A general skill effect size. One sample, one protector, one attempt per
  side. No repetition, no variance, no second sample.
- A fair baseline. Attempt A was banned from execution and deobfuscators,
  stopped early at 38 s of an 8-minute box, and is labeled a proxy because
  OpenCode was not installed. A baseline allowed webcrack would likely
  score far higher; the web track recovered the same protector class
  fully with webcrack. The 491 measures the ban as much as the absence
  of the skill.
- A speed or cost win. With-skill took 182 s vs 38 s, and read 35,860
  skill bytes, which outweighed the protected-text saving on this small
  artifact. Token figures are bytes divided by 4 estimates.
- Completeness. The price floor was unreachable in the input space, so
  1200 of 1200 never tested it. The winning reconstruction omitted it.

Required wording: one sample, one attempt per side, static-only baseline
stopped early, skill slower and exact, baseline faster and wrong on
encrypted strings.

### Blind analyst: 6000 of 6000

Evidence: `maintainer testing notes (not in this repo)/REPORT-real-gaps.md`.

What it can support: a blind analyst agent, given only the skill and a
fresh hand-built protected sample, recovered every key, constant, and
error string, graded exact on valid-only 647 of 647, boundary sweep
4096 of 4096, and self-test 9080 of 9080, with a mutant control that
mismatched 2030 of 6900 valid cases. This closes never-blind for method.

What it cannot support:

- The headline denominator. 5,353 of 6,000 held-out cases, 89 percent,
  were invalid inputs. Error-path agreement inflates the pass rate.
  The defensible numbers are valid-only 647 of 647 and boundary
  4096 of 4096, and they should lead.
- Commercial protector strength. Protection was hand-built: XOR constants
  and strings, 60 decoys, flattened dispatch. Checksum coefficients were
  plaintext in the dispatch slice. No VMProtect, Themida, DexGuard, or
  commercial VM sample has been tested blind.
- Analyst independence. Same model family as the skill authors, one run.

Required wording: blind on a hand-built sample, valid-only and boundary
numbers first, invalid share stated.

### JsDeObsBench: 720 of 720 on both hardest configs

Evidence: `maintainer testing notes (not in this repo)/REPORT-jsdeobs-large.md`.

What it can support: webcrack, the AST engine the skill routes to, never
crashed, never timed out, and broke no observable behavior on 6 generic
stdin payloads across 240 stride-sampled programs from the two hardest
configs. Median deobfuscated size 1.28x to 1.40x original.

What it cannot support:

- Semantic equivalence. The shuffled-pairing negative control matched
  350 of 360 runs, 97.2 percent, because generic inputs make most CodeNet
  programs print identical empty or error output. A gate that passes
  wrong programs at 97 percent cannot certify right ones at 100 percent.
- A benchmark score. The official evaluator was not run, no similarity
  or complexity metrics were measured, identifiers remain obfuscated,
  and 240 of 36,260 programs were sampled.
- A Stormbreaker result as distinct from webcrack. The pipeline was
  webcrack plus an execution gate, with no model rewriting. Credit
  belongs to the engine; the skill contribution is routing and gating.
- Superiority over LLMs. The paper 37.4 percent execution failure used
  a different method and gate. The local report states this; launch copy
  must not drop it.

Required wording: no observed breakage on generic inputs, official
evaluator not run, negative control weak at 350 of 360.

### AgentRE-Bench: 1.0000 main, bonus 0.1417

Evidence: `maintainer testing notes (not in this repo)/REPORT-agentre-full.md`.

What it can support: a deterministic static extractor, iterated against
scorer feedback, can extract the scored indicators and technique labels
for all 12 public ELF levels under the legacy scorer, up from a 0.5728
pre-pass baseline. Decoder-oracle and sockaddr-pattern routes closed
specific misses.

What it cannot support:

- Blind discovery. Samples and ground truths are public, rules were tuned
  across iterations against scorer feedback on these same levels, and
  technique vocabulary was mapped to the scorer taxonomy. That is
  fitting to the test, disclosed in the report and required in public.
- Current benchmark standing. The legacy scorer was used for baseline
  comparability. Scores are not comparable with the current published
  scorer or leaderboard.
- Full method. Samples were never executed. There was no agent, no tool
  budget, no dynamic witness beyond decoder attempts. The bonus level
  scored 0.1417 with a wrong C2 claim, which bounds the method.
- General RE capability. Twelve small ELF levels with a known taxonomy
  do not measure performance on real protected binaries.

Required wording: scorer-tuned extractor on public samples, legacy
scorer, not blind, bonus 0.1417.

### Cross-cutting bias pattern

The same four weaknesses recur: own or public samples, single runs,
grader or gate strength weaker than the headline denominator, and
baselines or denominators chosen in ways that flatter the result.
The reports disclose all of this. The failure is that README headlines,
chart, and launch drafts carry the number without the disclosure at
equal prominence. Fix the surfaces, not the experiments.

## Prior art and actual contribution

Execution-first analysis, coverage as a witness, dynamic and
sink-backward slicing, decoder oracles, program synthesis from I/O,
multi-profile differential evidence, and differential testing are
established research and practice, not Stormbreaker inventions.
The repo catalog itself proves this:

- Sink-backward slicing from observable behavior: Coogan et al. 2011,
  Yadegari et al. 2015, in `references/research-papers-classic.md`
  entries 4.17 and 4.18.
- Taint-guided trace simplification and CFG reconstruction:
  Yadegari et al. 2015, entry 4.18.
- Coverage diffing to detect analyst-aware behavior: Musch and Johns
  2021, entry 6.28.
- Synthesis from I/O oracles: Syntia 2017 and QSynth 2020, entries
  5.24 and 5.25.
- Symbolic and concolic counters, MBA simplification stacks, unpacking
  by write-then-execute, and cost accounting: Banescu 2016 and 2017,
  SiMBA 2022, GAMBA 2023, Renovo 2007, Collberg 1997, entries 1.6,
  1.7, 3.14, 3.15, 8.33, 1.1.
- Agent-skill packaging of the same counter-method predates this repo:
  rea-anti-evasion already specifies preflight sanitization, dynamic
  witness correlation, targeted deobfuscation, and behavioral
  verification against BLA-class shields. deobf and hack-skills already
  specify symptom routing and context-budget discipline. REAShield and
  related defensive skills already specify before and after scoring
  against a real opposing agent with negative controls. SKILL
  acknowledges each of these; README must not contradict that.
- Differential grading with negative controls is standard testing
  practice applied here to reconstructions. The discipline is valuable.
  It is not novel.

Honest contribution, on current evidence:

1. Packaging and routing: one skill that routes by symptom and mechanism
   across formats, with budgets, stage order, and stop rules, instead
   of per-format collections the agent must assemble itself.
2. Proof discipline as a default: differential grading, negative
   controls, valid-only reporting, modeled vs measured labeling, and
   published failures, applied consistently across its own tests.
3. Catalog synthesis: reference files that map tools, skills, and papers
   to mechanism primitives with counter-techniques, subject to the
   count corrections above.
4. Empirical field notes from own-sample testing, including specific
   routes that are useful even if not proven novel: inspector-protocol
   coverage against debug-protection hangs, PyArmor runpy snapshot
   constants, Function-constructor witness capture, structured linear
   checksum probing, fake-dispatcher patch witness, integrity-as-key
   detection by trivial patch, and exception-dispatch set difference.
   No novelty search against the literature was located for these, so
   claim them as measured notes, not discoveries.
5. Honest ceilings stated in the skill: server-relocated logic, VM
   lifting cost, white-box limits, and partial-recovery naming.

That is a defensible contribution. It does not need originality claims
for execution, coverage, slicing, oracles, or differential testing,
and those claims would not survive a knowledgeable reader.

## Exact phrases to remove or qualify

Remove outright:

- "The anti-obfuscation agent skill" (README)
- "proves every reconstruction with differential tests" (README)
- "Every protection tool maps to one of fifteen primitives, each with a
  counter and a stop condition" (README)
- "158 cataloged tools and skills" and "each verified or labeled claim"
  (README)
- "86 papers absorbed" and "each turned into a decision rule" (README)
- "17 format playbooks" (README, CHANGELOG)
- "Differential grading and negative controls on every run" (README)
- "new shields ship weekly" and "the catalog is maintained against
  current releases" (README)
- "Every benchmark tested" (BENCHMARKS) and "every measured result with
  limits" (README repository layout)
- "Every number in the repo is measured on samples we own"
  (distribution.md launch draft)
- "Measured, not claimed" as a launch headline while counts and paper
  numbers remain in the repo (distribution.md)

Qualify with scope in the same sentence:

- "Evidence-backed anti-obfuscation" (README hero, marketplace.json):
  name the evidence class, own samples and public subsets.
- "Recover real logic from protected code without reading the decoys"
  (README): method claim, partial recovery exists.
- "Manual install for every agent" and "install script for every agent"
  (README, CHANGELOG): routes provided, simulated, not verified in
  every agent, npx route not yet executed.
- "Any agent that reads SKILL.md. One install command, no runtime
  dependency" (README): analysis tools are external dependencies.
- "Best static hiding tested, zero leaks" (README): scoped to tested
  protectors and sample, bytecode internals still armored.
- "Exact recovery" for the WASM showcase (README): behavior grouping
  on probe inputs, not source recovery.
- "brutal testing" (README, SKILL): define it once as hardest settings,
  negative controls, deterministic grading, or drop the adjective.
- "hardest configs" for JsDeObsBench (README, BENCHMARKS): name the two
  configs and the weak gate; do not imply a benchmark score.
- "full method" for AgentRE-Bench (README, BENCHMARKS, SKILL):
  scorer-tuned static extractor, legacy scorer, not blind.
- "blind analyst" (README, BENCHMARKS): hand-built protection, same
  model family, invalid-heavy held-out grid.
- "usually answer the real question" for VM oracle pricing (README FAQ):
  no frequency evidence.
- "Differentiation is measured multi-format testing, not claims"
  (SKILL): self-assessment until a shared-sample comparison exists.
- "Benchmark to beat: rea-anti-evasion" framing (SKILL): keep the
  attribution, drop the implication that it has been beaten.

## Minimum correction set

1. Fix counts: 72 paper entries or recount, 34 skill entries, 46 web
   rows, 69 native rows, 11 playbooks plus field notes. Remove 86,
   158, 45, 44, and 17 until a deduplicated recount is published.
2. Correct the UPX double-pack number to the run that exists.
3. Carry limits at headline prominence for the A/B, blind, JsDeObsBench,
   and AgentRE numbers, on README, chart, and launch copy alike.
4. Replace originality and universality wording with the packaging,
   routing, proof-discipline, and catalog-synthesis contribution above.
5. Publish or remove evidence for SKILL server-test figures and the
   modeled-vs-measured token range.

## Post-audit additions, 28 Dec 2026

- JsDeObsBench official evaluator small sample: syntax 60/60, execution
  59/60, shuffled control 0/60. Unofficial, not leaderboard.
- Harder own VM 3003/3003, server-relocated ceiling, PyArmor monitoring
  26/26, non-linear checksum 5000/5000, js-confuser simplification,
  parameter-blind 397/400. All own-sample with limits in BENCHMARKS.md.
- AgentRE bonus 0.1417 remains open.
