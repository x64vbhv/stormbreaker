# Examples

Worked recoveries from brutal testing on our own samples, differential-graded:

1. **WASM balloon:** 552 B to 6.88 MB, 253 exports, exact recovery by
   behavior signature grouping.
2. **Coverage poisoning:** decoy outputs under instrumentation exposed by
   multi-profile differential.
3. **Debug-protection hang:** inspector-protocol coverage closed it in 610 ms.
4. **PyArmor snapshot:** constants 17/18, differential 300/300.
5. **Checksum synthesis:** exact recovery from about 3.3k oracle queries,
   2000/2000 differential.
6. **VM fake dispatcher:** patch witness rejected the fake 0/18 vs real 18/18,
   557/557 differential.

Full method in `SKILL.md`. Benchmarks and limits in the root README.
7. **With vs without:** 1200/1200 held-out with the skill, 491/1200 without.
8. **AgentRE-Bench:** full method main 1.0000/1.0, bonus 0.1417, limits stated.
