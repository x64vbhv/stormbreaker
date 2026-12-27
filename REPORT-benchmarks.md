# Stormbreaker major testing, Track A: public benchmarks

Date: 28 Dec 2026 IST. Brutal settings per Vaibhav's order: hardest available
setting, negative controls, fresh samples, deterministic grading, failures in full.
Authorization: own generated samples and benchmark-provided material only.
No fabricated scores. Paper and vendor numbers are labeled as such.

## Summary table

| Benchmark | Publicly runnable here | What ran | Score |
|---|---|---|---|
| BLA showcase benchmark | Yes | `bla-agents benchmark`, 16 targets, 13.4s | 16/16 fixture checks PASS; aggregate modeled token amplification 1293.6x, cost 600.3x (modeled, not measured agent) |
| SRE-Bench | No | Nothing; private programs, hosted evaluation | No score claimed |
| JsDeObsBench | Dataset public, execution blocked here | Repo cloned (631 MB), read only | No score claimed; fresh-sample substitute run instead |
| Tigress LLM reconstruction | No public artifacts found | Nothing; substitute native test run | Substitute: trigger and formula recovered exactly |
| REA showcase | Not a benchmark | Showcase page read | No score; case studies, no grader or dataset |
| AgentRE-Bench (substitute candidate) | Repo public, execution blocked here | Cloned (79 MB), read only | No score claimed |
| Fresh brutal substitute suite | Yes, own samples | BLA bankrupt JS + native ELF, blind recovery | JS reconstruction 300/300 graded inputs, secret recovered; native trigger recovered; negative controls behaved |

## 1. BLA showcase benchmark: RUN

Command: `bla-agents benchmark` (v3.14.0, already installed), 13.4 seconds,
exit 0, output saved in `benchmarks/bla-benchmark.txt`.

- 16 targets: JS, Electron ASAR, WASM, native ELF, SQLite, Safetensors, DEX,
  plist, .NET DLL, BEAM, EVM, PCAP, PTX, GGUF and more.
- All 16 fixture execution/query/structural checks PASS.
- Exposure score drops from 81-98/100 before BLA to 2-9/100 after.
- Modeled token amplification per target 105.6x to 4817.7x; aggregate 1293.6x
  tokens, 600.3x cost.

Brutal caveat: these multipliers are BLA's internal cost model
(`token-estimator`), not a measured agent session. The fixture checks prove the
hardened artifacts still work; they do not prove an agent burns 1293x tokens.
Independent measurement earlier found 1.86x to 3.58x real token increase with
full reconstruction. Treat the headline as vendor-modeled.

Negative controls:
- Audit of fresh unhardened JS: UNPROTECTED, exposure 81/100, complete static pass.
- Audit of same file BLA-hardened: BLA_PROTECTED, exposure 2/100.
- Verify on 2 KB random garbage: error, unsupported format. It did not crash or
  falsely pass, but the error path exit code was masked by the shell pipe in this
  run, so exit-code behavior is unverified. Failure noted, not hidden.

## 2. SRE-Bench: NOT publicly runnable

Evidence: arXiv 2608.11469; Columbia DAPLab project page; Vals AI leaderboard.
19 private programs averaging 16.9K LOC, 44 in-house anti-analysis mechanisms
(over half with no public implementation), 262 instances, 1,572 deterministic
tasks. Programs, source, grader code, reference solutions and prompts are
private by design for contamination control; evaluation is hosted through the
project and Vals AI, and the linked GitHub organization showed no public
repositories in independent review. Paper result: strongest frontier agent
fully solves 31.5 percent of instances; that is their number, not ours.

Missing to run it: the binaries, tasks, grader, harness, and evaluation access.
Substitute executed: fresh native binary test in section 6 plus AgentRE-Bench
inspection in section 5. Neither is SRE-Bench and no equivalence is claimed.

## 3. JsDeObsBench: dataset public, execution blocked on this server

Evidence: CCS 2025 paper, arXiv 2506.20170, repo github.com/Ch3nYe/JsDeObsBench,
leaderboard jsdeobf.github.io. 36,260 obfuscated JS programs with ground truth
plus 4,515 malicious samples, 7 transformations plus combinations, execution
verifiable evaluators. Repo cloned shallow: 631 MB, 28,883 files, dataset
directories present including combinations and high-obf-low-perf, the hardest
settings.

Why it did not run: the cloned repository content failed this server's
execution-risk check, which prohibits running, installing, building or testing
its content. Running the dataset means executing thousands of third-party JS
programs including a malicious subset, plus installing its evaluator stack
(docker, escomplex, baseline deobfuscators). That needs Vaibhav's explicit
go-ahead in plain words, or a sandboxed route. No score claimed.

