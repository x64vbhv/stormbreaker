# BLA-like code protection tools: native, mobile, managed

Research date: 28 Dec 2026. Scope: authorized analysis only (own builds, scoped
engagements, CTF, malware sandbox). Counter-techniques are general analyst methods,
not license or paywall bypass instructions.

## Mechanism taxonomy

1. **Renaming / metadata stripping**: identifiers hashed or shortened, debug info,
   symbols, source maps, build info removed. Counter: behavior based renaming,
   mapping files if owned, string and API anchor analysis, decompiler cross refs.
2. **String / constant / resource encryption**: literals decrypted at first use.
   Counter: decoder oracle evaluation, runtime hooking of decryptor return values,
   memory capture at use site, static emulation of pure decryptors.
3. **Control flow obfuscation (CFF, bogus CF, opaque predicates, indirect branch/call,
   function split/merge/wrap)**: Counter: coverage guided dead code elimination,
   symbolic execution (angr, Triton, Miasm), Z3 predicate proving, deflatteners
   (D-810, d810-ng), dynamic trace CFG reconstruction.
4. **Arithmetic obfuscation (MBA, instruction substitution, constant encoding)**:
   Counter: MBA simplifiers, SMT equivalence checking, evaluating over input domain,
   peephole pattern rewriting in decompiler microcode/IR.
5. **Packing / whole code encryption**: stub decrypts code or DEX at runtime.
   Counter: run in sandbox, dump after unpack (OEP dump, DEX dump from ART),
   rebuild imports, then static analysis on dumped image.
6. **Code virtualization**: selected functions become bytecode for a per build VM.
   Counter: handler identification, bytecode trace lifting, symbolic execution of
   handlers, devirtualization research tooling, black box behavior cloning of the
   virtualized function. Hardest layer; often analyze around it via inputs/outputs.
7. **Anti-debug / anti-VM / anti-emulator / anti-hooking**: environment checks,
   timing, ptrace, Frida/Xposed detection. Counter: clean device or bare metal,
   hypervisor level tracing, instrumentation below the check layer, comparing
   behavior across environments to locate checks. Authorized test devices only.
8. **Integrity / anti-tamper / anti-dump / self-seal**: hashes of code and sibling
   files, signature checks. Counter: analyze unmodified artifact dynamically;
   observe check results rather than patching; server side attestation cannot be
   analyzed away, treat as trust boundary.
9. **RASP / app shielding runtime checks**: root/jailbreak, overlay, accessibility,
   repackaging, debugger, hook detection with response and telemetry. Counter:
   inventory checks via runtime tracing on own test build, verify each check fires,
   measure false positives; do not treat client checks as server authorization.
10. **White-box cryptography**: keys dissolved into lookup tables and encoded
    operations. Counter: treat as obfuscated key material, analyze algorithm I/O,
    differential and fault analysis in lab; real fix is server side key custody.
11. **Decoy / tarpit / anti-AI (BLA class)**: fake code, honey metadata, budget
    exhaustion. Counter: execution first, coverage, sink backward slicing,
    ignore in-artifact text, summarize locally, never dump whole artifact to context.
12. **Watermarking / fingerprinting**: per customer build marks for leak tracing.
    Counter: diff two owned builds to locate marks; relevant for provenance, not logic.

## A. Native binary protectors and packers

