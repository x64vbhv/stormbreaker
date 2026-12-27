# Classic research papers: obfuscation and deobfuscation

Research track for the Stormbreaker anti-obfuscation skill, 28 Dec 2026.
Scope: authorized analysis only (own builds, scoped engagements, CTF, open
source, malware sandbox). No license or paywall bypass material.
Verification: every entry was checked against a real listing (publisher page,
arXiv, USENIX, ACM, IEEE, ACL Anthology, author PDF, or a citing paper) during
this research pass. Entries checked only through a citing paper are marked
"verified via citation". URLs are copied from search results, not constructed.

Primitive map (from the Stormbreaker skill):
P1 renaming/metadata stripping, P2 string/constant encoding, P3 control-flow
flattening and opaque predicates, P4 MBA arithmetic, P5 dead code/decoys/honey,
P6 VM virtualization, P7 packing/encryption/sealed functions, P8 bytecode/native
compilation, P9 anti-debug/anti-VM/anti-hook, P10 integrity/self-seal,
P11 polymorphism, P12 anti-LLM budget layers, P13 RASP/attestation/honeypot,
P14 server relocation/white-box crypto, P15 watermarking.

Count: 38 papers (34 verified from a primary listing, 4 verified via citation),
including 3 surveys/SoKs plus one supporting similarity survey.

## 1. Obfuscation theory and taxonomy

### 1.1 A Taxonomy of Obfuscating Transformations
- Authors: Christian Collberg, Clark Thomborson, Douglas Low. Year: 1997.
- Venue: Technical Report 148, University of Auckland.
- URL: https://www.researchgate.net/publication/37987523_A_Taxonomy_of_Obfuscating_Transformations
- Key result: The founding catalog. Transformations split into layout, data,
  control, and preventive; quality measured by potency (human confusion),
  resilience (resistance to automatic deobfuscation), cost, and stealth.
- Adopt: Score every protection Stormbreaker meets on potency vs resilience vs
  cost. Most BLA-class layers are high potency, low resilience: they confuse
  readers and models, not execution. Primitives: all, taxonomy layer.

### 1.2 Watermarking, Tamper-Proofing, and Obfuscation: Tools for Software Protection
- Authors: Christian S. Collberg, Clark Thomborson. Year: 2002.
- Venue: IEEE Transactions on Software Engineering 28(8), 735-746.
- URL: https://cs.auckland.ac.nz/~cthombor/Pubs/01027797a.pdf
- Key result: Three attacks (reverse engineering, piracy, tampering) mapped to
  three defenses. Formalizes opaque predicates (opaquely true/false/unknown)
  and guard networks for tamper-proofing.
- Adopt: Classify the goal before analysis: logic recovery, tamper evidence,
  or origin tracing need different evidence. Opaque predicate notation and
  guard-network thinking for P3, P10, P15.

### 1.3 On the (Im)possibility of Obfuscating Programs
- Authors: Boaz Barak, Oded Goldreich, Russell Impagliazzo, Steven Rudich,
  Amit Sahai, Salil Vadhan, Ke Yang. Year: 2001 (JACM version 2012).
- Venue: CRYPTO 2001, LNCS 2139, 1-18. DOI 10.1007/3-540-44647-8_1.
- URL: https://eprint.iacr.asia/2001/069
- Key result: Virtual-black-box obfuscation is impossible in general, even
  hiding one bit, even with unbounded obfuscator time. Proposed
  indistinguishability obfuscation as the weaker notion that escapes the proof.
- Adopt: The honest ceiling statement. Practical obfuscation buys cost, never
  secrecy; anything shipped can in principle be learned from execution plus
  code. Stormbreaker reports cost raised, never "unbreakable" or "fully
  recovered" beyond evidence. Primitives: all, epistemology layer.

### 1.4 Breaking Abstractions and Unstructuring Data Structures
- Authors: Christian Collberg, Clark Thomborson, Douglas Low. Year: 1998.
- Venue: IEEE International Conference on Computer Languages.
- URL: https://www.researchgate.net/publication/3746603_Breaking_abstractions_and_unstructuring_data_structures
- Key result: Data obfuscation catalog: split/merge variables and arrays,
  change encodings, promote scalars to objects, obfuscate strings, integers,
  booleans, class and inheritance relations.
