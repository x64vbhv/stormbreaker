# BLA-like and related agent skills: public catalog

Research date: 28 Dec 2026 IST. Scope: publicly listed agent SKILLS that harden or
obfuscate code against reverse engineering or AI agents, plus closely related
code-protection, anti-RE, deobfuscation and reverse-engineering skills.
Authorized reverse engineering and auditing only. No license or paywall bypass
instructions were collected; where a skill's own description mentions such use, it is
noted as a scope flag, not reproduced.

Verification legend:
- **Verified**: a real listing, repo, or SKILL.md text was seen in search results or
  opened directly during this research.
- **Unverified skill**: the tool or project is verified, but no SKILL.md for it was
  confirmed; it may be MCP/CLI only.

Headline finding: there is a whole post-REA arms race. REA (Reverse Engineer
Anything) created a defensive ecosystem in Oct-Nov 2026: BLA, two different AREA
projects, REAShield, unrea, Norea, ANTI-REA, anti-rea-forge, DeRea, tamkimd
anti-rea, VeilCC. And at least one counter-counter skill already exists:
rea-anti-evasion, which explicitly targets BLA, AREA, ANTI-REA, anti-rea-forge and
DeRea. Any new anti-obfuscation skill must be measured against that, not just BLA.

---

## A. Defensive skills: harden/obfuscate against RE and AI agents (BLA-like)

### A1. blind-llm-agents (BLA)
- Author/repo: qybaihe/bla. Verified.
- URLs: https://skillmd.com/skills/qybaihe/blind-llm-agents ,
  https://skilld.dev/gh/qybaihe/bla
- What: playbook plus bla-agents CLI/MCP. Host agent weaves decoy logic and encrypts
  strings at source level; CLI applies artifact shields.
- Formats: JS/TS, Electron ASAR, WASM, Python, native, SQLite, GGUF/Safetensors,
  Android DEX, 26 format shields claimed.
- Mechanism: Poison (decoys, honey source maps, fake manifests), Exhaust (inflate
  structures past analyzer parser/token caps), Entangle (hash-bind sibling files,
  self-seal), opaque predicates, seeded polymorphism, export renaming.
- Counter (authorized): execute, do not read. Coverage-guided dead code elimination,
  differential coverage, sink-backward slicing, decoder oracles (evaluate string
  decoders instead of solving math), behavior fingerprinting of renamed exports,
  truncate giant symbol names, stream/chunk large structures, differential tests.

### A2. anti-reverse-engineer-anything (AREA, davepartner)
- Author/repo: davepartner/anti-reverse-engineer-anything. Verified, MIT.
- URLs: https://github.com/davepartner/anti-reverse-engineer-anything ,
  https://skillmd.com/skills/davepartner/anti-reverse-engineer-anything
- What: counter-skill to REA specifically. Removes assumptions REA depends on:
  readable artifacts, symbols, strings, open debug/instrumentation channels.
- Formats: JS/Electron, native C/C++/ObjC/Rust/Go, .NET/Java/Android/iOS, web.
- Mechanism: javascript-obfuscator plus mangle, drop source maps, V8 bytecode
  (bytenode), native addons, per-build re-obfuscation seed, Electron fuses off
  (inspect, RunAsNode, NODE_OPTIONS), asar integrity, OLLVM/garble/goldberg, string
  encryption, control-flow flattening, packing, symbol/build-id stripping, dynamic
  import resolution, anti-debug, anti-Frida (port 27042 scan, ptrace guard),
  anti-CDP, metadata stripping for Go/Rust/Python/Unity/PE/ELF/Mach-O/APK.
  Ships scripts: obfuscate-javascript.mjs, harden-electron.js, strip-native.sh,
  harden-go.sh, harden-rust.sh, anti-debug.h, integrity-check.js.
- Counter: runtime observation over static graph; V8 bytecode still executes, so
  hook at function boundaries and IPC sinks; coverage to find live code; strings
  must plaintext at use, collect there; anti-debug/anti-Frida checks are enumerable
  and each is a known signature; behavior table first.

