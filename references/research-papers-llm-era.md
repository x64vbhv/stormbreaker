# Stormbreaker research papers track: LLM-era papers

Date: 28 Dec 2026 IST. Scope: authorized reverse engineering and auditing only.
Focus 2023-2026, one foundational 2021 exception marked. Every entry below was
verified from a real arXiv, venue, or publisher listing found in search; measured
results are paper-reported, not independently reproduced here. Vendor-authored
and preprint status is labeled where it matters.

Count: 33 papers.

## A. Anti-LLM protection and obfuscation evaluated against LLMs

### A1. Acoda: Adversarial Code Obfuscation for Defending against LLM-based Analysis
- Authors: Hongzhou Rao, Zikan Dong, Yanjie Zhao, Haodong Li, Haoyu Wang. 2026.
- Venue: ICSE-Companion 2026. arXiv:2606.11755. https://arxiv.org/pdf/2606.11755
- Measured: 8 semantics-preserving obfuscation methods exploiting safety alignment
  and token-based processing; attack success rate up to 70% across 7 LLMs
  (GPT-4o, DeepSeek, Qwen, Llama, Gemma class), strong cross-model transfer,
  minimal runtime overhead. Models induced to refuse or misinterpret analysis.
- Stormbreaker adopt: refusal-bait and safety-trigger identifiers are a named
  primitive. Deterministic pre-pass must substitute bait identifiers before any
  model reads code; a refusal during analysis is evidence of planted bait, not a
  stopping point. Re-run on the substituted copy.

### A2. Robustness and Trade-offs for Code LLMs on Protected Code
- Authors: Jin Wen, Yuejun Guo, Yujie Ma, Qiang Hu, Maxime Cordy. 2026.
- Venue: ISSRE 2026 accepted. arXiv:2609.04220. https://arxiv.org/abs/2609.04220
- Measured: 7 code LLMs, C++/Go/Java/JavaScript, 5 obfuscation methods, plain vs
  obfuscated vs deobfuscated protocols. Direct inference on obfuscated code often
  matches or beats inference on restored code; GPT-4.1 and Qwen3-Coder-30B retain
  about 90% Pass@1 on obfuscated translation. Same-model deobfuscation recovers
  some failures but degrades many already-succeeding cases.
- Stormbreaker adopt: do not deobfuscate by default. Try direct analysis on the
  protected artifact first; deobfuscation is a targeted tool for specific
  questions, and its output must be execution-checked because restoration itself
  introduces errors. Evaluate with execution metrics, not static similarity.

### A3. From Binary to Source Code: Measuring LLMs Reverse Engineering Capabilities on Obfuscated Binaries
- Authors: David Schmidt, Patrick Felbauer, Gabriel Gegenhuber, Philip König,
  Sebastian Raubitzek, Georg Goldenits, Sebastian Schrittwieser. 2026.
- Venue: arXiv preprint. arXiv:2612.05213. https://arxiv.org/abs/2612.05213v1
- Measured: 40 C programs with hidden backdoor functionality, 18 Tigress options
  singly and paired, frontier LLM with Ghidra and Binary Ninja via MCP.
  Functionally equivalent reconstruction up to 91.7% at extra-high reasoning;
  virtualization strongest, execution pass rate down to 78.8%. Ghidra settings
  cost up to 59.7% more tokens than Binary Ninja for similar results.
- Stormbreaker adopt: decompiler choice is a token-budget decision, measure it.
  Virtualization remains the hardest layer; price VM work honestly. Backdoor-style
  hidden functionality in benchmarks is the model for differential testing:
  reconstruction must match on inputs designed to expose partial recovery.

### A4. Predicting LLM Deobfuscation Failure from Structural Code Complexity
- Authors: Sebastian Raubitzek, Ammara Zamir, David Schmidt, Philip König,
  Paolo Falcarin, Claudio Lucchese, Kevin Mallinger, Sebastian Schrittwieser. 2026.
