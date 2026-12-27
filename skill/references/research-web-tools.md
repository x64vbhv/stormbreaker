# BLA-like code protection tools: JS/TS, Electron, WASM, Python, web

Research date: 28 Dec 2026. Scope: publicly available protection and obfuscation
tools, and the general counter-technique an authorized analyst uses against each
mechanism. Authorized analysis only: own software, scoped engagements, CTFs,
malware analysis, interoperability. No license or paywall bypass instructions.

Count: 44 protection tools or mechanisms catalogued, plus 6 counter tools named
at the end. Vendor claims are labelled as claims; several 2026 AI-era products
are new and their effectiveness numbers are self-reported.

## Mechanism taxonomy

Every tool below is a combination of these primitives. A combined anti-obfuscation
skill should be organized by mechanism, not by brand, because brands change and
mechanisms repeat.

1. **Renaming and mangling.** Identifiers, properties, exports renamed to hex,
   dictionary words, or meaningless names. Counter: scope-aware AST rename back to
   semantic names inferred from usage; names are never needed for behavior.
2. **String and constant encoding.** String arrays with rotation, base64 or RC4,
   split strings, unicode escapes, numbers as expressions, MBA arithmetic.
   Counter: decoder oracle. Evaluate the pure decoder in a sandbox or hook it at
   runtime and substitute results; constant folding for numeric expressions.
3. **Control-flow flattening (CFF).** Branches become a switch dispatcher loop with
   opaque predicates. Counter: AST unflattening by simulating the dispatcher state,
   opaque predicate evaluation, coverage to find which cases ever run.
4. **Dead code and decoy injection.** Unreachable blocks, decoy functions, shadow
   state machines, clone families. Counter: coverage-guided dead code elimination,
   differential coverage across inputs, sink-backward slicing. Never read decoys.
5. **VM virtualization.** Functions compiled to custom bytecode run by an embedded
   interpreter, sometimes VM-in-VM, sometimes with runtime-derived keys.
   Counter: dynamic execution and behavior fingerprinting first; handler tracing
   and bytecode lifting only if the question requires internals. Treat the VM as a
   black box with an observable interface.
6. **Anti-debug and anti-tamper.** Debugger traps, DevTools detection, integrity
   self-hash, self-defending formatting checks, domain and date locks, anti-hook.
   Counter for authorized analysis: run unmodified in a controlled sandbox, observe
   at sinks and boundaries, prefer static AST work where runtime checks fire, and
   record which checks exist rather than fighting each one. Integrity checks are
   noted, not defeated, unless modifying the artifact is the authorized task.
7. **Bytecode compilation.** V8 bytecode (.jsc), Hermes bytecode (.hbc), Python
   .pyc, WASM. Not encryption; documented intermediate formats.
   Counter: version-matched decompilers and disassemblers, string table extraction,
   runtime hooking at the JS/native boundary.
8. **Native compilation.** Cython, Nuitka, Tigress or OLLVM before WASM or native.
   Counter: native RE tooling, strings and symbol analysis, dynamic tracing;
   constants often remain in plaintext in the binary.
9. **Encryption with runtime loader.** Encrypted bytecode or modules decrypted by a
   shipped runtime (PyArmor, SOURCEdefender, CodeEnigma, ASAR encryption).
   Counter: the plaintext must exist at execution; authorized analysis observes at
   runtime boundaries and import hooks in a sandbox. The key ships with the lock.
10. **Polymorphism and per-build diversification.** New seed, shape, names, decoder
    signature, and state numbering every build or even every request.
    Counter: mechanism-level analysis that does not hardcode signatures; behavior
    fingerprinting survives renaming because behavior is the invariant.
11. **Anti-LLM and anti-agent layers (2026).** Decoy call graphs priced in tokens,
    inflated structures that trip parser caps, honey source maps and manifests,
    prompt-injection text, refusal-bait names, token-amplifier export names.
    Counter: never feed raw artifact text to a model; deterministic pre-pass that
    truncates names, quarantines chaff, strips planted instructions, summarizes
    with local scripts, and only then shows budget-bounded slices. Execute and
    observe instead of reading.