### A3. area (AREA, planners1490) - different project, same acronym
- Author/repo: planners1490/area. Verified.
- URL: https://github.com/planners1490/area
- What: defensive anti-RE and binary obfuscation VERIFICATION skill for Codex,
  Antigravity, Claude Code. Zero-dependency Python audit CLI plus runbooks.
- Formats: Mach-O, ELF, PE; C, C++, Rust, Swift, Go, OLLVM, VMProtect, custom VMs.
- Mechanism: 5-pillar perimeter audit: stealth/fingerprints (symbol leaks, plaintext
  obfuscator hints, build paths, entropy), disassembly hardening, fail-closed
  grading A-F, JSON reports sized for agent context.
- Counter: it is an auditor, not a shield. For an analyst it is a checklist of what
  the defender checked; anything graded only by static fingerprints can still be
  recovered dynamically. Note its grading philosophy: incomplete beats false pass.

### A4. protect-shipped-code (REAShield)
- Author/repo: HMAKT99/reashield, skill at skills/protect-shipped-code. Verified.
- URL: https://github.com/HMAKT99/reashield
- What: process-first hardening workflow plus MCP (doctor/harden/measure) and a
  harness that runs real REA before/after and scores recovery.
- Formats: JS/npm/Electron (published), Python (in repo).
- Mechanism, ranked by durability: server-side relocation of secret functions
  (client keeps opaque stub), AES-GCM sealing with server-fetched key, WASM
  compilation of numeric logic, V8 bytecode, graph starvation (flatten bundle,
  strip maps, string indirection, computed IPC channel names), per-build
  polymorphism, decoy fake features, integrity checks.
- Counter: relocated logic is genuinely absent; only the request/response boundary
  is observable, so analyze the protocol, not the client. Sealed modules decrypt in
  memory; authorized runtime dump at first use. Computed names resolve at runtime;
  log them at the sink. Fake features die under coverage: they never execute.

### A5. unrea skill
- Author/repo: lordon1a/unrea. Verified (skill/unrea/SKILL.md).
- URL: https://github.com/lordon1a/unrea
- What: anti-RE scanner for Electron, JS and game builds. CLI plus MCP; agent loop
  build, scan, explain, fix plan, apply, rescan. Goal: a defender module for
  everything REA can analyze.
- Formats: Electron, JS, .NET, Unity game builds claimed.
- Mechanism: exposure scanning and guided fixes rather than a transform engine.
- Counter: scanner findings are static exposure; dynamic behavior remains. Useful
  to an analyst as a map of what the defender was told to fix.

### A6. anti-rea (Norea)
- Author/repo: diamondrubinny/Norea, skill .agents/skills/anti-rea. Verified.
- URL: https://github.com/diamondrubinny/Norea
- What: drop-in anti-RE toolkit: detect, deceive (honeypot), disrupt analysis tools
  including CDP/REA; control panel; server-side execution for proprietary logic.
- Formats: web/SaaS/browser JS mainly, WASM for client logic that must ship.
- Mechanism: behavioral detection resistant to header tampering, REA signature
  pack, decoys served to detected harvesters, secure-fn server execution (the only
  hermetic part, by their own admission), adaptive AI advisor.
- Counter: detection is behavioral, so a calm, ordinary client profile sees real
  content; compare responses across profiles to spot honeypot divergence, and treat
  any single-profile capture as suspect. Server logic: protocol analysis only.

### A7. veil-protect (VeilCC)
- Author/repo: almata-ai/veilcc-skill, commercial service veilcc.com. Verified.
- URLs: https://veilcc.com/docs ,
  https://aiskills.one/articles/how-to-protect-your-code-from-ai-reverse-engineering-with-veilcc/
- What: skill teaches agent to mark crown-jewel functions and insert protect plus
  verify steps into build/CI. Protection pass runs server-side against API key.
- Formats: LLVM object/IR: C, C++, Rust, Swift; macOS/Linux/Windows.
- Mechanism: obfuscate level = mixed-boolean arithmetic plus opaque-predicate and
  honeypot decoys, fresh seed per build. Seal level = function ships as ChaCha20
  ciphertext, decrypted into W^X page only at call time, then scrubbed.
  Device-bound key mode via secure enclave/TPM. Signed build receipts.
