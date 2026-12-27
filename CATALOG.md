# Stormbreaker research catalog

Date: 28 Dec 2026 IST. Research phase only; major multi-format testing is next.

## Counts

- Agent skills: about 45 distinct named skills cataloged.
  - 16 defensive BLA-like entries: 13 verified skills, 3 verified tools with
    unverified skill status.
  - 14 opposing reverse-engineering skills.
  - 2 deobfuscation collections covering 30 named sub-skills with overlap.
  - 2 skill-auditing deobfuscation skills.
- Web/WASM/Python/Electron protection tools: 44, plus 6 counter tools.
- Native/mobile/Java/.NET/Go protection tools: 69.

Full entries with URLs, mechanisms, open source versus commercial, verified
status, and authorized counter-technique are in the three research files in this
folder, also copied into the skill references.

## Defensive skills that matter most

1. blind-llm-agents (BLA, qybaihe/bla): decoys, budget exhaustion, entanglement,
   26 formats.
2. AREA (davepartner/anti-reverse-engineer-anything): removes REA assumptions,
   V8 bytecode, Electron fuses, anti-debug and anti-Frida, metadata stripping.
3. protect-shipped-code (REAShield): server relocation, sealing, WASM, graph
   starvation, measured against real REA before and after.
4. anti-rea (Norea): analyst detection, honeypot deception, CDP/REA disruption,
   server execution for real logic.
5. veil-protect (VeilCC): MBA plus honeypot decoys, ChaCha20 function sealing
   with runtime decrypt-scrub, device-bound keys.
6. unrea and anti-rea (tamkimd): scanner and orchestrator skills with REA
   measurement loops.
7. Tools with unverified skill status: ANTI-REA (polymorphic Rust VM),
   anti-rea-forge (release gate), DeRea (APK/JS hardening).

## Opposing pole and benchmark

- reverse-engineer-anything (REA, morluto/rea) is what BLA-class skills defend
  against.
- rea-anti-evasion already exists as a counter-counter skill targeting BLA,
  AREA, ANTI-REA, anti-rea-forge and DeRea. Stormbreaker must beat it by
  measured multi-format testing, not claims.
- Deobfuscation collections: yaklang/hack-skills and zeij-drive/deobf with
  symptom routing and context-budget dispatchers. Design patterns absorbed.

## Newer AI-era tools beyond BLA

AfterPack (per-build and per-request polymorphism), EntropyJS LLM Attack
Resistance (decoy call graphs, integer-identity guards), CodeMask (VM-in-VM,
runtime-derived key), PyKevlar (Python anti-LLM claims), blue-harness
(honeytokens; author names output pruning as the bypass), llvm-jutsu (constants
as hand-gesture PNGs). Vendor effectiveness numbers are mostly self-reported
and labeled as claims in the research files.

## Synthesis

Everything found reduces to 15 mechanism primitives, listed with counters in
the Stormbreaker skill. Universal counter order: deterministic pre-pass,
black-box behavior, coverage and differential coverage, sink-backward slicing,
decoder oracles, unpack, deflatten, decompile the slice, VM lifting last,
differential proof. Hardest ceilings, stated honestly: server-relocated logic
has no counter beyond protocol analysis; virtualization and white-box crypto
are routinely uneconomic to fully lift.

## Research papers, added 28 Dec 2026

- Classic: 38 papers across obfuscation theory, CFF and deflattening, MBA
  simplification, VM devirtualization, symbolic and synthesis methods,
  anti-debug, white-box crypto, packer unpacking, binary similarity.
- LLM-era: 33 papers, 2023-2026 plus one 2021 foundational exception, on LLM
  reverse engineering, anti-LLM protection, artifact prompt injection, clone
  detection, token budget attacks, and RE benchmarks.
- Paper-backed rules folded into the Stormbreaker skill. Final build kept ready;
  delivery only when Vaibhav asks, per his rule. Major multi-format testing next.