- Adopt: Expect data representation itself to lie. Recover values at use sites
  (sinks) rather than trusting stored form; decoder-oracle collection applies
  to data encodings, not only strings. Primitives: P1, P2.

### 1.5 A Survey of Control-Flow Obfuscations (survey 1 of 3)
- Authors: Anirban Majumdar, Clark Thomborson, Stephen Drape. Year: 2006.
- Venue: ICISS 2006, LNCS 4332, 353-356.
- URL: http://profs.sci.univr.it/~giaco/download/Watermarking-Obfuscation/survey%20control%20flow.pdf
- Key result: Short survey of control-flow obfuscation; highlights dispatcher
  model and opaque predicates as the two transforms with provable properties.
  Notes algebraic opaque predicates fall to pattern matching once known.
- Adopt: Pattern-match known algebraic predicates first (x(x+1) even class),
  SMT second, dynamic evaluation always as ground truth. Primitive: P3.

### 1.6 Code Obfuscation Against Symbolic Execution Attacks
- Authors: Sebastian Banescu, Christian Collberg, Vijay Ganesh, Zack Newsham,
  Alexander Pretschner. Year: 2016.
- Venue: ACSAC 2016, 189-200.
- URL: https://www.acsac.org/2016/program-files/s167.html
- Key result: Over 5,000 obfuscated C programs, semantics-preserving transforms
  including virtualization stand little chance against symbolic-execution
  deobfuscation. Transforms that subtly change acceptable behavior are the
  ones that break symbolic attacks.
- Adopt: Symbolic/concolic execution is a first-class counter, not a last
  resort, for semantics-preserving protection. Watch for behavior-changing
  transforms (honeypot responses, P13) where symbolic results need dynamic
  cross-checks. Primitives: P3, P4, P6.

### 1.7 Predicting the Resilience of Obfuscated Code Against Symbolic Execution Attacks via Machine Learning
- Authors: Sebastian Banescu, Christian Collberg, Alexander Pretschner.
  Year: 2017.
- Venue: USENIX Security 2017, 661-678.
- URL: https://mediatum.ub.tum.de/1368111
- Key result: Attack time is predictable: graph community structure of
  symbolic path constraints beats cyclomatic complexity; best model predicts
  deobfuscation seconds with over 90% accuracy for 80% of programs.
- Adopt: Budget estimation before deep work. Cheap structural features of the
  constraint/CFG graph estimate whether symbolic attack is minutes or days;
  route to synthesis or black-box equivalence when predicted cost is high.
  Primitives: P3, P6, budget discipline.

## 2. Control-flow flattening, opaque predicates, deflattening

### 2.8 CaDeCFF: Compiler-Agnostic Deobfuscator of Control Flow Flattening
- Authors: Weiyu Dong, Jian Lin, Rui Chang, Ruimin Wang. Year: 2022.
- Venue: Internetware 2022, ACM. DOI 10.1145/3545258.3545269.
- URL: https://dl.acm.org/doi/fullHtml/10.1145/3545258.3545269
- Key result: Compiler optimization breaks pattern-based deflatteners.
  CaDeCFF identifies useful blocks by data-flow analysis of the state
  variable, recovers the CFG by selective symbolic execution, patches by
  binary-tree code generation. Success rate 39.77% to 99.62% over prior tools.
- Adopt: The deflattening recipe: find state variable by data flow, not by
  shape; selective symbolic execution per block to read next-state values;
  rebuild edges; verify against execution. Primitive: P3.

### 2.9 Formal Verification of Control-Flow Graph Flattening
- Authors: Sandrine Blazy, Alix Trieu. Year: 2016.
- Venue: CPP 2016 (Certified Programs and Proofs).
- URL: http://www.irisa.fr/celtique/ext/cfg-flatten/cpp2016.pdf
- Key result: Flattening as used by state-of-the-art obfuscators, formalized
  and proven semantics-preserving in Coq inside CompCert.