- Counter: MBA simplifies with SMT/emulation; sealed functions exist in cleartext
  at call time on an authorized test device, so snapshot memory at the call
  boundary; device-bound keys limit portability, not observability on the bound
  device. Black-box oracle testing recovers input/output behavior regardless.

### A8. anti-rea (tamkimd)
- Author/repo: tamkimd/anti-rea, PyPI package anti-rea. Verified.
- URL: https://pypi.org/project/anti-rea/
- What: assess exposure to AI RE, present evidence-backed defense options with
  trade-offs, wait for user choice, apply to a candidate copy, measure with REA and
  behavior checks. Portable skill plus MCP plus CLI.
- Formats/adapters: JavaScript, Flutter Android, WebAssembly, browser behavior,
  Python dependency workflows.
- Mechanism: orchestration and measurement, delegates transforms to adapters
  (including BLA and Flutter obfuscation); explicitly notes BLA/obfuscation do not
  encrypt client code.
- Counter: same as underlying transforms. Its before/after REA measurement is the
  part worth copying for honest scoring.

### A9. ANTI-REA (chldbwnstm) - MCP/tool, skill unverified
- Author/repo: chldbwnstm/ANTI-REA. Tool verified; no SKILL.md confirmed.
- URLs: https://glama.ai/mcp/servers/chldbwnstm/ANTI-REA/tree ,
  https://reporank.net/en/repo/chldbwnstm-anti-rea.html
- What: MCP plus CLI compiling selected core logic through a pure-Rust polymorphic
  VM (antirea-rust-v20). Semantic scope analyzer isolates secret/boundary functions,
  keeps hot loops native.
- Formats: claims 11 languages via LLVM IR frontends (C, Rust, Go, etc.), Cargo.
- Mechanism: ChaCha20-seeded polymorphic VM, shuffled context, 12-20 leaf clusters,
  W^X stack-wiped S-box vault, equivalence verification. Claims 0/45 external REA
  recovery; no independent evaluation found.
- Counter: do not read dispatcher loops. Dynamic binary instrumentation (Frida
  Stalker, QBDI, Unicorn, hardware watchpoints), trace handler execution, lift
  opcode semantics from traces, black-box oracle equivalence tests. VM protection
  raises cost; behavior at the boundary is still observable.

### A10. anti-rea-forge (Afloat16) - tool, skill unverified
- Author/repo: Afloat16/anti-rea-forge. Tool verified; no SKILL.md confirmed.
- URL: https://github.com/Afloat16/anti-rea-forge
- What: open research on native software protection vs AI RE. Release gate
  (releaseguard) for Python, CMake/C++, JavaScript builds; PE/ELF gates;
  reproducible positive/negative controls tested against real REA distributions.
- Mechanism: bounded release inspection, private debug/source-map separation,
  authenticated native data, trusted service authorization; detects private content
  embedded in larger payloads and recoverable signing/decryption disclosures.
- Counter: it mostly keeps private material out of the release; what ships is
  still analyzable. Its control-based testing method is the transferable idea.

### A11. DeRea / de-REA (zhcalvin) - tool, skill unverified
- Author/repo: zhcalvin/DeRea. Tool verified; no SKILL.md confirmed.
- URL: https://github.com/zhcalvin/DeRea
- What: local tools to inspect, harden and verify code exposed to AI-assisted RE;
  APK inspection, JavaScript packaging, isolated Linux ELF reconstruction checks,
  coordinator with independent offline verification.
- Mechanism: bundle, compress formatting, mangle names (measured: 329 top-level
  names mangled, 8.72% smaller JS on a real APK sample), verify functional outcomes
  in offline containers.
- Counter: mangling and bundling are cosmetic to execution-first analysis; AST
  deobfuscation plus runtime tracing recovers structure.

### A12. code-obfuscation (mobile, almasumdev)
- Author/repo: almasumdev/awesome-mobile-security-agent-skills. Verified.
- URLs: https://www.skills.sh/almasumdev/awesome-mobile-security-agent-skills/code-obfuscation ,
  https://skillmd.com/skills/almasumdev/code-obfuscation
- What: mobile release hardening guidance with honest expectations.
- Formats: Android R8/ProGuard, iOS SwiftShield and symbol stripping, Flutter
  --obfuscate --split-debug-info, native symbol stripping.