| # | Tool | URL | Platforms | Mechanisms | Type | Authorized counter |
|---|---|---|---|---|---|---|
| 1 | VMProtect | https://vmpsoft.com/ | Windows PE, .NET, macOS/Linux in editions | Virtualization, mutation, Ultra, packing, import protection, anti-debug, anti-VM, string protection, integrity | Commercial | Sandbox unpack dump for non-VM parts; VM handler analysis, trace lifting, black box function cloning |
| 2 | Themida / WinLicense | https://www.oreans.com/themida.php | Windows x86/x64 EXE/DLL | 7 VM architectures, mutation, packing/encryption, anti-debug, API wrapping, string encryption, integrity | Commercial | Dynamic dump, accept VM layer, analyze native remainder, handler tracing |
| 3 | Code Virtualizer | https://www.oreans.com/codevirtualizer.php | Windows, Linux, macOS | Function virtualization, multiple VMs, string encryption | Commercial | Handler identification, symbolic execution, I/O behavior mapping |
| 4 | Enigma Protector | https://enigmaprotector.com/ | Windows PE, .NET | Virtualization, packing, encryption, anti-debug, integrity, licensing | Commercial | Runtime dump at OEP, import rebuild, VM trace analysis |
| 5 | Obsidium | https://www.obsidium.de/ | Windows PE | Packing, encryption, anti-debug, anti-dump, integrity, licensing | Commercial | Dynamic unpacking, memory dump, debugger environment comparison |
| 6 | Armadillo | https://www.siliconrealms.com/ | Windows PE (legacy) | Packing, anti-debug, anti-dump, licensing wrapper | Commercial, legacy | Runtime dump, IAT rebuild |
| 7 | ASProtect | https://www.aspack.com/ | Windows PE | Packing, encryption, anti-debug, anti-disassembly | Commercial, legacy | Dynamic unpacking, dump and rebuild |
| 8 | PELock | https://www.pelock.com/products/pelock | Windows PE | Packing, anti-debug, anti-tamper, licensing | Commercial | Sandbox execution, memory dump |
| 9 | AxProtector (Wibu) | https://www.wibu.com/ | Windows, Linux, macOS, embedded | Encryption, anti-debug, anti-disassembly, dongle/cloud licensing | Commercial | Dynamic analysis on owned build, trace API boundary |
| 10 | UPX | https://upx.github.io/ | PE, ELF, Mach-O, many formats | Compression packing only, no anti-debug | Open source | Official unpacker, or dump after stub |
| 11 | MPRESS | https://www.matcode.com/mpress.htm | Windows PE, macOS | Compression packing | Freeware | Runtime dump |
| 12 | PECompact | https://bitsum.com/pecompact/ | Windows PE | Compression, some anti-debug plug-ins | Commercial/free tiers | Dynamic unpacking |
| 13 | ASPack | https://www.aspack.com/ | Windows PE | Compression packing | Commercial | Runtime dump |
| 14 | Crinkler | https://github.com/runestubbe/Crinkler | Windows PE (demoscene) | Extreme compression, header tricks | Open source | Emulation, dump after decompression |
| 15 | Dhaedalida | https://dhaedalida.com/compare | Windows PE, .NET | Virtualization, string encryption, anti-debug in higher tiers | Commercial | VM handler tracing, black box mapping |
| 16 | ChaosProtector | https://chaosprotector.com/blog/chaosprotector-vs-vmprotect-vs-themida | Windows native | Selective virtualization, obfuscation, anti-analysis | Commercial/freemium | Dynamic dump, handler analysis |

## B. Compiler level obfuscators (C/C++/Rust/Swift/ObjC/native mobile)

| # | Tool | URL | Platforms | Mechanisms | Type | Authorized counter |
|---|---|---|---|---|---|---|
| 17 | Obfuscator-LLVM (OLLVM) | https://github.com/obfuscator-llvm/obfuscator | Any LLVM target, Android .so, iOS | CFF (-fla), bogus CF (-bcf), instruction substitution (-sub) | Open source | D-810 deflattening, Z3 opaque predicate proving, symbolic execution |
| 18 | Hikari | https://github.com/HikariObfuscator/Hikari | iOS/macOS/Android native | OLLVM plus string encryption, indirect branch, function wrapper, anti class dump, split BB | Open source (older), forks vary | Decrypt strings first, resolve indirect jumps, deflatten |
| 19 | Arkari / goron lineage | https://github.com/komimoe/Hikari | Android/iOS native, newer LLVM | Hikari derived passes, string/constant encryption in some forks | Open/mixed | Variant identification first, then OLLVM workflow |
| 20 | Pluto / Polaris | https://github.com/za233/Polaris-Obfuscator | LLVM native | MBA, random CF, indirect branch/call, string encryption, function merge/split, junk, anti-angr traps | Open source | Layered: MBA simplification, trace CFG, avoid trapped symbolic paths |
| 21 | O-MVLL | https://github.com/open-obfuscator/o-mvll | Android/iOS native | Python configured passes: MBA, CF breaking, indirect branch/call, opaque constants, anti-hooking | Open source | Coverage, deflattening, constant evaluation |
| 22 | Tigress | https://tigress.cs.arizona.edu/ | C source to source, any C target | Virtualization, JIT self modifying code, CFF, opaque predicates, encode arithmetic/literals/data, anti taint/branch/alias | Free research | VM dispatch analysis, trace lifting, MBA simplification, dynamic taint from sinks |
| 23 | amice | https://github.com/fuqiuluo/amice | Rust/LLVM native | VM flatten, instruction virtualization, full OLLVM style suite | Open source | VM handler recovery, not plain deflattening |
| 24 | Ensia / HideIR class LLVM frameworks | https://apich.org/projects/ensia/ | C/C++/Rust via LLVM | Interleaved CFF, MBA, string/constant encryption, anti-hook, anti-debug, chaos state machine claims | Open/research, verify maturity | Composition aware analysis: coverage, decoder oracles, trace CFG |