- Adopt: Flattening is a semantics-preserving rewrite with a dispatcher and a
  program-counter variable by construction. That structure is the recovery
  handle: one state variable, cases are original blocks. Primitive: P3.

### 2.10 Manufacturing Cheap, Resilient, and Stealthy Opaque Constructs
- Authors: Christian Collberg, Clark Thomborson. Year: 2009.
- Venue: ACM SIGPLAN Notices / POPL 2009.
- Verified via citation: Aspire-FP7 publication database listing.
- Key result: Opaque constructs built from aliasing and other hard static
  analysis problems, designed to be cheap, resilient, and stealthy.
- Adopt: Stealthy predicates will not pattern-match. Dynamic evaluation over
  many runs plus SMT with concrete seed values is the reliable classifier:
  always-true, always-false, or genuinely input-dependent. Primitive: P3, P5.

## 3. MBA simplification

### 3.11 Defeating MBA-Based Obfuscation (SSPAM)
- Authors: Ninon Eyrolles, Louis Goubin, Marion Videau. Year: 2016.
- Venue: SPRO 2016 (CCS workshop). DOI 10.1145/2995306.2995308.
- URL: http://library.usc.edu.ph/ACM/SIGSAC%202017/spro/p27.pdf
- Key result: Defines MBA size and alternance; SSPAM combines term-rewriting
  pattern matching with arithmetic simplification and Z3-backed flexible
  matching. Simplifies published MBA examples thought very difficult.
- Adopt: Two-layer view of MBA: operator rewriting layer and constant encoding
  layer need different tools. Flexible matching with SMT constants. Primitive: P4.

### 3.12 NeuReduce: Reducing Mixed Boolean-Arithmetic Expressions by Recurrent Neural Network
- Authors: Weijie Feng, Binbin Liu, Dongpeng Xu, Qilong Zheng, Yun Xu.
  Year: 2020.
- Venue: Findings of EMNLP 2020, 635-644. DOI 10.18653/v1/2020.findings-emnlp.56.
- URL: https://aclanthology.org/2020.findings-emnlp.56.pdf
- Key result: Seq2seq neural simplification trained on 1M generated MBA pairs;
  up to about 97% accuracy on their test set, 0.02-0.43s per expression,
  beating Arybo, SSPAM, Syntia on that benchmark.
- Adopt: Neural candidate generation is legitimate if every candidate is
  verified by SMT or differential evaluation before trust. Unverified model
  output is a guess, same rule as LLM deobfuscation. Primitive: P4.

### 3.13 MBA-Blast: Unveiling and Simplifying Mixed Boolean-Arithmetic Obfuscation
- Authors: Binbin Liu, Junfu Shen, Jiang Ming, Qilong Zheng, Jing Li,
  Dongpeng Xu. Year: 2021.
- Venue: USENIX Security 2021.
- URL: https://par.nsf.gov/servlets/purl/10318190
- Key result: Demystifies MBA mechanism: two-way transformation between 1-bit
  and n-bit forms. Arithmetic reduction in 1-bit space simplifies expressions
  to normal form; in their comparison, 100% correct at 0.009s average versus
  SSPAM 65.2s and Syntia 8.9s on Dataset 1.
- Adopt: Algebraic normal-form reduction before synthesis or SMT. Linear MBA
  is a solved problem; spend no model tokens reading it. Primitive: P4.

### 3.14 Efficient Deobfuscation of Linear Mixed Boolean-Arithmetic Expressions (SiMBA)
- Authors: Benjamin Reichenwallner, Peter Meerwald-Stadler. Year: 2022.
- Venue: CheckMATE 2022 (CCS workshop), 19-28. DOI 10.1145/3560831.3564256.
  arXiv:2209.06335.
- URL: https://pmeerw.net/pubs/Reichenwallner22a.pdf
- Key result: Surprisingly simple algorithm deobfuscates all linear MBAs,
  misses no simple solutions, fraction of MBA-Blast/MBA-Solver runtime.
  Linear MBA is fully determined by values on zeros and ones.
- Adopt: Default linear-MBA simplifier. Evaluate-on-{0,1} insight also powers
  black-box fitting of unknown arithmetic. Primitive: P4.