12. **Runtime monitoring and RASP.** Telemetry, webpage integrity, behavioral
    enforcement, server-side checks. Counter: this is the one layer that can
    actually work, because the decision moves server-side. Analysis maps what is
    checked locally versus enforced remotely; local checks are friction, remote
    enforcement is architecture.

## AI-era anti-agent tools (newer than classic obfuscators)

| Tool | URL | Formats | Mechanisms | License | Counter-technique |
|---|---|---|---|---|---|
| BLA (Blind LLM Agents), bla-agents | https://github.com/qybaihe/bla | JS/TS, Electron ASAR, WASM, Python, native, SQLite, GGUF/Safetensors, DEX, 26 formats claimed | Decoys, honey source maps, opaque predicates, string encryption, structure inflation, entanglement hashes, prompt bait, giant export names | MIT, open source | Execute first, coverage dead-code elimination, sink-backward slicing, decoder oracles, truncate names, prompt firewall. Dedicated counters exist: LASIK, REE |
| AfterPack | https://www.afterpack.dev/ | JS web bundles, Cloudflare Workers | Per-build and per-request polymorphism, string encoding, MBA, opaque predicates, integer VM, CFF, dead branches, entanglement | Free local engine, paid Pro from $49/mo claimed | Behavior fingerprinting; signature recognizers break per build, mechanism analysis does not; decoder oracle per build |
| EntropyJS LLM Attack Resistance | https://www.entropyjs.com/llm-attack-resistance | JS | Randomized decoy call graphs, candidate branches, integer-identity guards, capped size budget, explicitly no prompt injection | Commercial | Coverage and opaque predicate evaluation; decoys are provably unreachable by construction |
| CodeMask | https://codemask.io/ | JS/TS, Lua, HTML/CSS | Register VM, encrypted bytecode blob, runtime-derived key, integrity guard, anti-hook, VM-in-VM, per-build polymorphism | Commercial | Black-box behavior mapping; runtime boundary observation in sandbox; vendor itself notes runtime memory inspection remains possible |
| PyKevlar | https://dev.to/pykevlar/pyinstaller-6-vs-nuitka-vs-cython-vs-pyarmor-9-vs-pykevlar-on-python-313314-real-decompilation-6mb | Python | ChaCha20 vaults, BCC mode, anti-LLM flag claimed, constants stripped | Commercial, one-time pricing claimed | Runtime observation, import boundary tracing; treat vendor benchmark claims as unverified |
| blue-harness | https://github.com/seifheakal/blue-harness | Native binaries, mobile apps | Audit, hardening, honeytokens, exhaustion layer, measured against local models | Open source | Output pruning named by author as the bypass of the exhaustion layer; coverage and sink slicing |
| llvm-jutsu | https://github.com/thebabush/llvm-jutsu | Native via LLVM | Integer constants encoded as hand-gesture PNGs, visual encoding | MIT | Constants must be compared at runtime; dynamic observation and image decoding; mostly a demonstration |

Also observed in the wild, not a product: anti-LLM fingerprinting scripts using
refusal-bait function names and hidden prompt text to make models refuse analysis.
Counter: identifier substitution and comment stripping before any model sees the
code; deterministic pre-pass, never raw text.

## JavaScript and web