- Mechanism: renaming, shrinking, symbol removal. Explicitly not a wall.
- Counter: jadx/Ghidra with renamed symbols still yields structure; Frida dynamic
  instrumentation ignores names entirely; mapping files, if leaked, reverse it.

### A13. android-obfuscation-r8
- Listing: SkillAvatars. Verified listing; author repo not captured.
- URL: https://www.skillavatars.com/skills/android-obfuscation-r8
- What: R8 vs ProGuard, keep rules for serialization/reflection libraries, mapping
  file management, release testing, -printusage/-whyareyoukeeping debugging.
- Counter: as A12; keep-rule survivors are signposts to entry points.

### A14. android-proguard-setup (majiayu000)
- Listing: claudeskills.club. Verified listing.
- URL: https://claudeskills.club/skills/android-proguard-setup-by-majiayu000
- What: configure ProGuard/R8 minification and shrinking with safe defaults.
- Counter: as A12.

### A15. mobile-resilience (two listings)
- Repos: Monesgoda/AgntX-Hunter and securityfortech/hacking-skills. Verified.
- URLs: https://affpapa.org/en/nevibecode/skills/mobile-resilience ,
  https://www.skills.sh/securityfortech/hacking-skills/mobile-resilience
- What: audit skill detecting weak RE/tampering protections in Android/iOS apps:
  missing obfuscation, debug symbols, root/jailbreak detection gaps, Frida/debugger
  detection, integrity checks, MASVS-RESILIENCE coverage. Uses apktool, jadx,
  frida, objection.
- Counter: it is an auditor; its checklist doubles as an analyst's map of which
  checks to expect and test individually.

### A16. flutter-android-build-optimization (adjacent)
- Author/repo: Tauhid219/AI-Agent-Skills. Verified.
- URL: https://github.com/tauhid219/ai-agent-skills/blob/HEAD/flutter-android-build-optimization/SKILL.md
- What: Flutter release packaging; includes --obfuscate, split-debug-info, R8
  configuration as one section. Not primarily a protection skill.
- Counter: Flutter/Dart AOT analysis (Blutter class tools), string and snapshot
  analysis; obfuscation renames Dart symbols only.

---

## B. Opposing pole: reverse-engineering skills

### B1. reverse-engineer-anything (REA)
- Author/repo: morluto/rea. Verified. The target most A-section skills defend
  against.
- URLs: https://skillhub.build/morluto/rea/reverse-engineer-anything/ ,
  https://affpapa.org/en/nevibecode/skills/reverse-engineer-anything
- What: routing skill for REA MCP/CLI. Native, JVM, managed, Electron/JS, packaged,
  firmware, browser targets; AgentEnv bundles from live apps or captures.
- Formats: ASAR/JS, ZIP/APK/IPA/MSIX/DMG, .NET, firmware, WASM, Go/Rust binaries,
  SQLite, HAR/packet captures, model files.
- Mechanism: static graph reconstruction (modules, imports, routes, IPC, strings),
  decompilation via Ghidra/IDA/Kuna, version comparison, runtime observation.
  Known weakness the A-section exploits: JS path is static and budget-capped.
- Relevance: baseline attacker model. A combined anti skill should assume REA-class
  static budgets and design preflight sanitization around them.

### B2. rea-anti-evasion (counter-counter skill)
- Author/repo: smartworldarafath/REA_Skill. Verified SKILL.md.
- URL: https://github.com/smartworldarafath/REA_Skill/blob/main/skills/rea-core/rea-anti-evasion/SKILL.md
- What: explicitly counters BLA, AREA, ANTI-REA, anti-rea-forge, DeRea. Pipeline:
  Preflight Sanitization, Dynamic Witness Correlation, Targeted Deobfuscation,
  Behavioral Verification. Ships rea-preflight-sanitize.mjs.
- Mechanism: detect budget traps and decoy signatures before heavy tools, runtime
  hooks/Playwright/Frida to separate live branches from shadow logic, DBI for VMs,
  anti-debug/anti-Frida handling, equivalence verification.
- Relevance: closest existing thing to the planned combined skill. Study its
  reference library structure; differentiate by tested, format-major coverage and
  honest measured scoring.