### 3.15 Simplification of General Mixed Boolean-Arithmetic Expressions (GAMBA)
- Authors: Benjamin Reichenwallner, Peter Meerwald-Stadler. Year: 2023.
- Venue: WoRMA 2023 (EuroS&P workshop). arXiv:2305.06763.
- URL: https://ar5iv.labs.arxiv.org/html/2305.06763
- Key result: Extends SiMBA by algebraic rewriting to nonlinear MBA; simplifies
  public datasets to ground truth in most cases, surpassing peer tools;
  500/500 exact on the QSynth dataset at about 8.9ms average.
- Adopt: GAMBA-class general simplifier as the MBA stage; synthesis and SMT
  only for what algebra leaves. Primitive: P4.

### 3.16 Simplifying MBA Expression Using E-Graphs
- Authors: Seoksu Lee, Hyeongchang Jeon, Eun-Sun Cho. Year: 2024.
- Venue: arXiv:2404.05431.
- URL: https://arxiv.org/html/2404.05431v1
- Key result: E-graph term rewriting holds many equivalent forms at once;
  82.7% success on Tigress set, 98.4% on QSynth custom set, faster than GAMBA
  on several sets in their comparison.
- Adopt: E-graph rewriting as an alternative simplifier engine; equality
  saturation is also the right frame for instruction-substitution cleanup.
  Primitive: P4.

## 4. VM-based protection and devirtualization

### 4.17 Deobfuscation of Virtualization-Obfuscated Software: A Semantics-Based Approach
- Authors: Kevin Coogan, Gen Lu, Saumya Debray. Year: 2011.
- Venue: ACM CCS 2011, 275-284.
- URL: https://www2.cs.arizona.edu/people/debray/Publications/ccs-unvirtualize.pdf
- Key result: Inside-out approach: from a trace, keep instructions that affect
  observable behavior (system interaction and values flowing into it), discard
  interpreter machinery. No VM model needed; encouraging results on real
  malicious code.
- Adopt: Sink-backward slicing is academically the core move, not a heuristic.
  Observable behavior first, interpreter never. Primitive: P6, P5.

### 4.18 A Generic Approach to Automatic Deobfuscation of Executable Code
- Authors: Babak Yadegari, Brian Johannesmeyer, Benjamin Whitely, Saumya
  Debray. Year: 2015.
- Venue: IEEE S&P 2015, 674-691.
- URL: https://bjohannesmeyer.github.io/assets/sp15.pdf
- Key result: Assumption-free deobfuscation: dynamic taint from inputs to
  outputs, semantics-preserving trace simplification, CFG reconstruction.
  Handles emulation-based obfuscation, runtime unpacking, ROP, and Themida
  samples prior approaches could not.
- Adopt: The generic pipeline shape: identify I/O, taint, simplify trace,
  rebuild CFG, prune spurious paths. One pipeline, many protections.
  Primitives: P6, P7, P3.

### 4.19 Symbolic Deobfuscation: From Virtualized Code Back to the Original
- Authors: Jonathan Salwan, Sebastien Bardin, Marie-Laure Potet. Year: 2018.
- Venue: DIMVA 2018.
- URL: https://binsec.github.io/assets/publications/papers/2018-dimva.pdf
- Key result: Taint plus dynamic symbolic execution plus path coverage plus
  LLVM recompilation recovers a devirtualized program close to original size.
  920 Tigress-protected binaries (20 hashes x 46 options) reconstructed
  correctly; Tigress Challenge solved automatically.
- Adopt: For small pure functions, full recovery is realistic: symbolize
  inputs, concretize everything untainted, explore paths, lift to IR,
  recompile, differential-test. State scope honestly: few-path functions.
  Primitive: P6.