| Tool | URL | Formats | Mechanisms | License | Counter-technique |
|---|---|---|---|---|---|
| javascript-obfuscator | https://github.com/javascript-obfuscator/javascript-obfuscator | JS, Node, browser | Renaming, string array base64/RC4, CFF, dead code, self-defending, debug protection, domain lock | BSD-2 open source | webcrack and synchrony AST deobfuscation; decoder oracle; the most pattern-matched obfuscator in existence |
| Obfuscator.io Pro VM | https://obfuscator.io/ | JS | VM bytecode virtualization, custom and stateful opcodes, bytecode encryption, on top of javascript-obfuscator | Commercial API | Behavior fingerprinting of VM-wrapped functions; handler tracing if internals needed |
| JS-Confuser | https://github.com/michaelxf/js-confuser | JS browser and Node | Renaming, CFF with opaque predicates, string concealing/compression/splitting, dispatcher, global concealing, integrity and domain/date locks, runtime-generated functions | MIT open source | AST deobfuscation, decoder oracle, coverage; disrobe and similar tools catalogue it |
| JScrambler | https://jscrambler.com (vendor site named in search results) | JS web, hybrid mobile, WASM | Polymorphic transformations, self-defending, code annotations, runtime telemetry, webpage integrity, PCI DSS tooling | Commercial, quote only | Structural recognizers exist publicly for its injected pieces; dynamic observation; server-side enforcement is the real layer |
| JSDefender (PreEmptive) | https://www.preemptive.com/blog/rasp-tools/ | JS browser, Node, React Native, Angular | CFF, string encryption, eval manipulation, anti-tamper, DevTools blocking, domain/date locking, self-hosted | Commercial | AST deobfuscation of static transforms; no documented VM in public material |
| ByteHide Shield | https://docs.bytehide.com/platforms/javascript/products/shield/protections | JS, .NET, Java, mobile | String array encryption base64/RC4, CFF, dead code, self-defending, renaming, domain lock, debug protection | Commercial with free tier | Same family as javascript-obfuscator; AST plus decoder oracle |
| JavaScript Obfuscator (javascriptobfuscator.com) | https://javascriptobfuscator.com/blog/vm-protection-vendor-comparison.aspx | JS browser and Node | Renaming, string encryption, CFF, dead code, member protection, locking, selective VM bytecode | Commercial, published plans | AST deobfuscation for transforms; behavior fingerprinting for VM parts. Note: distinct product from the open source javascript-obfuscator package despite the name |
| Verimatrix Code Protection, now ProtectMyApp XTD | named in https://defuscator.com/BlogPost.aspx?slug=javascript-obfuscators-deobfuscation-guide | JS, mobile, native | Enterprise hardening, obfuscation, anti-tamper, white-box claims historically | Commercial | Confirm current JS scope with vendor; old product URL redirects. Dynamic analysis and boundary observation |
| Digital.ai Application Protection, formerly Arxan | named in https://javascriptobfuscator.com/blog/vm-protection-vendor-comparison.aspx | Web, mobile, native | Guard networks, anti-tamper, obfuscation, runtime checks | Commercial enterprise | Map local guards versus server enforcement; dynamic tracing in sandbox |
| Terser | https://cybersecurefox.com/en/javascript-obfuscation-techniques-tools-best-practices/ | JS | Minify, mangle local names, compress, dead code elimination. Not a security tool | Open source | Beautify and read; strings and property names survive untouched |
| UglifyJS | same comparison source as Terser | JS | Minify and mangle, legacy | Open source | Beautify and read |
| esbuild minify | same comparison source as Terser | JS/TS | Minify, identifier and optional property mangling | Open source | Beautify; property mangling is the only friction |
| webpack-obfuscator and bundler plugins | https://github.com/javascript-obfuscator/javascript-obfuscator | Webpack, Vite, Rollup, esbuild bundles | Applies javascript-obfuscator inside the build | Open source plugins | Unpack bundle first (webcrack), then deobfuscate modules |
| Dean Edwards Packer, JSFuck, aaencode, jjencode, jsobfu | catalogued in https://1-3-7.github.io/disrobe/latest/catalog.html | JS | Encoding and eval packing, charset-restricted encoding | Open source, legacy | Decode the eval payload in a sandbox; these are encodings, not protection |

## Electron and React Native