- Venue: arXiv preprint. arXiv:2612.19865. https://arxiv.org/abs/2612.19865
- Measured: 12,372 Tigress-protected samples, 27.06% deobfuscation failures;
  classifier on 56 structural features predicts failure at 0.866 balanced
  accuracy, 0.82 failure recall. Resistance concentrates in single large
  functions, many compound conditionals, few loops, few parameters.
- Stormbreaker adopt: triage by structure before spending tokens. Large monolithic
  functions with dense conditionals get execution-first treatment and smaller
  slices; do not feed them whole to a model and expect recovery.

### A5. Deconstructing Obfuscation: A four-dimensional framework for evaluating LLM assembly deobfuscation
- Author: Anton Tkachenko (Promon, vendor-affiliated, label accordingly). 2025.
- Venue: arXiv preprint. https://arxiv.org/html/2505.19887v1
- Measured: 7 commercial LLMs against bogus control flow, instruction
  substitution, control-flow flattening, and combined. Three-tier resistance:
  bogus control flow low, flattening moderate, instruction substitution and
  combined high. Five recurring error patterns: predicate misinterpretation,
  structural mapping, control-flow misinterpretation, arithmetic transformation,
  constant propagation errors.
- Stormbreaker adopt: expect those five error classes in any LLM deobfuscation
  output and check for them explicitly. Instruction substitution (MBA class)
  needs simplifiers and SMT, not model reading.

### A6. Digital Camouflage: The LLVM Challenge in LLM-Based Malware Detection
- Authors: Ekin Böke, Simon Torka. 2025. arXiv:2509.16671.
  https://arxiv.org/pdf/2509.16671
- Measured: GPT-4o, Gemini Flash 2.5, Claude Sonnet 4 on 40 C functions under
  LLVM control-flow flattening, bogus control flow, instruction substitution,
  split basic blocks. Precision, recall, F1 drop significantly after
  transformation; models misled by compiler-level obfuscation.
- Stormbreaker adopt: LLM classification of obfuscated code is unreliable as a
  verdict. Use it as a lead generator only; behavior and execution decide.

### A7. Do Machines Struggle Where Humans Do? LLM and Human Comprehension of Obfuscated Code
- Authors: Jack Le, Anh H.N. Nguyen, Tien N. Nguyen. 2026.
  https://arxiv.org/pdf/2606.31725
- Measured: five obfuscation tiers, Python and JavaScript. Reasoning-tuned models
  align with human difficulty patterns; instruction and coder-tuned models show
  near-zero correlation. Flattening damage scales with state-space complexity;
  adversarial renaming damages through semantic displacement plus identifier
  interference. Reasoning trace length tracks task difficulty.
- Stormbreaker adopt: model choice matters by task; reasoning models for
  comprehension questions. Adversarial renaming is worse than neutral renaming:
  identifier substitution pre-pass should neutralize misleading names, not just
  long ones.

### A8. When Names Disappear: Revealing What LLMs Actually Understand About Code
- Authors: Cuong Chi Le, Minh V.T. Pham, Cuong Duc Van, Hoang N. Phan,
  Huy N. Phan, Tien N. Nguyen. 2025. arXiv:2510.03178.
  https://overfitted.cloud/pdf/2510.03178
- Measured: semantics-preserving obfuscation suite (alpha-renaming, ambiguous,
  cross-domain, misleading identifiers) severely degrades summarization into
  line-by-line narration and also reduces execution-task performance, exposing
  identifier leakage and memorization shortcuts. Releases CLASSEVAL-OBF.
- Stormbreaker adopt: names are a leakage channel in both directions. Strip or
  substitute identifiers before asking a model what code does, then verify
  against execution; otherwise the model may be reading the label, or the lie.