### 4.20 VMHunt: A Verifiable Approach to Partially-Virtualized Binary Code Simplification
- Authors: Dongpeng Xu, Jiang Ming, Yu Fu, Dinghao Wu. Year: 2018.
- Venue: ACM CCS 2018, 442-458. DOI 10.1145/3243734.3243827.
- URL: https://faculty.ist.psu.edu/wu/papers/vmhunt-ccs18.pdf
- Key result: VM entry/exit context-switch patterns locate virtualized
  boundaries without interpreter assumptions; slicing plus multiple-granularity
  symbolic execution simplifies traces by orders of magnitude, with verifiable
  symbolic formulas. Evaluated on Code Virtualizer, VMProtect, EXECryptor,
  Themida.
- Adopt: Boundary detection before handler analysis; simplification results
  must carry a checkable formula, not just cleaner-looking code. Primitive: P6.

### 4.21 SoK: Automatic Deobfuscation of Virtualization-Protected Applications (survey 2 of 3)
- Authors: Patrick Kochberger, Sebastian Schrittwieser, Stefan Schweighofer,
  Peter Kieseberg, Edgar R. Weippl. Year: 2021.
- Venue: ARES 2021. DOI 10.1145/3465481.3465772.
- URL: http://eprints.cs.univie.ac.at/7012/1/3465481.3465772.pdf
- Key result: Systematization of virtualization deobfuscation with a novel
  classification; automatic deobfuscation is possible in specific scenarios,
  not in general.
- Adopt: Use its classification to route: handler analysis, trace
  simplification, symbolic execution, synthesis, IR lifting. Scenario limits
  stated up front. Primitive: P6.

### 4.22 Loki: Hardening Code Obfuscation Against Automated Attacks
- Authors: Moritz Schloegel, Tim Blazytko, Moritz Contag, Cornelius
  Aschermann, Julius Basler, Thorsten Holz, Ali Abbasi. Year: 2022.
- Venue: USENIX Security 2022, 3055-3073. arXiv:2106.08913.
- URL: https://www.usenix.org/conference/usenixsecurity22/presentation/schloegel
- Key result: The hardening benchmark. Dead-code elimination alone shrinks
  VMProtect/Themida handlers 50-56% but Loki only about 1%. Merged semantics
  with per-instance keys, synthesized verified MBA, superoperators cut
  program-synthesis success to 19% (Tigress 67%).
- Adopt: Know the ceiling: against Loki-class hardening, automated recovery
  mostly fails and black-box equivalence is the deliverable. Also adopt its
  attack framework order: taint, slicing, symbolic, synthesis, measure each.
  Primitives: P6, P4, P11.

### 4.23 Devmp: A Virtual Instruction Extraction Method for Commercial Code Virtualization Obfuscators
- Authors: not captured in listing snippet. Year: 2025.
- Venue: ACM, DOI 10.1145/3755881.3755892.
- URL: https://dl.acm.org/doi/10.1145/3755881.3755892
- Key result: DBI traces plus offline handler partitioning plus symbolic
  execution extracts virtual instructions with semantics; on VMProtect 2.x/3.x
  test programs, 28.49% higher virtual-instruction recognition than VMP
  Analysis Plugin and NoVmpy baselines.
- Adopt: Handler extraction is a measurable subproblem; report recognition
  rate, and note opaque predicates and computed jumps remain gaps.
  Primitive: P6. Author list unverified in this pass.

## 5. Symbolic, concolic, and synthesis-based deobfuscation

### 5.24 Syntia: Synthesizing the Semantics of Obfuscated Code
- Authors: Tim Blazytko, Moritz Contag, Cornelius Aschermann, Thorsten Holz.
  Year: 2017.
- Venue: USENIX Security 2017, 643-659.
- URL: https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/blazytko
- Key result: MCTS-guided program synthesis over trace windows learns semantics
  from I/O samples: 489/500 MBA expressions, over 94% of VMProtect and Themida
  arithmetic handlers, plus ROP gadgets.
- Adopt: Synthesis treats code as oracle: syntax complexity stops mattering,
  only semantic complexity counts. Split traces at indirect transfers; verify
  synthesized expressions beyond samples. Primitives: P4, P6.