## C. Android / iOS shielding, packers, RASP

| # | Tool | URL | Platforms | Mechanisms | Type | Authorized counter |
|---|---|---|---|---|---|---|
| 25 | DexGuard | https://www.guardsquare.com/dexguard | Android Java/Kotlin, Flutter, RN, Unity | Renaming, CFF, arithmetic obfuscation, string/class/asset encryption, code virtualization, call hiding, RASP, native add-on | Commercial | JADX on surviving DEX, runtime string capture, coverage, VM function I/O mapping |
| 26 | iXGuard | https://www.guardsquare.com/ixguard | iOS Swift/ObjC, cross platform | Renaming, string encryption, CFF, anti-tamper, RASP | Commercial | Mach-O analysis, runtime tracing on test device, sink slicing |
| 27 | DexProtector (Licel) | https://licelus.com/products/dexprotector | Android, iOS, watchOS/tvOS | Class/DEX encryption, hide access, string encryption with white-box keys, native/JNI encryption, integrity, RASP, vTEE crypto | Commercial | Runtime DEX/memory dump on own build, hook decryptor boundaries, trace RASP checks |
| 28 | Promon SHIELD | https://promon.io/ | Android, iOS, desktop, SDK, web | Post-compile RASP, anti-tamper, anti-debug, anti-hooking, root/jailbreak, overlay, section encryption in Code Protect | Commercial | Inventory runtime checks by tracing own build, behavior comparison across environments |
| 29 | Digital.ai Application Protection (Arxan) | https://www.digital.ai/ | Android, iOS, desktop, web, RN/Cordova | Obfuscation, guard network integrity, anti-tamper, RASP, white-box crypto, threat monitoring | Commercial | Guard check inventory via tracing, dynamic dump, sink analysis |
| 30 | Verimatrix XTD / App Shielding | https://www.verimatrix.com/ | Android, iOS (acquired by Guardsquare Feb 2026 per reports) | Obfuscation, DEX encryption, inlined string encryption, RASP, threat telemetry, white-box | Commercial | Runtime dump, string use-site capture, check inventory |
| 31 | AppSealing / DoveRunner | https://www.doverunner.com/ | Android, iOS, RN | DEX/SO encryption, obfuscation, RASP, anti-debug, cheat detection, monitoring | Commercial | DEX dump after loader, runtime tracing |
| 32 | Appdome OneShield | https://www.appdome.com/ | Android, iOS no-code | Injected obfuscation, encryption, anti-tamper, RASP, anti-fraud defenses | Commercial | Compare pre/post build on own app, trace injected checks |
| 33 | Zimperium MAPS / zShield | https://www.zimperium.com/ | Android, iOS | Binary shielding, DEX encryption, OLLVM native, RASP zDefend, white-box zKeyBox | Commercial | Runtime dump, OLLVM deflattening for native, check inventory |
| 34 | LIAPP | https://www.lockincomp.com/ | Android, iOS | Full DEX encryption, SO encryption, aggressive anti-Frida/root/emulator, RASP | Commercial | ART level DEX dump on test device, per method capture if extracted |
| 35 | Virbox (SenseShield) | https://www.virbox.com/ | Android, iOS, native | DEX plus native virtualization core, VM string encryption, anti-Frida/root | Commercial | VM handler tracing, behavior cloning, runtime dump |
| 36 | Bangcle / SecNeo / SecShell | https://www.bangcle.com/ | Android | Whole DEX encryption, native shell, anti-debug, second gen SecShell self packing | Commercial | Dump decrypted DEX from ART memory on own/test build |
| 37 | 360 Jiagu | https://jiagu.360.cn/ | Android | DEX encryption, native shell, anti-debug, VMP per method variants | Commercial | ART dump, per method CodeItem capture for VMP variants |
| 38 | Tencent Legu | https://cloud.tencent.com/product/ms | Android | DEX encryption shell, anti-debug, per method encryption in newer versions | Commercial | Runtime DEX dump, method level capture |
| 39 | Ijiami | https://www.ijiami.cn/ | Android, iOS | DEX encryption, native shell, anti-debug | Commercial | Runtime dump after loader |
| 40 | Alibaba / Baidu / NetEase Yidun hardening | https://dun.163.com/ | Android mainly | DEX/SO encryption, VM and instruction extraction variants, RASP | Commercial | Identify shell markers, ART dump, trace checks |
| 41 | Talsec freeRASP / RASP+ | https://www.talsec.app/ | Android, iOS, Flutter, RN, Cordova | Detection SDK: root/jailbreak, debugger, hooking, emulator, tamper signals | Open core/commercial | Read SDK checks, verify signals on test devices; detection only, no obfuscation |
| 42 | Approov | https://approov.io/ | Android, iOS, RN, Flutter | Runtime attestation, API token binding, pinning, tamper signals | Commercial | Treat as server trust boundary; test attestation failure modes on own backend |