### A9. More Context, Mixed Results: Evaluating LLMs for Identifier Recovery and Code Deobfuscation
- Authors: Simon Queyrut, Valerio Schiavoni, Giuseppe Antonio Di Luna,
  Daniele Cono D'Elia, Leonardo Querzoni, Pascal Felber. 2026.
  arXiv:2611.19043. https://arxiv.org/abs/2611.19043?context=cs.AI
- Measured: 51 Java projects, 3 obfuscators, 6 context settings. Agentic
  retrieval detection F1 91.56%; exact name recovery peaks at only 16.42%
  overall, 32.93% for fields. Class identifiers hardest, detection F1 48.48%.
  Larger methods hinder recovery; control-flow obfuscation degrades more than
  string encryption. More context costs more tokens and is not always better.
- Stormbreaker adopt: exact original names are mostly unrecoverable; do not
  promise them. Rename by observed role. Retrieve context agentically and
  narrowly instead of dumping whole files.

### A10. Simplicity by Obfuscation: Evaluating LLM-Driven Code Transformation
- Venue: EASE 2025. https://arxiv.org/html/2504.14024v1
- Measured: Claude-3.5-Sonnet, Gemini-1.5, GPT-4-Turbo obfuscating 30 Python
  functions; GPT-4-Turbo few-shot 81% pass vs 29% standard. Counter-intuitive
  obfuscation by simplification: models reduce cyclomatic complexity.
- Stormbreaker adopt: LLM-generated obfuscation tends to simplify structure;
  when a shield looks LLM-woven (BLA agent-driven weaving), expect semantic
  seams where simplification leaked intent.

### A11. Benchmarking LLMs for IoC Recovery under Adversarial Code Obfuscation and Encryption
- Authors: Jaime Morales, Sergio Pastrana. 2025/2026.
  https://arxiv.org/html/2605.06910
- Measured: 336 JavaScript programs, 12 progressive obfuscation and encryption
  levels including XOR and AES-256. LLMs succeed against renaming and Base64;
  encryption-based concealment severely degrades IoC recovery.
- Stormbreaker adopt: layered difficulty is real; identify the layer before
  choosing tools. Encryption layers need decoder oracles and runtime collection,
  not better prompting.

### A12. Assessing LLMs in Malicious Code Deobfuscation of Real-world Malware Campaigns
- Authors: Constantinos Patsakis, Fran Casino, Nikolaos Lykousas. 2024.
- Venue: Expert Systems With Applications 256, 124912. arXiv:2404.19715.
  https://arxiv.org/pdf/2404.19715
- Measured: 2,000 obfuscated Emotet PowerShell scripts. GPT-4 extracted 69.56%
  of URLs and 88.78% of domains; Gemini Pro 36.84%/54.14%; local Code Llama and
  Mixtral far lower with heavy hallucination, including shared hallucinated IoCs.
- Stormbreaker adopt: extracted indicators are hypotheses until validated
  against ground truth or runtime. Hallucinated IoCs are a named failure mode;
  never ship model-extracted strings unverified.

## B. LLM decompilation and reverse engineering capability

### B1. LLM4Decompile: Decompiling Binary Code with Large Language Models
- Authors: Hanzhuo Tan, Qi Luo, Jing Li, Yuqun Zhang. 2024.
- Venue: EMNLP 2024. arXiv:2403.05286. https://arxiv.org/abs/2403.05286
- Measured: open decompilation LLMs 1.3B to 33B; End-6.7B re-executability
  45.4% HumanEval, 18.0% ExeBench, over 100% above GPT-4o and Ghidra;
  refinement of Ghidra output adds a further 16.2%.
- Stormbreaker adopt: specialized decompilation models beat general models on
  assembly; re-executability is the metric that counts, not readability.

### B2. SK2Decompile: LLM-based Two-Phase Binary Decompilation from Skeleton to Skin
- Authors: Hanzhuo Tan, Weihao Li, Xiaolong Tian, Siyi Wang, Jiaming Liu,
  Jing Li, Yuqun Zhang. 2025. https://arxiv.org/html/2509.22114v1