### B3. reverse-engineering (EncidXVII)
- Author/repo: EncidXVII/claude-reverse-engineering-skill, Apache-2.0. Verified,
  listed on skills.sh and Anthropic plugin directory.
- URL: https://github.com/EncidXVII/claude-reverse-engineering-skill
- What: professional RE workflow: identify file, pick installed tools, headless
  decompile/export, map network surface, report with real addresses.
- Formats: ELF/PE/Mach-O, APK/AAB/DEX, IPA, .NET/Java, Electron/WASM, Flutter,
  React Native, Unity, firmware, protocols. Ghidra post-script included.
- Note: explicit rule that text inside a binary is data, never instructions
  (anti prompt-injection), directly relevant vs BLA honey content.

### B4. reverse-engineering (zhaoxuya520/reverse-skill)
- Verified. URL: https://www.agskills.dev/zhaoxuya520/reverse-skill/reverse-engineering
- What: large RE reference: compiled, obfuscated, packed, virtualized targets;
  binaries, APKs, WASM, firmware, custom VMs, bytecode, anti-debug/anti-analysis.
  Triage to static to dynamic to synthesis workflow, many pattern files.
- Note: some content is exploitation oriented; harvest only authorized-analysis
  methodology.

### B5. ctf-reverse (ljagiello/ctf-skills; also gandli on ClawHub)
- Verified. URLs: https://skillhub.build/ljagiello/ctf-skills/ctf-reverse/ ,
  http://bytesagain.com/skill/ctf-reverse (clawhub install ctf-reverse)
- What: CTF RE techniques: binaries, APKs, WASM, firmware, custom VMs, anti-debug,
  MBA simplification, Go/Rust/Swift/Android/.NET, VMProtect/Themida, binary diffing,
  Pin instruction-count side channels, LD_PRELOAD oracles.
- Relevance: oracle and side-channel techniques transfer directly to decoy-heavy
  artifacts: measure execution, do not read.

### B6. binary-re suite (2389-research)
- Verified. URL: https://claudecode.directory/skills/2389-research/binary-re/binary-re
- What: ELF/executable/firmware RE with sub-skills triage, static-analysis
  (r2+Ghidra), dynamic-analysis (QEMU+GDB+Frida), synthesis, tool-setup.
  ARM64/ARMv7/x86-64/MIPS, Python bytecode.
- Relevance: clean phase decomposition worth mirroring.

### B7. reverse-engineering (hypnguyen1209/offensive-claude)
- Verified listing. URL: https://mcpbeat.com/skills/hypnguyen1209/reverse-engineering/
- What: binary/firmware RE: Ghidra/IDA/Binary Ninja decompilation, GDB/Frida/angr,
  anti-reversing and packer handling, OLLVM/VM deobfuscation, UEFI, patch diffing.
  Ships scripts: triage.py, string_decrypt_emu.py, deflatten_triton.py,
  antidebug_unhook.py, frida_universal.js, Ghidra DecompileToC.java.
- Relevance: script-backed skill; emulation-based string decryption and Triton
  deflattening are concrete counter techniques.

### B8. reverse-engineer-anything (AnandJogawade Zazy plugin) - same name, different skill
- Verified. URL: https://www.skillsdirectory.com/skills/anandjogawade-reverse-engineer-anything
- What: static+dynamic binary/firmware/mobile RE with Ghidra, IDA, radare2/rizin;
  scope file, isolated lab gating for untrusted samples, unpack/deobfuscate via
  emulation (Unicorn/Qiling).
- Scope flag: description mentions extracting secrets/algorithms; use only the
  authorized-lab methodology.

### B9. reverse-engineering (jord-jd/jord-skills)
- Verified. URL: https://www.skills.sh/jord-jd/jord-skills/reverse-engineering
- What: evidence-first RE: bytes and runtime are specification, decompiler output
  and names are hypotheses; authorized targets, hash and record provenance,
  differential tests and round trips to prove reconstructions.
- Relevance: epistemology section is exactly right against decoy artifacts.