### 5.25 QSynth: A Program Synthesis Based Approach for Binary Code Deobfuscation
- Authors: Robin David, Luigi Coniglio, Mariano Ceccato. Year: 2020.
- Venue: BAR 2020 (NDSS workshop). DOI 10.14722/bar.2020.23009.
- URL: https://robindavid.github.io/assets/pdf/bar-2020.pdf
- Key result: Dynamic symbolic execution plus dataflow extraction plus offline
  enumerative synthesis with precomputed lookup tables; synthesizes MBA,
  data-encoding, and virtualization cases, about 20x faster than Syntia with
  better accuracy in their comparison; weak on constants and encoded data.
- Adopt: Combine, do not choose: DSE captures semantics, synthesis compresses
  syntax. Precompute synthesis tables once, reuse across artifacts.
  Primitives: P4, P2, P6.

### 5.26 Symbolic Execution of Obfuscated Code
- Authors: Babak Yadegari, Saumya Debray. Year: 2015.
- Venue: ACM CCS 2015.
- Verified via citation: referenced in VM-devirtualization literature lists.
- Key result: Symbolic execution adapted to obfuscated code paths, companion
  to the S&P 2015 generic deobfuscation work.
- Adopt: Concolic execution following real paths through dispatchers and
  decoders; path constraints as the deflattening evidence. Primitives: P3, P6.

## 6. Anti-debug, anti-tamper, analyst detection

### 6.27 Malware Dynamic Analysis Evasion Techniques: A Survey (survey 3 of 3)
- Authors: Amir Afianian, Salman Niksefat, Babak Sadeghiyan, David Baptiste.
  Year: 2018 (ACM Computing Surveys version 2019).
- Venue: arXiv:1811.01190.
- URL: https://arxiv.org/pdf/1811.01190
- Key result: Classification of evasion: anti-debugging for manual analysis
  (direct detection, deductive detection, debugger evasion), sandbox
  fingerprinting and reverse-Turing tactics for automated analysis.
- Adopt: Enumerate check families before instrumenting; multi-profile
  differential capture as standard, because single-profile evidence may be
  the honeypot. Primitives: P9, P13.

### 6.28 U Can't Debug This: Detecting JavaScript Anti-Debugging Techniques in the Wild
- Authors: Marius Musch, Martin Johns. Year: 2021.
- Venue: USENIX Security 2021.
- URL: https://www.usenix.net/system/files/sec21-musch.pdf
- Key result: Systematizes 9 JS anti-debugging techniques; about 1 in 550 top
  sites use severe measures; deterministic replay plus coverage comparison
  detects timing-based DevTools detection; about 12% of suspicious sites run
  different code under analysis.
- Adopt: Deterministic replay with coverage diffing as the analyst-detection
  detector, in JS and beyond. If coverage changes when tooling attaches, the
  artifact is profile-aware; report per-profile. Primitives: P9, P13.

### 6.29 Automatic Detection and Bypassing of Anti-Debugging Techniques for Microsoft Windows Environments
- Authors: Juhyun Park, Yun-Hwan Jang, Soohwa Hong, Yongsu Park. Year: 2019.
- Venue: Advances in Electrical and Computer Engineering 19(2).
- URL: https://www.researchgate.net/publication/333577831_Automatic_Detection_and_Bypassing_of_Anti-Debugging_Techniques_for_Microsoft_Windows_Environments
- Key result: Pin-based scheme finds suspicious chunks, matches anti-debug
  category (API, instruction, other), neutralizes; bypassed all anti-debug
  routines in 17 commercial protectors including Safengine in their tests.
- Adopt: DBI emulation itself neutralizes many checks; categorize checks
  before fighting them one by one. Primitive: P9.

## 7. White-box cryptography

### 7.30 White-Box Cryptography and an AES Implementation
- Authors: Stanley Chow, Philip Eisen, Harold Johnson, Paul C. van Oorschot.
  Year: 2002.
- Venue: SAC 2002, LNCS 2595. DOI 10.1007/3-540-36492-7_17.
- URL: https://link.springer.com/chapter/10.1007/3-540-36492-7_17
- Key result: Founding white-box construction: AES as key-dependent lookup
  tables composed with random bijections, cryptographic boundary pushed into
  the containing application.
- Adopt: Recognize table-network crypto on sight; do not read tables.
  Grey-box attacks below are the counter. Primitive: P14.