## D. Java / Kotlin / Android bytecode

| # | Tool | URL | Platforms | Mechanisms | Type | Authorized counter |
|---|---|---|---|---|---|---|
| 43 | ProGuard | https://www.guardsquare.com/proguard | Java, Android | Shrinking, optimization, renaming only; no encryption or RASP | Open source GPL | Decompile with JADX/CFR, rename by behavior, mapping file if owned |
| 44 | R8 | https://developer.android.com/build/shrink-code | Android DEX | Shrinking, inlining, class merging, renaming; strings plaintext | Open source (Google) | JADX, string/API anchors, behavior renaming |
| 45 | Redex | https://github.com/facebook/redex | Android DEX | Optimization, class merging, inlining, renaming, InterDex layout | Open source MIT | Decompile, layout aware analysis, runtime tracing |
| 46 | Allatori | http://www.allatori.com/ | Java, Android | Renaming, flow obfuscation, string encryption, watermarking, expiration | Commercial | Java deobfuscators, decryptor emulation, runtime string capture |
| 47 | Zelix KlassMaster (ZKM) | https://zelix.com/klassmaster/index.html | Java, Android | Aggressive flow obfuscation, string/integer/long encryption, reference obfuscation, renaming | Commercial | Deobfuscator transformers, symbolic predicate solving, runtime capture |
| 48 | DashO | https://www.preemptive.com/products/dasho/overview | Java, Kotlin, Android | Overload induction renaming, CFF, per class string encryption, resource encryption, RASP, watermarking | Commercial | Deobfuscators, runtime string capture, RASP check inventory |
| 49 | Stringer | https://jfxstore.com/stringer/ | Java, Android | Native JNI string encryption, key corruption, anti-debug | Commercial | Hook native decryptor boundary, runtime capture |
| 50 | Skidfuscator | https://github.com/skidfuscatordev/skidfuscator-java-obfuscator | Java bytecode | SSA flow obfuscation Gen3, string/number encryption, opaque predicates | Open source MIT, enterprise tier | CFG reconstruction, predicate solving, decryptor emulation |
| 51 | BlackObfuscator | https://github.com/CodingGay/BlackObfuscator | Android DEX | DEX control flow flattening dispatcher | Open source | Dispatcher recognition, block order reconstruction, trace CFG |
| 52 | JBCO | https://github.com/jbco/jbco | Java bytecode (Soot) | Flow obfuscation, opaque predicates, exception handler tricks | Open source | Fold dead handlers, predicate proving, decompile |

## E. .NET