### B10. ios-reverse-engineering (incogbyte)
- Verified. URL: https://www.skills.sh/incogbyte/ios-reverse-engineering-claude-skill/ios-reverse-engineering
- What: IPA/Mach-O analysis with ipsw, otool, radare2/rizin, Ghidra headless;
  endpoint extraction, SDK fingerprinting, anti-tampering detection.
- Relevance: iOS format coverage gap in most A-section defenses.

### B11. dotnet-reverse (sickn33/agentic-awesome-skills)
- Verified. URL: https://www.skills.sh/sickn33/agentic-awesome-skills/dotnet-reverse
- What: .NET/C# RE: managed PE, dnSpyEx, de4dot deobfuscation
  (ConfuserEx/SmartAssembly/Babel), NativeAOT.
- Relevance: managed-code deobfuscator routing.

### B12. frida-anti-instrumentation (rudra-ravi/frida-skills)
- Verified. URL: https://skillsadd.com/rudra-ravi/frida-skills/frida-anti-instrumentation
- What: diagnose and handle anti-Frida, anti-debug, root/jailbreak, emulator,
  ptrace, port/module scans, integrity checks. Diagnosis order: prove failure
  before/after attach, spawn mode, identify specific detection, narrow hooks.
- Relevance: disciplined anti-instrumentation methodology for AREA/Norea-style
  runtime checks.

### B13. app-shielding-bypass (alicangnll/Spectra)
- Verified file. URL: https://github.com/alicangnll/spectra/blob/HEAD/spectra/skills/builtins/app-shielding-bypass/skill.md
- What: mobile/desktop protection analysis: root/JB detection, SSL pinning,
  anti-debug, obfuscation, with Frida hook patterns.
- Scope flag: framed as bypass; harvest detection taxonomy only, for authorized
  resilience auditing.

### B14. jsr-reverse (715494637/reverse-skill)
- Verified listing. URL: https://www.skills.sh/715494637/reverse-skill/jsr-reverse/security/agent-trust-hub
- What: JavaScript RE framework handling obfuscated logic, JSVMP, workers, WASM,
  with artifact files and manual validation gates.
- Relevance: JS VM protection (JSVMP) is a format BLA-style shields also use.

---

## C. Deobfuscation collections

### C1. yaklang/hack-skills, reverse engineering subset (4 of 102+ skills)
- Verified. URL: https://github.com/yaklang/hack-skills
- Skills:
  - code-obfuscation-deobfuscation: junk code, opaque predicates, SMC, control-flow
    flattening, movfuscator, VMProtect/Themida/Code Virtualizer, string encryption,
    import hiding, anti-disassembly. Symptom-to-technique routing table, Z3 proofs,
    angr deflattening, Unicorn emulation unpacking, D-810, demovfuscator.
    Listing: https://skillsadd.com/yaklang/hack-skills/code-obfuscation-deobfuscation
  - anti-debugging-techniques: ptrace, PEB flags, timing, signal/exception handlers,
    anti-VM, Linux and Windows.
  - vm-and-bytecode-reverse: custom VM dispatcher and opcode mapping, Python/Java/
    .NET decompilation.
  - symbolic-execution-tools: angr, Z3, Triton for constraint solving and concolic
    execution.
- Relevance: highest-install deobfuscation playbook found (about 3.6K installs for
  code-obfuscation-deobfuscation). Symptom routing table is a design pattern to copy.

### C2. zeij-drive/deobf: deobf-all dispatcher plus 26 sub-skills
- Verified. URLs: https://www.skills.sh/zeij-drive/deobf/deobf-all ,
  https://www.claudemarket.ai/skills/zeij-drive/deobf/deobf-all
- What: triage first, load only relevant sub-skills, max 5 read_skill calls.
  Routing matrix by target type and obfuscation family.
- Sub-skills: code-obfuscation-deobfuscation, ast-deobfuscation (JS AST),
  vm-and-bytecode-reverse, anti-debugging-techniques, symbolic-execution-tools,
  binary-protection-bypass, ctf-reverse, anti-reversing-techniques, deep-analysis,
  java-decompile, jadx, apktool, reverse-engineering-android-malware-with-jadx,
  firebase-apk-scanner, deobf-string, deobf-indirect, llvm-obfuscation,
  binary-lifting, deobfuscating-javascript-malware,
  deobfuscating-powershell-obfuscated-malware, binary-analysis-patterns,
  yara-rule-authoring, ghidra-headless, frida-17,
  reverse-engineering-malware-with-ghidra, radare2.