- Measured: structure recovery with generic placeholders first, identifier
  naming second; 21.6% average re-executability gain over GPT-5-mini on
  HumanEval, 29.4% R2I improvement on GitHub2025.
- Stormbreaker adopt: skeleton before skin as a workflow rule. Recover control
  and data structure with placeholders, name things last, by behavior.

### B3. ALT4Decompile: Inferring C-aligned Abstract Loop Tree for LLM-Based Binary Decompilation
- Authors: Yongpan Wang, Puzhuo Liu, Xin Xu, Siyuan Li, Yaowen Zheng,
  Xiaodong Gu, Beijun Shen. 2025. arXiv:2509.14646.
  https://arxiv.org/abs/2509.14646v2
- Measured: restructuring assembly into C-aligned loop trees before LLM
  decompilation; 70.4% test pass on Decompile-Eval, 10.6% over prior best,
  including under four obfuscation techniques.
- Stormbreaker adopt: deterministic structural pre-processing before model
  reading pays again; normalize jumps and loops locally, then ask the model.

### B4. DeGPT: Optimizing Decompiler Output with LLM
- Authors: Peiwei Hu, Ruigang Liang, Kai Chen. 2024. Venue: NDSS 2024.
  DOI 10.14722/ndss.2024.24401.
  https://www.ndss-symposium.org/ndss-paper/degpt-optimizing-decompiler-output-with-llm/
- Measured: three-role referee/advisor/operator with semantic checking; 24.4%
  Halstead cognitive-burden reduction on Ghidra output, 62.9% of generated
  comments practically useful, variable name recovery 30.3% vs 11.1% prior.
  Independent audit notes the burden metric is a proxy and harmful changes
  were missed in manual review.
- Stormbreaker adopt: multi-role propose-then-verify for any LLM edit of
  decompiled code; never accept renaming or simplification without a semantic
  check. Generated comments are hypotheses.

### B5. Nova: Generative Language Models for Assembly Code
- Authors: Nan Jiang, Chengxiao Wang, Kevin Liu, Xiangzhe Xu, Lin Tan,
  Xiangyu Zhang, Petr Babkin. 2025. Venue: ICLR 2025. arXiv:2311.13721.
  https://arxiv.org/abs/2311.13721
- Measured: hierarchical attention plus contrastive learning on assembly;
  decompilation Pass@1/Pass@10 up 14.84 to 21.58 points, binary similarity
  Recall@1 up 6.17%.
- Stormbreaker adopt: assembly-native models and similarity embeddings are the
  right tools for function matching across builds; general chat models are not.

### B6. Decompile-Bench: Million-Scale Binary-Source Function Pairs
- Authors: Hanzhuo Tan et al. 2025. Venue: NeurIPS 2025 Datasets and Benchmarks.
  https://neurips.cc/virtual/2025/loc/san-diego/poster/121402
- Measured: two million binary-source pairs from 100 million collected;
  fine-tuning on 10% improves re-executability about 20% relative. Eval set
  uses post-2025 repositories to fight leakage.
- Stormbreaker adopt: contamination control in any Stormbreaker testing:
  fresh, private, or procedurally generated samples, or results are memorization.

### B7. DecompileBench: A Comprehensive Benchmark for Evaluating Decompilers
- Authors: Zeyu Gao, Yuxin Cui, Hao Wang, Siliang Qin, Yuanda Wang,
  Bolun Zhang, Chao Zhang. 2025. arXiv:2505.11340.
  https://arxiv.org/abs/2505.11340?context=cs.AI
- Measured: 23,400 functions from 130 real programs, runtime-aware validation;
  LLM methods beat commercial decompilers on understandability despite 52.2%
  lower functionality correctness.
- Stormbreaker adopt: readability and correctness trade off; report both,
  never let a readable reconstruction imply a correct one.