| Tool or mechanism | URL | Formats | Mechanisms | License | Counter-technique |
|---|---|---|---|---|---|
| bytenode | https://github.com/bytenode/bytenode | Node, Electron .jsc | V8 bytecode compilation, source not shipped, strings still in bytecode | MIT open source | V8 bytecode decompilers exist (View8, Ghidra plugins, JSC decompiler); version-matched analysis; strings extraction |
| electron-vite bytecode plugin | https://electron-vite.org/guide/source-code-protection.html | Electron main and preload | V8 bytecode plus string obfuscation, ASAR integrity | Open source | Same as bytenode; claim that source is unrecoverable is disputed by decompiler vendors |
| ASAR integrity plus Electron fuses | https://licensemanager.dev/blog/protect-electron-app-source-code | Electron | Hash validation of app.asar, RunAsNode off, debugger and inspect fuses, code signing | Built into Electron | ASAR itself is a flat unencrypted archive and extracts with one command; integrity stops modification, not reading. Analysis reads, does not modify |
| Native addon encryption and ASAR encryption, custom | https://dev.to/alex114/electron-vite-easy-way-to-protect-your-electron-source-code-4pjb | Electron | Bundle encrypted, decrypted by native addon or patched Electron at runtime | Custom or commercial | Plaintext exists at runtime; boundary observation in sandbox; key ships with the app |
| Hermes bytecode | https://ptkd.com/journal/how-to-obfuscate-react-native-code-2025 | React Native .hbc | JS compiled to Hermes bytecode, string table intact | Open source engine | hermes-dec and hbctool decompile version-matched HBC; strings extraction often answers the question alone. Hermes is an engine, not an obfuscator; real protection needs a JS obfuscation pass before Hermes |

## WebAssembly

| Tool | URL | Formats | Mechanisms | License | Counter-technique |
|---|---|---|---|---|---|
| Tigress | https://tigress.wtf (named in search results) | C source to WASM or native | CFF, virtualization, function splitting, literal and arithmetic encoding, anti-alias and anti-taint, self-modifying code | Free for research use, source available terms | Dynamic execution, dispatcher unflattening, behavior fingerprinting; strongest in comparative WASM studies |
| OLLVM and Hikari via emcc-obf | https://arxiv.org/pdf/2403.15197 | LLVM IR to WASM | CFF, bogus control flow, instruction substitution at compiler level | Open source forks | Same as Tigress; compiler-level transforms leave typed WASM structure readable |
| wasm-mutate | https://arxiv.org/pdf/2403.15197 | WASM binary | Semantics-preserving mutation, code motion, added functions and sections, diversification | Open source, Bytecode Alliance | Behavior is invariant; normalize with wasm-opt, compare behavior not bytes |
| WASMixer | https://arxiv.org/pdf/2308.03123 | WASM binary | Data obfuscation with on-demand decryption, code splitting and reconstruction, import/export obfuscation | Research tool | Fragment inlining and decrypt-stub analysis; dynamic probing of exports |
| Wobfuscator | https://1-3-7.github.io/disrobe/latest/languages/wasm.html | JS to WASM | Arithmetic operators moved to imported host functions | Research tool | Re-inline imported operators by name or host table |
| Jscrambler WASM | https://1-3-7.github.io/disrobe/latest/languages/wasm.html | WASM | Integrity imports and transformations | Commercial | Strip integrity imports for analysis copy; dynamic probing |
| wasm-name-obfuscator | https://1-3-7.github.io/disrobe/latest/languages/wasm.html | WASM | Destroys debug names with generated name section | Open source | Names are unrecoverable by design; rename by observed behavior |
| wasm-opt and wasm-strip, Binaryen and WABT | https://www.systemshardening.com/articles/wasm/wasm-binary-analysis-security/ | WASM | Strip names, DWARF, producers; optimization, flatten and rereloop passes | Open source | Typed imports, exports, and function signatures cannot be stripped; they are required for validation and leak structure |

WASM structural limit, repeated across sources: imports, exports, and types are
declared and readable, data sections are readable, and decompilers reconstruct
close to source. WASM obfuscation is categorically weaker than native obfuscation.

## Python