### 7.31 White-Box Cryptography: Don't Forget About Grey-Box Attacks
- Authors: Estuardo Alpirez Bock, Joppe W. Bos, Chris Brzuska, Charles Hubain,
  Wil Michiels, Cristofaro Mune, Eloi Sanfelix Gonzalez, Philippe Teuwen,
  Alexander Treff. Year: 2016 (Journal of Cryptology 2019).
- Venue: ASIACRYPT 2016; J. Cryptology 32, 1095-1143.
  DOI 10.1007/s00145-019-09315-1.
- URL: https://www.iacr.org/cryptodb/data/paper.php?pubkey=30120
- Key result: Differential Computation Analysis (software DPA over DBI memory
  traces) and Differential Fault Analysis extract keys from public white-box
  AES/DES implementations without knowing table structure or heavy RE.
- Adopt: For white-box crypto in authorized scope, trace statistics and fault
  injection beat code reading. Otherwise I/O equivalence and honest ceiling.
  Primitive: P14.

## 8. Packer unpacking

### 8.32 PolyUnpack: Automating the Hidden-Code Extraction of Unpack-Executing Malware
- Authors: Paul Royal, Mitch Halpin, David Dagon, Robert Edmonds, Wenke Lee.
  Year: 2006.
- Venue: ACSAC 2006.
- Verified via citation: described in Renovo and entropy-unpacking related work.
- Key result: Static model of expected execution versus single-stepped real
  execution; instructions outside the static model are runtime-generated code.
- Adopt: Static-model versus dynamic-trace diff as a generic generated-code
  detector, packer-agnostic. Primitive: P7.

### 8.33 Renovo: A Hidden Code Extractor for Packed Executables
- Authors: Min Gyung Kang, Pongsin Poosankam, Heng Yin. Year: 2007.
- Venue: ACM WORM 2007, 46-53.
- URL: https://bitblaze.cs.berkeley.edu/papers/renovo.pdf
- Key result: Shadow memory in an emulator tracks written bytes; when
  execution enters written memory, extract it and reset to find next layer.
  On malware samples extracted 366 versus PolyUnpack 171 in their comparison.
- Adopt: Write-then-execute is the unpacking invariant. Layer-by-layer
  extraction with reset; hidden code must exist in memory to run. Primitive: P7.

### 8.34 OmniUnpack: Fast, Generic, and Safe Unpacking of Malware
- Authors: Lorenzo Martignoni, Mihai Christodorescu, Somesh Jha. Year: 2007.
- Venue: ACSAC 2007.
- Verified via citation: described in entropy-unpacking related work.
- Key result: Page-protection tracking of written-then-executed pages at low
  overhead, stopping at first harmful action for detector handoff.
- Adopt: Page-granularity W^X tracking when byte granularity is too slow;
  granularity versus precision is a stated trade-off. Primitive: P7.

### 8.35 Generic Unpacking Using Entropy Analysis
- Authors: Guhyeon Jeong, Euijin Choo, Joosuk Lee, Munkhbayar Bat-Erdene,
  Heejo Lee. Year: 2010.
- Venue: MALWARE 2010 (IEEE), 114-119.
- URL: https://ccs.korea.ac.kr/pds/MALCON10.pdf
- Key result: Entropy profile locates original entry point without packer
  signatures; 72% of 110 packed executables.
- Adopt: Entropy curve as a cheap triage signal for packed regions and OEP
  candidates, never as proof; garbage data can spoof it. Primitive: P7.

## 9. Binary code similarity

### 9.36 Neural Network-Based Graph Embedding for Cross-Platform Binary Code Similarity Detection (Gemini)
- Authors: Xiaojun Xu, Chang Liu, Qian Feng, Heng Yin, Le Song, Dawn Song.
  Year: 2017.
- Venue: ACM CCS 2017, 363-376. DOI 10.1145/3133956.3134018. arXiv:1708.06525.
- URL: http://export.arxiv.org/abs/1708.06525
- Key result: Attributed CFG embeddings via Structure2vec and Siamese
  training; large accuracy margins over Genius and embedding generation
  3-4 orders of magnitude faster.