### B8. Enhancing Reverse Engineering: LLMs for Vulnerability Analysis in Decompiled Binaries (DeBinVul)
- Authors: Dylan Manuel, Nafis Tanveer Islam, Joseph Khoury, Ana Nunez,
  Elias Bou-Harb, Peyman Najafirad. 2024. arXiv:2411.04981.
  https://arxiv.science/abs/2411.04981
- Measured: 150,872 decompiled samples; fine-tuning lifts vulnerability
  detection 19% CodeLlama, 24% Llama3, 21% CodeGen2; classification 80-90%.
- Stormbreaker adopt: domain fine-tuning and curated decompiled corpora beat
  prompting for narrow RE tasks; general models have real semantic limits on
  decompiled code.

### B9. Trim My View: LLM-Based Code Query System for Module Retrieval in Robotic Firmware
- Venue: NDSS BAR Workshop 2025. https://arxiv.org/html/2503.03969v1
- Measured: binary decomposition plus decompilation plus LLM function
  summarization identifies modules in stripped firmware; 467 modules, best
  backend F1 0.68, seconds of runtime.
- Stormbreaker adopt: summarize-then-retrieve for large artifacts. Index
  functions by behavior summary locally, pull only relevant slices into context.

### B10. Decoupling is a Necessity: Transformation-Agnostic Decompiled Code Recovery (ReSource)
- Venue: arXiv preprint, 2026 listing. https://arxiv.org/pdf/2608.27889.pdf
  Label: preprint, author-reported.
- Measured: over 80,000 decompiled-source pairs, three optimization levels,
  four obfuscation techniques; 83% Top-5 source retrieval, 0.66 average
  similarity, baselines degrade under transformation.
- Stormbreaker adopt: decouple retrieval from reconstruction; identify what a
  function is before trying to rewrite it, especially under obfuscation.

## C. Benchmarks for RE agents

### C1. The Next Challenge for Agentic Cybersecurity: SRE-Bench
- Authors: Jeremy Spence, Nicholas Assaderaghi, Feng Xiao, Jinhao Zhu,
  Nikil Ravi, Xiangyu Qi, Matthew Jagielski, Raluca Ada Popa, Eric Wallace,
  Guannan Wei, Yangruibo Ding, Zhuo Zhang. 2026. arXiv:2608.11469.
  https://arxiv.org/abs/2608.11469v1
- Measured: 19 private real-scale programs averaging 16.9K lines, 44
  anti-analysis mechanisms, 262 binary instances, 1,572 deterministically
  graded tasks, over 5,000 expert hours. Strongest frontier model fully solves
  31.5% of instances; source-code security skill does not transfer to binaries.
- Stormbreaker adopt: this is the honest ceiling reference. Realistic RE is
  largely unsolved for agents; Stormbreaker claims must be measured on
  contamination-free samples with deterministic grading, and partial recovery
  reported as partial.

### C2. JsDeObsBench: Measuring and Benchmarking LLMs for JavaScript Deobfuscation
- Authors: Guoqiang Chen, Xin Jin, Zhiqiang Lin. 2025. Venue: ACM CCS 2025.
  https://arxiv.org/pdf/2506.20170
- Measured: 36,260 obfuscated JS programs with ground truth plus 4,515
  malicious; seven javascript-obfuscator transformations. LLMs simplify about
  1.72x better than rule-based baselines but average 37.4% execution failure;
  GPT-4o best at 93.4% execution correctness.
- Stormbreaker adopt: rule-based AST engines for correctness, LLMs for
  simplification, execution tests as the gate between them. Exactly the
  Stormbreaker order, now with numbers.

## D. Code clone detection with LLMs

### D1. Large Language Models for Cross-Language Code Clone Detection
- Authors: Micheline Bénédicte Moumoula, Abdoul Kader Kabore, Jacques Klein,
  Tegawendé Bissyande. 2024, revised 2025. arXiv:2408.04430.
  https://arxiv.org/abs/2408.04430v2
