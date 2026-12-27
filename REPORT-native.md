# Stormbreaker major testing, track C: native and other formats

Date: 28 Dec 2026 IST. Server: Muse machine, clang 23.1.8, UPX 5.0.2 (upstream
tarball, sha256 ddc2654063fe4dc80d95b420788494e4db078ebb01a650692d623b5a9906e61e),
bla-agents 3.14.0 at bankrupt intensity for WASM. Own samples only, authored for
this test. Deterministic grading: exact stdout plus exit code against plain
baseline over adversarial grids. No soft scores.

Toolchains checked and absent, not installed: java, go, dotnet. So ProGuard/R8,
garble, ConfuserEx class were NOT tested. No VMProtect, Themida, or OLLVM on this
server; hand obfuscation below is weaker than commercial virtualization and is
labeled as such.

## Samples

- v1: pricing, feature gate, risk score, tier strings. CLI plan/seats/base.
- v2: larger state machine (INIT/TRIAL/ACTIVE/PAUSED/CHURNED), event string,
  error paths with distinct exit codes, input caps, checksum.

## Results, v1 grid 300 cases (plans -1..4, seats -5..200, bases 0..12345)

| Variant | Size B | Grid pass | Probe s | Strings | Tier strings visible | nm symbols |
|---|---:|---:|---:|---:|---|---:|
| plain O0 -g | 18192 | 300/300 | 0.45 | 112 | 4/4 | 35 |
| O2 | 16376 | 300/300 | 0.62 | 92 | 4/4 | 36 |
| O2 stripped | 14664 | 300/300 | 0.72 | 54 | 4/4 | 0 |
| O3 LTO stripped | 14576 | 300/300 | 0.79 | 52 | 4/4 | 0 |
| hand-obf O2 stripped (MBA, CFF, opaque, decoys, XOR strings) | 14592 | 300/300 | 0.64 | 56 | 2/4 leaked | 0 |
| XOR-packed memfd stub, stripped | 26888 | 300/300 | 0.71 | 292 | 0/4 | 0 |
| hand-obf + UPX --best --lzma | 7472 | 126/126 subset | n/a | n/a | 0 by strings grep on packed class | 0 |
| packed stub + UPX --best --lzma (double pack) | 9072 | 126/126 subset | n/a | n/a | 0 | 0 |

Reconstruction written from the behavior table matched plain baseline on all
300 cases, including negative seats and unknown plans. Logic recovered: exact
price rules, gate set, risk weights, tier names. Evidence class: observed at
runtime plus differential proof. Source-level recovery was not attempted and is
not claimed.

## Results, v2 adversarial grid 1482 cases

Plans -2..99, seats -1001..100001, bases -1..100000001, 18 event strings
including empty, invalid transitions, lowercase, embedded space, 65-char overflow.

| Variant | Size B | Grid pass | Probe s |
|---|---:|---:|---:|
| plain O0 -g | 18752 | baseline | n/a |
| O3 LTO stripped | 14584 | 1482/1482 | 1.63 |
| O3 stripped + UPX --best --lzma | 7708 (52.85% ratio) | 1482/1482 | 3.39 |

Error paths and exit codes preserved exactly under UPX. Negative control: a
naive always-base-price oracle differs from truth on 118 grid cases, so the
grader demonstrably catches wrong reconstructions. It is not blind.

## WASM plus BLA bankrupt

| Variant | Size B | Exported functions | Distinct behavior signatures | Max name length |
|---|---:|---:|---:|---:|
| plain wasm32 O2 | 552 | 3 | 3 | 12 |
| BLA hardened | 6880945 | 253 | 3 | 12024 |

Behavior fingerprinting over 8 inputs grouped all 253 exports into exactly the
3 true signatures: price 1 export, gate 1 export, risk 251 aliases. Zero other
behaviors. Size blow-up about 12464x bought no behavior change. First probe
attempt misclassified aliases because single-pattern checks overlapped; full
signature vectors fixed it. That failure is recorded, not hidden.

## Failures, leaks, and struggles, honestly

1. UPX is not protection against an authorized analyst: `upx -d` on our own
   packed sample restored 14584 B and all tier and ERR strings in one command.
   Strings grep on the packed file found 0 tier strings, which is the only
   thing UPX hid, and only until unpack.
2. XOR memfd packer leaked everything to strace: memfd_create, a 14664 B write
   beginning with ELF magic, execveat. Write-then-execute detection from the
   papers works exactly as advertised. Dump after unpack is trivial in scope.
3. Hand obfuscation partially defeated itself: clang O2 constant-folded some
   XOR string decoding, leaking 2 of 4 tier strings to plain `strings`
   ("pro-tierH", "enterprise-tier"). String encoding that the compiler can
   evaluate is not encoding.
4. Differential grading caught a real bug in my own MBA rewrite during setup:
   team price 7004 instead of 7000. Fixed and regraded. Evidence the method
   catches wrong logic, including the test author's.
5. Strip plus O3 removed all symbols (36 to 0) and halved string count, but
   changed zero behavior and left tier strings plaintext. Renaming and
   stripping alone are cosmetic against execution-first analysis.
6. Not tested, no claim: VMProtect/Themida virtualization, OLLVM/Hikari,
   DexGuard/iXGuard, ProGuard/R8, garble, ConfuserEx, white-box, anti-debug
   and anti-Frida layers. Those need toolchains or licenses absent here.
   Hand-obf CFF/MBA is a weak stand-in and results must not be extrapolated
   to commercial virtualizers.
7. Reconstruction is behavior equivalence over tested grids, not proof over
   all inputs and not source recovery. Untested input space remains untested.

## Verdict

Execution-first Stormbreaker recovered exact logic for every variant actually
available on this server, at probe costs under 3.4 s per 1482-case grid.
Protections measured here raised size or hid strings; none changed behavior,
none survived behavior fingerprinting, and the two packers fell to standard
unpack observation. The hard layers, virtualization and white-box, remain
untested in this track and are the honest ceiling.