| # | Tool | URL | Platforms | Mechanisms | Type | Authorized counter |
|---|---|---|---|---|---|---|
| 53 | ConfuserEx and forks | https://github.com/yck1509/ConfuserEx | .NET Framework mainly, forks vary | Renaming, CFF switch, constants/string encryption, anti-tamper, anti-debug, resource protection; KoiVM in some builds | Open source, original unmaintained | de4dot class deobfuscators, dnSpyEx/ILSpy, runtime string capture; VM variants need handler analysis |
| 54 | Dotfuscator | https://www.preemptive.com/products/dotfuscator/overview | .NET all, Xamarin, UWP | Overload induction renaming, string encryption, CFF, anti-tamper, anti-debug, RASP in Pro | Commercial, Community free tier | Deobfuscators, decompiler, behavior renaming |
| 55 | .NET Reactor | https://www.eziriz.com/ | .NET, Native AOT in recent versions | Renaming, string/resource encryption, CFF, virtualization, anti-tamper/debug, native stub, licensing | Commercial | Dedicated deobfuscators, runtime dump, VM trace |
| 56 | Eazfuscator.NET | https://www.gapotchenko.com/eazfuscator.net | .NET | Renaming, string encryption, CFF, code/data virtualization, resource encryption | Commercial | Runtime capture, deobfuscators partial, VM I/O mapping |
| 57 | SmartAssembly | https://www.red-gate.com/products/smartassembly/ | .NET | Renaming, string encoding, flow obfuscation, pruning, anti-tamper in Pro | Commercial | Decompiler plus deobfuscators |
| 58 | ArmDot | https://www.armdot.com/ | .NET | Renaming, string encryption, CFF, per run VM virtualization, anti-tamper | Commercial | VM handler analysis, runtime capture |
| 59 | Agile.NET | https://www.secureteam.net/ | .NET | Virtualization, code encryption, renaming, string encryption, licensing | Commercial | Runtime dump, VM tracing |
| 60 | Babel.NET | https://babelfor.net/ | .NET | Renaming, string/resource encryption, CFF, virtualization options | Commercial | Deobfuscators, runtime capture |
| 61 | Obfuscar | https://github.com/obfuscar/obfuscar | .NET | Renaming, light string XOR | Open source MIT | Decompiler, behavior renaming |

## F. Go, Rust, Flutter, React Native, Swift

| # | Tool | URL | Platforms | Mechanisms | Type | Authorized counter |
|---|---|---|---|---|---|---|
| 62 | garble | https://github.com/burrowers/garble | Go all targets | Identifier/package hashing, position stripping, build info removal, literal and embed obfuscation, tiny mode | Open source | GoReSym style type recovery, literal decoder emulation, behavior renaming; hashed names need seed |
| 63 | gobfuscate | https://github.com/unixpickle/gobfuscate | Go (older, GOPATH era) | Package/symbol hashing, string obfuscation | Open source BSD | Same as garble, older artifacts easier |
| 64 | Rust strip plus panic/LTO hardening | https://doc.rust-lang.org/cargo/reference/profiles.html | Rust native | Symbol stripping, debug removal, codegen unit merging; not obfuscation by itself | Built in | Ghidra/IDA, string and crate fingerprinting, runtime tracing |
| 65 | rustcrypt / obfuscate crates | https://docs.rs/crate/rustcrypt/latest | Rust | Compile time string obfuscation, struct encryption, opaque flow macros | Open source | Decoder oracle, memory capture at use, coverage |
| 66 | Flutter --obfuscate | https://docs.flutter.dev/deployment/obfuscate | Flutter Android/iOS/desktop | Dart symbol renaming, split debug info; no encryption | Built in | Dart AOT snapshot analysis (Blutter class tools), runtime tracing, channel sink slicing |
| 67 | Hermes bytecode | https://reactnative.dev/docs/hermes | React Native Android/iOS | JS ahead of time bytecode, minification; not encryption | Open source engine | Hermes disassembler/decompiler, bundle string anchors, bridge tracing |
| 68 | SwiftShield | https://github.com/rockbruno/swiftshield | iOS Swift source | Source renaming of types/methods via SourceKit; unmaintained, author warns against production | Open source GPL | Class dump, behavior renaming, conversion map if owned |
| 69 | PPiOS-Rename | https://github.com/ppios/ppios-rename | iOS ObjC/Swift | Symbol renaming | Open source | Runtime class dump, behavior renaming |

## Notes for the combined anti skill

- Identify first: APKiD/DIE style fingerprints, section names, shell libraries,
  export name entropy, DEX size versus app complexity, string plaintext presence.
- The universal order that survives all families: black box behavior, coverage,
  sink backward slice, decoder oracle, dump after unpack, deflatten/simplify,
  VM handler or I/O cloning last.
- Virtualization and white-box crypto are the only layers where full static
  recovery is routinely uneconomic; everything else yields to execution.
- RASP and attestation are environment trust, not code secrecy. Report them
  separately from logic recovery.
- Per build polymorphism means signatures and opcode tables do not transfer;
  behavior fingerprints do.