| Tool | URL | Formats | Mechanisms | License | Counter-technique |
|---|---|---|---|---|---|
| PyArmor | https://pyarmor.dashingsoft.com/ (named in docs) | Python scripts and packages | Encrypted bytecode blob, native runtime, RFT renaming, BCC compilation, VMC/ECC virtualization modes, licensing, expiry, hardware binding, anti-debug | Commercial, limited free tier | Runtime boundary and import observation in sandbox; version-specific unpackers exist in disrobe catalogue; licensing checks are out of scope for bypass |
| Pyobfuscate | https://pyobfuscate.dev/compare/pyarmor-vs-pyobfuscate | Python source | AST renaming, string encryption, CFF, junk code, standalone .py output | Free web tool | AST deobfuscation and decoder oracle; output is plain Python |
| pyobfus | https://pyobfus.readthedocs.io/en/latest/COMPARISON/ | Python projects | AST transformation across files, string encryption and anti-debug in Pro | Apache-2.0 core, paid Pro | AST evaluation backend; cross-file renaming reversed by usage analysis |
| Oxyry | https://pyobfus.readthedocs.io/en/latest/COMPARISON/ | Python source | Name mangling, quick one-off obfuscation | Free web tool | Beautify and rename by usage |
| pyminifier | https://pyobfus.readthedocs.io/en/latest/COMPARISON/ | Python source | Minify and rename, legacy, install issues on modern Python | Open source, legacy | Read directly |
| SOURCEdefender | https://pyobfus.readthedocs.io/en/latest/COMPARISON/ | Python modules .pye | AES-256 encryption with dedicated import path | Commercial subscription | Plaintext at import time; authorized runtime observation |
| PyLocket | https://pyobfus.readthedocs.io/en/latest/COMPARISON/ | Python | Runtime protection and licensing model | Commercial | Boundary observation; verify current platform support |
| CodeEnigma | https://pyobfus.readthedocs.io/en/latest/COMPARISON/ | Python | AES-GCM encrypted bytecode plus Cython loader | Free | Loader boundary observation in sandbox |
| Cython | https://cython.org/ (named in PyArmor docs) | Python to C extension .so/.pyd | Native compilation; names and string literals remain in binary | Open source | Strings and symbols; native RE; constants leak in plaintext in tested comparisons |
| Nuitka | https://pyobfus.readthedocs.io/en/latest/COMPARISON/ | Python to native binary | Compilation to C++; Commercial adds constant protection, data embedding, traceback encryption | Open source core, paid Commercial | Strings and module symbols in free builds; native tracing |
| PyInstaller | https://www.pyinstaller.org/ (named in PyArmor docs) | Python executable bundle | Packaging only, bytecode bundled with interpreter, no protection | Open source | Archive extraction and .pyc decompilation with original names; included here because it is constantly mistaken for protection |
| Plain .pyc distribution | https://1-3-7.github.io/disrobe/latest/languages/python.html | Python bytecode | Bytecode only, names and constants intact | Built in | Decompilers across CPython 3.8 to 3.15 exist; .pyc is not protection |

Python pattern: AST obfuscators fall to AST evaluation, encrypted loaders fall to
runtime observation, native compilers leak strings and names, and only
server-side enforcement actually protects a secret. Import-time decoys execute,
so single-run coverage is weak evidence in Python; differential coverage and
sink slicing are required. This matches the earlier Anti-BLA server test.

## Counter tools worth knowing (not protection tools)