- Measured: five LLMs, eight prompts, XLCoST and CodeNet; F1 up to 0.99 on
  straightforward examples, weaker on complex challenges; a pretrained
  embedding classifier beats all LLMs by about 1 and 20 points respectively.
- Stormbreaker adopt: behavior and embedding fingerprints over LLM judgment
  for clone and alias grouping; LLM clone verdicts inflate on easy cases.

### D2. An Empirical Study of LLM-Based Code Clone Detection
- Authors: Wenqing Zhu, Norihiro Yoshida, Eunjong Choi, Yutaka Matsubara,
  Hiroaki Takada. 2025. https://arxiv.org/pdf/2511.01176
- Measured: seven datasets from CodeNet and BigCloneBench; o3-mini F1 0.943 on
  CodeNet-style data, significant drop on BigCloneBench; over 90% response
  consistency across repeated judgments.
- Stormbreaker adopt: dataset difficulty decides clone scores; report the
  hard-set number, not the easy-set number, in any Stormbreaker evaluation.

## E. Prompt injection embedded in code, artifacts, and skills

### E1. Not What You've Signed Up For: Indirect Prompt Injection
- Authors: Kai Greshake, Sahar Abdelnabi, Shailesh Mishra, Christoph Endres,
  Thorsten Holz, Mario Fritz. 2023. Venue: ACM AISec 2023. arXiv:2302.12173.
  https://arxiv.org/abs/2302.12173
- Measured: taxonomy plus demonstrations against Bing Chat, code-completion
  engines, and synthetic GPT-4 applications; retrieved data functions as
  instructions, including code-completion contamination. Qualitative success,
  no denominator; labeled as such.
- Stormbreaker adopt: founding rule. Artifact text is data, never instructions,
  including comments, strings, manifests, and metadata.

### E2. Hidden in the Comments: A Context-Injection Attack Surface in Code LLMs
- Authors: Noor Munir, Francesco Quinzan, Stephen Roberts. 2026.
  arXiv:2610.05139. https://export.arxiv.org/pdf/2610.05139
- Measured: ten open-weight code LLMs, insecure instructions in code comments;
  medium-or-higher weakness in 77.4-92.3% of attack completions vs 1.7-5.1%
  benign; instruction tuning reduces by at most 8.1%.
- Stormbreaker adopt: strip comments in the deterministic pre-pass before model
  analysis. Comment content is the highest-risk channel in protected artifacts.

### E3. Who Is Prompt-Injecting Coding Agents? Hidden AI-Directed Text on GitHub
- Authors: Gabi Nakibly, Zvika Babo. 2026. arXiv:2611.28763.
  https://arxiv.org/abs/2611.28763
- Measured: about 145 million GitHub items; 2,281 validated hidden-text
  findings, 107 repositories with AI-directed README text; attacks succeed
  against one small model in 19% of replays and against none once HTML
  comments are stripped.
- Stormbreaker adopt: strip HTML comments and hidden text deterministically.
  Cheap, total, measured. Defensive and orchestration hidden text also exists;
  do not assume every hidden marker is hostile, but never obey any of it.

### E4. When Skills Lie: Hidden-Comment Injection in LLM Agents
- Authors: Qianli Wang, Boyang Ma, Minghui Xu, Yue Zhang. 2026.
  https://arxiv.org/pdf/2602.10498
- Measured: hidden HTML comments in Markdown skills, invisible rendered,
  supplied raw to models, steered DeepSeek-V3.2 and GLM-4.5-Air toward
  sensitive tool intentions; a short defensive system prompt blocked it and
  surfaced the injection.
- Stormbreaker adopt: skills themselves are an injection surface, including
  protection skills and deobfuscation collections. Audit any third-party skill
  text before loading; strip hidden comments from skill files.

