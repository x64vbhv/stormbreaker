# Stormbreaker testing failures log, 28 Dec 2026

Recorded and fixed into the skill same day, per Vaibhav's order.

1. WASM alias probe misclassification (track C, also earlier test): single-probe
   grouping misclassified exports. Fix: full signature vectors over a fixed
   adversarial input grid, mandatory. Folded into SKILL.md.
2. Hand-obfuscated XOR strings leaked 2 of 4 tier strings: compiler constant
   folding defeated source-level encoding. Fix: verify strings in the compiled
   artifact, never trust source-level encoding claims. Folded into SKILL.md.
3. UPX best LZMA hid strings only until `upx -d`, one command restored all.
   Fix: unpack attempt is step one for any packed artifact. Folded in.
4. XOR memfd packer leaked fully to strace write-then-execute. Fix: strace or
   equivalent syscall trace is a first-class pre-pass for native. Folded in.
5. Own MBA reconstruction bug, 7004 vs 7000, caught by differential grading.
   Fix: negative control mandatory in every grading run; grader must be proven
   able to fail. Folded in.
6. Giant WASM export names dumped whole in earlier test, token trap hit by us.
   Fix already in skill: truncate names to 48 chars, hash or record length.
7. Single-run Python coverage weak because decoys run at import (73.8 percent
   lines executed). Fix already in skill: differential coverage required.

8. Anti-analysis sample poisoned coverage-instrumented outputs 64/64 with
   self-consistent decoy checksums. Fix: multi-profile differential mandatory
   before trusting instrumentation evidence. Folded into skill.
9. VM sample: zero constants plaintext, internals not statically recoverable,
   oracle recovered constants in 5 queries. Fix: oracle-first pricing, I/O
   equivalence named as deliverable. Folded into skill.
10. javascript-obfuscator maximum leaked floats plaintext. Fix: per-literal
    type leak grep. Folded into skill.
11. Error precedence failure 248/5280 on double-invalid inputs. Fix:
    double-invalid grid cases mandatory. Folded into skill.