| Tool | URL | Counters |
|---|---|---|
| LASIK | https://github.com/pktq/lasik (named in search results) | Static de-blinding of BLA across 21 formats, prompt firewall, never executes target, claims 1,262x token reduction on BLA CrackMe corpus, self-reported |
| REE | https://lobehub.com/mcp/anvitdevadiga-ree | Deterministic static pre-pass before any LLM reads an artifact; folds predicates, prunes decoys, redacts planted instructions |
| webcrack | https://github.com/j4k0xb/webcrack | obfuscator.io deobfuscation, unminify, webpack and browserify unpacking, AST based with isolated-vm decoder evaluation |
| disrobe | https://1-3-7.github.io/disrobe/latest/catalog.html | Catalogue of 169 packer, protector, obfuscator, and bytecode families across 15 ecosystems; JS, WASM, Python, Electron ASAR, V8 .jsc, Hermes and more |
| hermes-dec, hbctool | https://ptkd.com/journal/how-to-obfuscate-react-native-code-2025 | Hermes bytecode disassembly and decompilation, version dependent |
| pycdc, PyLingual, uncompyle family | https://1-3-7.github.io/disrobe/latest/languages/python.html | Python bytecode decompilation |

## What this means for one combined anti-obfuscation skill

1. Organize by mechanism taxonomy above, with a fingerprinting stage that
   identifies which mechanisms are present before choosing a counter.
2. Deterministic pre-pass before any model reads anything: truncate giant names,
   strip comments and planted instructions, quarantine inflated sections,
   summarize with local scripts. This defeats the entire anti-LLM layer class.
3. Execution first: black-box behavior table, coverage, differential coverage,
   sink-backward slicing. This defeats decoys, dead code, and most VM wrapping
   at the question level that matters.
4. Decoder oracles and AST deobfuscation for string arrays, CFF, and renaming,
   using existing engines (webcrack class) rather than reinventing them.
5. Version-matched decompilers for bytecode formats: V8 .jsc, Hermes .hbc,
   Python .pyc, WASM to WAT and lifted code.
6. Behavior fingerprinting as the polymorphism-proof identity: group functions
   and exports by input-output signature, never by name.
7. Honest limits: runtime-derived keys and integrity guards raise cost, server
   enforcement is architecture, and no client-side layer protects a secret.
   Report recovered, inferred, and unverified separately, with differential
   tests as proof.

## Sources

- https://www.afterpack.dev/docs/comparison
- https://www.afterpack.dev/docs/concepts
- https://javascriptobfuscator.com/blog/vm-protection-vendor-comparison.aspx
- https://appgradeo.com/blog/best-javascript-obfuscation-tools/
- https://github.com/javascript-obfuscator/javascript-obfuscator
- https://github.com/michaelxf/js-confuser
- https://docs.bytehide.com/platforms/javascript/products/shield/protections
- https://defuscator.com/BlogPost.aspx?slug=javascript-obfuscators-deobfuscation-guide
- https://www.entropyjs.com/llm-attack-resistance
- https://codemask.io/
- https://github.com/seifheakal/blue-harness
- https://lobehub.com/mcp/pktq-lasik
- https://lobehub.com/mcp/anvitdevadiga-ree
- https://www.guidens.space/blogs/can-you-protect-code-from-ai-reverse-engineering-what-actually-works-in-2026-3vrwdez23up8
- https://electron-vite.org/guide/source-code-protection.html
- https://jscdecompiler.com/blog/electron-source-code-protection
- https://licensemanager.dev/blog/protect-electron-app-source-code
- https://github.com/bytenode/bytenode
- https://ptkd.com/journal/how-to-obfuscate-react-native-code-2025
- https://arxiv.org/pdf/2403.15197
- https://arxiv.org/pdf/2308.03123
- https://www.systemshardening.com/articles/wasm/wasm-binary-analysis-security/
- https://1-3-7.github.io/disrobe/latest/languages/wasm.html
- https://1-3-7.github.io/disrobe/latest/languages/python.html
- https://1-3-7.github.io/disrobe/latest/catalog.html
- https://pyobfuscate.dev/compare/pyarmor-vs-pyobfuscate
- https://pyobfuscate.dev/blog/pyarmor-vs-nuitka-vs-cython-vs-pyobfuscate
- https://pyobfus.readthedocs.io/en/latest/COMPARISON/
- https://github.com/j4k0xb/webcrack
- https://cybersecurefox.com/en/javascript-obfuscation-techniques-tools-best-practices/
