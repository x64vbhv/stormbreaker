# Stormbreaker

**Recover real logic from protected code. By execution, not by reading decoys.**

Modern code protection is built to blind automated analysis: decoy functions,
honey source maps, giant identifiers, token-budget tar pits, prompt bait in
comments, control-flow flattening, MBA arithmetic, string encoding, packing,
virtualization. A reader, human or LLM, drowns in text that was never meant to
run.

Stormbreaker is an agent skill that refuses to read first. It executes,
measures coverage, slices backwards from sinks, treats decoders as oracles,
fingerprints behavior instead of trusting names, and proves every
reconstruction with differential tests.

## Why it exists

Protection tools now market themselves against AI reverse-engineering agents.
Blind LLM Agents (BLA), AREA, REAShield, VeilCC and dozens more harden shipped
artifacts with decoys and budget exhaustion. Stormbreaker is the counter-skill,
built from a full public catalog:

- about 45 agent skills, defensive and opposing
- 44 web, Electron, WASM and Python protection tools
- 69 native, mobile, Java, .NET and Go tools
- 71 research papers, classic obfuscation theory to LLM-era benchmarks

Everything is organized by **15 mechanism primitives**, not by brand, because
brands change and mechanisms repeat.

## The method

1. Scope, authorization, baseline behavior, named questions
2. Deterministic pre-pass: strip comments and hidden text, substitute bait
   identifiers, truncate giant names, summarize locally
3. Black-box behavior map over an adversarial input grid
4. Coverage and differential coverage to find code that actually decides
5. Sink-backward slicing: keep what affects outputs, discard the rest
6. Decoder oracles and constant folding instead of solving opaque math by eye
7. Unpack, deflatten, decompile only the surviving slice
8. VM and white-box work last, only if the question requires it
9. Reconstruction proven by differential tests with negative controls
10. Feedback loop: every failure recorded, fixed into the skill

## Measured results

Brutal testing on our own samples, differential-graded, 28 Dec 2026:

| Target | Result |
|---|---|
| JS + BLA bankrupt | exact recovery |
| Python + BLA | exact recovery |
| WASM + BLA, 552 B to 6.88 MB, 253 exports | exact, aliases grouped by signature |
| Native O3 stripped | 300/300 adversarial cases |
| UPX best LZMA, double packed | exact, one-command unpack |
| State machine, error paths | 1482/1482 cases |

Paper-reported ceilings we are working against, not our scores: Tigress
virtualized reconstruction 78.8 percent, JsDeObsBench execution pass 62.6
percent average, SRE-Bench full solve 31.5 percent for the strongest frontier
agent. Those gaps drive the current roadmap.

## Honest ceilings

- Server-relocated logic is not in the client. Protocol analysis is the limit.
- Full VM lifting and white-box crypto are routinely uneconomic. Black-box or
  I/O equivalence is often the correct deliverable.
- No recovery claim without differential tests. Vendor numbers stay claims
  until reproduced.

## Repository layout

- `skill/` the Stormbreaker skill: SKILL.md, references, scripts
- `CATALOG.md` research catalog summary
- `FAILURES.md` testing failures and their fixes
- `CHANGELOG.md` version history

## Scope and ethics

Use Stormbreaker only on artifacts you own or are authorized to test: your own
code, scoped security engagements, CTF and crackme challenges, open-source
artifacts, and malware analysis in an isolated sandbox. It is a defensive
research and audit tool. Do not use it to clone other people's products, bypass
licensing or entitlement checks, or extract other people's secrets.

## Status

Active development. Work lands as commits and edits; there are no versioned
releases until a stable release is ready. Weak-benchmark fixes for
virtualization, anti-analysis mechanisms, and JS execution correctness are
the current focus.

## License

MIT. See [LICENSE](LICENSE).