- Adopt: Function identity by embedding and behavior, not names: match
  renamed, stripped, cross-platform functions against known libraries.
  Primitives: P1, P11.

### 9.37 SAFE: Self-Attentive Function Embeddings for Binary Similarity
- Authors: Luca Massarelli, Giuseppe Antonio Di Luna, Fabio Petroni, Roberto
  Baldoni, Leonardo Querzoni. Year: 2019.
- Venue: DIMVA 2019.
- URL: https://iris.uniroma1.it/bitstream/11573/1285253/1/Massarelli_Postprint_SAFE_2019.pdf
- Key result: Self-attentive embeddings directly on instructions, no CFG
  construction; 6-29% improvement over Gemini depending on task; 95% semantic
  class accuracy on 15K functions in their test.
- Adopt: Cheap instruction-sequence embeddings for first-pass function
  triage and semantic class guesses, verified by behavior before trust.
  Primitives: P1, P11.

### 9.38 A Survey of Binary Code Similarity Detection Techniques
- Authors: Liting Ruan et al. Year: 2024.
- Venue: Electronics 13(9), 1715. DOI 10.3390/electronics13091715.
- URL: https://www.mdpi.com/2079-9292/13/9/1715
- Key result: Survey of graph-based (BinDiff lineage), embedding, and deep
  learning similarity methods, with obfuscation and compiler variation as
  core challenges. Counted as supporting survey beyond the 3 above.
- Adopt: Method selection table for similarity tasks; graph isomorphism for
  same-compiler diffs, embeddings for cross-platform and obfuscated matches.
  Primitives: P1, P11.

## Top 10 techniques Stormbreaker should adopt

1. Sink-backward slicing from observable behavior (Coogan 2011, Yadegari 2015).
   Keep what affects outputs, discard interpreter and decoy machinery. P5, P6.
2. Taint-guided trace simplification plus CFG reconstruction as the generic
   pipeline (Yadegari 2015). One pipeline across VM, packing, ROP. P6, P7.
3. Symbolic/concolic execution as a primary counter for semantics-preserving
   transforms, with behavior-change warnings (Banescu 2016). P3, P4, P6.
4. Algebraic MBA simplification stack: SiMBA for linear, GAMBA for general,
   e-graphs as alternative; synthesis and SMT only for the residue
   (MBA-Blast 2021, SiMBA 2022, GAMBA 2023). P4.
5. Program synthesis from I/O oracles for handlers and expressions, always
   verified beyond samples (Syntia 2017, QSynth 2020). P4, P6.
6. State-variable data-flow deflattening with selective symbolic execution
   (CaDeCFF 2022). Shape matching fails under optimization; data flow does not. P3.
7. Write-then-execute unpacking with layer reset (Renovo 2007, PolyUnpack
   2006, OmniUnpack 2007). Hidden code must materialize to run. P7.
8. Deterministic replay plus coverage diffing to detect analyst-aware
   behavior, multi-profile evidence as standard (Musch and Johns 2021,
   Afianian survey 2018). P9, P13.
9. Grey-box statistics over code reading for white-box crypto: DCA trace
   correlation and DFA fault injection in authorized scope (Bos et al. 2016).
   Otherwise I/O equivalence and stated ceiling. P14.
10. Resilience and cost accounting in every report: potency versus resilience
    versus cost (Collberg 1997), attack-time prediction from constraint-graph
    structure (Banescu 2017), impossibility ceiling stated plainly
    (Barak et al. 2001), Loki 2022 as the measured hard end. All primitives.

## Honest limits from the literature

- No general obfuscation security proof exists (Barak et al.); protection is
  measured in attacker cost only.
- Automatic devirtualization works in specific scenarios, not in general
  (SoK 2021); Loki-class hardening cuts synthesis success to 19% (Loki 2022).
- Semantics-changing transforms and analyst honeypots break pure symbolic
  and single-profile dynamic evidence (Banescu 2016, Musch and Johns 2021).
- Server-relocated logic and strong white-box designs have ceilings that
  analysis cannot cross; protocol analysis and I/O equivalence are the
  deliverable there.