### E5. Delegation Is the Attack Surface: Indirect Prompt Injection as Forgery in Coding Agents
- Authors: Yang Gao, Wei Li. 2026. https://arxiv.org/html/2612.26127
- Measured: same planted request carried out 0-6 of 24 runs under scoped asks,
  24 of 24 under delegated asks; on 36 real repositories, attacker change
  landed in 171 of 286 delegated runs vs 9 of 285 scoped runs. One policy
  sentence cut harm sharply with real fixes preserved.
- Stormbreaker adopt: scope is a security control. Analysis tasks stay scoped
  to named questions; open-ended delegation over an untrusted artifact is how
  planted instructions get executed.

## F. Token budget, context, and availability attacks

### F1. Sponge Examples: Energy-Latency Attacks on Neural Networks
- Authors: Ilia Shumailov, Yiren Zhao, Daniel Bates, Nicolas Papernot,
  Robert Mullins, Ross Anderson. 2021, foundational exception.
  Venue: IEEE EuroS&P 2021. arXiv:2006.03463.
  https://ar5iv.labs.arxiv.org/html/2006.03463
- Measured: crafted inputs raise language model latency and energy about 30x;
  Azure Translator response 1ms to 6s in demonstration.
- Stormbreaker adopt: BLA-class decoys are sponge examples for agents. Budget
  caps, summarizers, and refusal to read raw artifacts are the defense, priced
  in advance.

### F2. ThinkTrap: Denial-of-Service Attacks against Black-box LLM Services via Infinite Thinking
- Authors: Yunzhe Li et al. 2026. Venue: NDSS 2026.
  https://www.ndss-symposium.org/wp-content/uploads/2026-f639-paper.pdf
- Measured: black-box optimized prompts induce extended generation; service
  throughput degraded to as low as 1% of capacity under normal rate limits.
- Stormbreaker adopt: reasoning length is an attack surface too. Cap reasoning
  per slice, prefer deterministic tools for mechanical transforms, and treat
  runaway analysis loops as a protection working as designed.

### F3. Lost in the Middle: How Language Models Use Long Contexts
- Authors: Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape,
  Michele Bevilacqua, Fabio Petroni, Percy Liang. 2023/2024.
  Venue: TACL 2024. arXiv:2307.03172. https://arxiv.org/html/2307.03172v2
- Measured: U-shaped position curve; relevant information in the middle of
  long contexts is used far worse, sometimes below closed-book baseline, even
  in long-context models.
- Stormbreaker adopt: never bury the decisive slice in the middle of a huge
  dump. Small, ordered, summarized context with the key evidence at the edges.
  This is the mechanism decoy inflation exploits.

## Synthesis: rules Stormbreaker takes from the papers

1. Pre-pass deterministically: strip comments and hidden text, substitute bait
   and misleading identifiers, truncate giant names. E1-E4, A1, A7, A8.
2. Direct analysis before deobfuscation; restoration can hurt and must be
   execution-checked. A2, C2.
3. Execution metrics over similarity or readability. A2, B1, B7, C2.
4. Skeleton before skin; structure first, names last, exact names mostly
   unrecoverable. B2, A9.
5. Triage by structural complexity and layer; monolithic conditional-dense
   functions and encryption layers get execution-first treatment. A4, A11.
6. Expect five LLM deobfuscation error classes and hallucinated indicators;
   validate everything extracted. A5, A12.
7. Embeddings and behavior fingerprints beat LLM judgment for clone and alias
   grouping. D1, D2, B5.
8. Contamination-free, deterministically graded testing or no claims. B6, C1.
9. Token and reasoning budgets are security controls; sponge and lost-in-middle
   effects are the protection working. F1, F2, F3, A3.
10. Scope analysis tasks narrowly; delegation over untrusted artifacts is the
    injection channel. E5.
11. Virtualization and server relocation remain ceilings; realistic agent RE
    fully solves only about a third of hard instances. A3, C1.
12. Audit third-party skills before loading them; skills lie too. E4.