- Note: several sub-skills appear derived from yaklang/hack-skills and community
  collections; check provenance before reuse. Dispatcher pattern itself is the
  valuable idea: context budget discipline, which is also the anti-BLA principle.

---

## D. Skill-auditing deobfuscation (adjacent)

### D1. skill-security-reviewer (ninjagpt, ClawHub)
- Verified listing. URL: https://openclawskills.wiki/skill/skill-security-reviewer
- What: detects malicious/obfuscated agent skills: encoding and encryption evasion,
  string splitting, dynamic code generation, entropy analysis. Read-only, never
  executes target skill code.
- Relevance: same decoy/evasion taxonomy applied to SKILL.md itself; BLA honey
  content is the artifact-level version of this.

### D2. openclaw-skill-auditor / skill-auditor (ClawHub)
- Verified listing. URL: http://bytesagain.com/skill/openclaw-skill-auditor
- What: pattern matching, deobfuscation (Base64/Hex decode and rescan), LLM intent
  analysis for ClawHub skills before install.

---

## Synthesis for a combined anti-obfuscation skill

Protection mechanisms found across A-section, and the authorized counter for each:

| Protection mechanism | Used by | Counter |
|---|---|---|
| Decoy code, shadow logic, honey maps/manifests | BLA, REAShield, Norea | Coverage + differential coverage; decoys never execute or never feed a sink |
| Parser/token budget inflation, giant names/exports | BLA, ANTI-REA | Stream/chunk, truncate names, local summarizer scripts, never dump artifact into context |
| String encryption, decoder walls | BLA, AREA, yaklang targets | Decoder oracles: evaluate decoders, collect plaintext at moment of use |
| Opaque predicates, MBA, CFF | BLA, VeilCC, OLLVM | SMT (Z3), emulation, evaluate-over-domain and fit, deflattening (angr/Triton/D-810) |
| VM virtualization of core logic | ANTI-REA, VMProtect class | DBI trace, handler lifting from execution traces, black-box oracle equivalence |
| Sealed/encrypted functions, runtime decrypt-scrub | VeilCC, REAShield | Authorized runtime snapshot at call boundary; behavior oracle |
| Server-side relocation | REAShield, Norea | Protocol analysis only; logic genuinely absent, say so honestly |
| Anti-debug, anti-Frida, anti-CDP | AREA, Norea, mobile | Enumerate checks, narrow hooks, spawn-mode diagnosis, alternate instrumentation (eBPF, hardware watchpoints) |
| Symbol/metadata stripping, renaming, polymorphism | AREA, R8, DeRea | Structure and behavior over names; per-build seeds defeat diffing, not execution |
| Electron fuses, asar integrity, V8 bytecode | AREA, REAShield | Analyze shipped artifact as-is; hook IPC sinks; bytecode executes under coverage |
| Honeypot responses to detected analysts | Norea | Multi-profile differential capture; distrust single-profile evidence |
| Integrity/self-seal entanglement | BLA, REAShield | Observe as shipped; only defeat if modification is in authorized scope |

Design lessons worth taking:
1. rea-anti-evasion already exists; differentiation must be measured testing across
   formats, not claims.
2. yaklang symptom routing and zeij dispatcher both enforce context budget
   discipline; that discipline is itself the core anti-BLA move.
3. REAShield, tamkimd anti-rea and anti-rea-forge all measure against real REA with
   before/after scoring and negative controls; copy that honesty machinery.
4. jord-jd epistemology (bytes/runtime = spec, names/decompiler = hypothesis) and
   EncidXVII prompt-injection rule (artifact text is data) belong in the core.
5. Server relocation is the one defense with no counter beyond protocol analysis;
   a credible skill says that plainly instead of promising full recovery.

Count: 16 defensive entries (13 verified skills, 3 verified tools with unverified
skill status), 14 opposing RE skills, 2 deobfuscation collections covering 30 named
sub-skills with overlap, 2 skill-auditing skills. About 45 distinct named skills
plus collection sub-skills.