Substitute executed: fresh random-constant JS program, BLA bankrupt hardening
(harder than javascript-obfuscator combinations in size and decoy terms),
blind Stormbreaker recovery, deterministic grading. Section 6.

## 4. Tigress LLM reconstruction benchmark: artifacts not public

Evidence: arXiv 2612.05213, submitted 3 Dec 2026. 40 C programs with backdoor
functionality, 18 Tigress options singly and paired, GPT 5.5 with Ghidra and
Binary Ninja MCP, up to 91.7 percent functional reconstruction, virtualization
78.8 percent, Ghidra settings up to 59.7 percent more tokens. The arXiv page
lists no code or dataset link; no public artifact repository was found in
search. Tigress, Ghidra and Binary Ninja are also not installed on this server
(checked: no tigress, ghidra, radare2, upx binaries).

Missing to run it: the 40 programs, obfuscated binaries, grading tests, and
the decompiler MCP setup. Substitute executed: fresh stripped native C program
with hidden trigger, BLA native hardening, blind recovery. Section 6. Our
sample is far smaller than theirs; no equivalence claimed.

## 5. REA showcase: not a benchmark

Evidence: rea.tools/showcase read directly. Case studies: Aegis authenticator
APK, DownUnderCTF flag checker, DX-Ball sound pan, Notion clipboard IPC, TH04
bullet ring, RL environments. No dataset, no grader, no runnable tasks;
targets are third-party apps and games. Independent review also notes the
reconstruction showcases come from people close to the project. Useful as
technique examples, worthless as a score. REA itself is on npm as rea-agents
7.2.0, 210 MB unpacked; installing and running it against BLA-hardened own
samples is possible future work, not done in this track.

## 6. AgentRE-Bench: public, execution blocked here

Evidence: github.com/agentrebench/AgentRE-Bench, agentre-bench.ai. 23 levels,
13 Linux ELF plus 10 Windows PE as stripped/unstripped pairs, 25 tool-call
budget, deterministic scorer with false-claim penalties, best published mean
87.37/100, no full-credit attempt. Repo cloned: 79 MB, ground truths and
samples present, harness needs provider API keys and Docker tool image.

Why it did not run: same execution-risk check on cloned content; running it
means building and executing purpose-built reverse-shell, ransomware and
dropper binaries plus its scorer. That needs explicit go-ahead or sandboxing.
Also note contamination: binaries are public and may be in training data.
No score claimed.

## 7. Fresh brutal substitute suite: RUN, blind recovery

Fresh samples generated with SystemRandom constants, sealed config, analyst
worked only from hardened artifacts and behavior. Hardest setting: BLA
intensity bankrupt, the default maximum.

### JS sample

- Original 522 B to hardened 178 KB, BLA score 92, modeled tokens x5810.3.
- Coverage: 152 functions, 20 executed, 131 never called, decoy ratio 86.2%.
- Behavior probing recovered every constant: pro factor, team factor, team
  seat threshold, region and multiplier, bulk threshold and factor, gate logic.
- Secret code recovered by decoder-oracle hook on String.fromCharCode despite
  decoy alphabet strings flooding the candidate list. Candidate verified by
  execution returning secretOk true.
- Reconstruction graded deterministically on 300 random inputs: 300/300 pass,
  145.8 seconds grading (60-input subset: 60/60 in 13.8s).
- Negative control: reconstruction with one constant altered by 0.01 failed
  15/60 graded inputs. The grader catches wrong logic; passes are meaningful.

### Native ELF sample

- Stripped C program 14 KB to BLA-hardened 1.1 MB, BLA score 68, modeled
  tokens x89.0. Weakest BLA format in this suite by its own score.
- Behavior probing recovered multiplier and additive constant from two inputs.
- Hidden trigger constant sat in plain sight as a compare immediate in the
  hardened binary disassembly; strings TRIGGER and normal survived hardening.
- Trigger verified by execution on the hardened binary: exact TRIGGER output.
- Failure for BLA, honestly recorded: native hardening inflated size 79x but
  did not hide the trigger, strings, or formula from basic tools.

### Failures and limits of this track

- SRE-Bench, JsDeObsBench execution, Tigress artifacts, AgentRE-Bench execution
  all blocked or private; substitutes are smaller and self-generated, so
  contamination control rests on random constants, not private programs.
- Fresh JS template structure was known to the analyst; constants, thresholds,
  region and secret were not. A fully blind template would be harder.
- BLA benchmark multipliers are modeled, not measured. No agent token burn was
  measured in this track.
- Verify-on-garbage exit code unverified due to pipe masking.
- One JS and one native sample is a probe, not a benchmark. Claims stay scoped.
