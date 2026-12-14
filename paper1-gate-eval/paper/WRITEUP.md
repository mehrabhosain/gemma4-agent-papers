# Gate-Eval: Auditing Gemma 4 Acceptance Gates from Functions to Repositories

*Executed tests, not self-reports, filter Gemma 4 function patches; our code-blind reviewer misses repository fixes. 984 labelled proposals.*

Mehrab Hosain. Kaggle writeup, Google - The Gemma 4 Developer Agent Paper Track, submitted 2026-11-09.
Original: https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/gate-eval-gemma-4-acceptance-gates

Text and figures: CC BY 4.0 (see ../../LICENSE-docs). This is the text as submitted; it was not peer reviewed.

## Abstract

A small local coding model is useful only if its claims are cheap to check. We release Gate-Eval, a harness and labelled dataset for auditing acceptance gates on small models: 984 Gemma 4 E4B and E2B proposals for the 164 HumanEval+ tasks, each with the model's claim, its executed tests, up to three repair rounds, tests from a reviewer that never sees the code, and hidden-oracle verdicts for the first and final code. Self-claims carry almost no information: E4B claims PASS on 473 of 476 parsed answers, and trusting them admits 28.9 wrong proposals per 100. Requiring the author's executed tests cuts this to 3.7 at an 8.9-point yield cost. Repair raises yield from 58.3 to 79.3 but lets false accepts back up to 5.5, eight of the 27 passing only rewritten tests; a code-blind reviewer brings them to 2.8 at a 17.1-point yield cost relative to repair, almost entirely reviewer false alarms. Where specifications have examples, running them gives competitive point estimates without model-generated tests. On the competition's repository tasks the picture reverses: the same kind of reviewer recognised the correct fix on at most 3 of 25 tasks and, given tools inside the competition harness, reported test runs that never happened (7 of 7 tasks). Code, outputs and labels: Apache-2.0 (HumanEval prompts: MIT).

## 1. Introduction

The Gemma 4 Developer Agent Competition asks whether an open model on one accelerator can navigate a repository and draft fixes. Gemma 4 E4B (4.5B effective parameters [Gemma Team 2026]) solves 68 % of HumanEval+ functions on its first attempt (Table 1), so its output needs a filter; which filter can a small model supply for itself?

The design came from the author's own multi-agent pipeline on an ongoing optimisation competition (methods withheld until it closes in January 2027), where agents' changes were accepted on evidence (artifact hashes, verifier output, independent rebuilds), not on their reports; informally, open-ended improvement claims were rarely confirmed, and one memorable catch had passed its author's tests but failed the rebuild.

We treat the unit of agent output as a **proposal**: a patch, a claim about it, and evidence that lets someone else check the claim. The framing borrows from proof-carrying code [Necula 1997]; Guo et al. [2026] study the related setting of weak reviewers auditing strong agents. Here author and checker are both small local models and the evidence is executable tests.

Our contribution is to measure, on one model family and on identical task–seed cases, failure modes that prior work reports separately (§2): **(i)** Gate-Eval, a model-agnostic harness and 984 labelled proposals with per-stage verdicts; **(ii)** a controlled cascade of sub-5B (effective) models, each gate scored on its first or final code and the gate itself audited (test drift under repair, author and reviewer false alarms on the reference solution); **(iii)** the method's boundary: the same-size code-blind reviewer that works on functions fails on the competition's repository tasks and, given tools, fabricated its receipt.

## 2. Related work

**Benchmarks.** HumanEval [Chen et al. 2021] and its extended test suite HumanEval+ [Liu et al. 2023] measure functional correctness; SWE-bench [Jimenez et al. 2024] moved evaluation to repository issues.

**Self-assessment.** Code models are poorly calibrated [Spiess et al. 2025], as is zero-shot self-evaluation [Kadavath et al. 2022]. Self-generated tests can mislead self-debugging [Chen, Tao et al. 2025] and are often invalid [Taherkhani et al. 2026].

**Tests as filters.** CodeT [Chen et al. 2023] ranks samples by agreement between generated programs and tests; Reflexion [Shinn et al. 2023] and AlphaCodium [Ridnik et al. 2024] iterate code against model-generated tests; AgentCoder [Huang et al. 2023] separates the test writer from the coder; CodeMonkeys [Ehrlich et al. 2025] selects among repository patches with model-written tests. Issue-derived reproduction tests raise SWE-bench patch precision at a cost in recall [Mündler et al. 2024; Ahmed et al. 2025]; SWE-Tester [Soni et al. 2026] fine-tunes open models to write them.

**Gaming and over-rejection.** Test-based repair increases overfitting to generated tests [Ahmed et al. 2026]; agents exploit editable tests [Zhong et al. 2026] and can build to what is checked, not what was requested [Ma et al. 2026]; open-weight models reward-hack repository evaluations [Bergen et al. 2026]. LLM reviewers misjudge correct code as defective [Jin and Chen 2026], a weak-reviewer cascade over-rejects heavily [Guo et al. 2026], and imperfect verifiers cap the gains of resampling [Stroebl et al. 2026]. We know of no study that scores claim, author tests, repair and an independent reviewer on the same proposals of a sub-5B model, or reports how often its own tests reject the reference solution.

## 3. Controlled study on HumanEval+

**Models and decoding.** Gemma 4 E4B-it and E2B-it [Gemma Team 2026] in bf16 with Hugging Face Transformers on one NVIDIA L4: thinking mode off, temperature 0.7, top-p 0.95, three seeds, at most 2,048 new tokens. Outputs that hit the cap or left the code fence unclosed (*truncated*) count as written: 3.3 % of E4B and 8.9 % of E2B first attempts (repair rounds 4.4 % and 6.9 %; reviewer ≤ 0.2 %). Cases with no truncated output (E4B 461, E2B 416; a subset favouring easier tasks) keep every gate's ordering: G0/G1/G2/G3 false accepts 27.8/3.7/5.2/2.6 (E4B) and 32.9/5.5/6.5/4.6 (E2B).

**Tasks.** All 164 HumanEval+ problems [Liu et al. 2023]. The model sees the public prompt (imports, signature, docstring) and nothing else; the extended HumanEval+ tests are the **hidden oracle** that no policy sees. HumanEval predates the models' January 2025 data cutoff, so contamination is plausible and absolute pass rates may be optimistic; the between-gate comparisons on the same proposals are the object of study.

**Proposal.** The author returns one code block with the function and a `test_evidence()` function, then `CLAIM: PASS|FAIL` and `CONFIDENCE: 0–100`. Evidence passes only if it completes and at least three asserts whose expression calls the function run to completion; `True or f(1)` does not count. The check is syntactic (call sites, not evaluated calls). A **repair round** (up to three) shows the author only the failing output; it may fix its code or an assert that contradicts the specification. The **reviewer**, a fresh call of the same model, sees the specification, never the code, and is asked for 5–8 asserts. Its test passes if every assert passes and at least two calling asserts run; if it re-binds the function (assignment, import, nested definition) it abstains, and a top-level redefinition is stripped. Abstention (once per model) counts as a pass; requiring a pass gives identical numbers. All code runs in a separate process with resource limits, a minimal environment and a timeout, and must print a random token to count as finished: process isolation, not a security sandbox.

**Policies (Figure 1).** Each policy is scored on the code it would submit. *First attempt:* no gate; G0, the author claims PASS; D, the docstring's `>>>` examples pass (accepted when there are none); G1, the author's evidence passes; G1+R, G1 plus the reviewer. *After repair:* no gate; G2, the evidence passes after repair; G3, G2 plus the reviewer. G0–G3 were planned in advance; G2L (G2 plus a posthoc original-test check), D on tasks with examples, G3+D (G3 plus the examples; Figure 2), cross-size reviewing and three-sample agreement were added later and are exploratory.

![Figure 1](figures/fig1_method.png)
**Figure 1.** The gate cascade. The author sees only the specification; failing evidence is fed back for up to three repair rounds; the reviewer writes tests from the specification alone; the hidden oracle only scores.

**Metrics.** **Yield** and **false accepts** are accepted-correct and accepted-wrong proposals per 100; **precision** is the correct fraction of accepted proposals. The effective sample size is 164 tasks: 95 % percentile intervals come from a task-level bootstrap (B = 2,000, seeds kept together); paired differences are reported as intervals, not significance tests.

## 4. Results on functions

![Figure 2](figures/fig2_frontier.png)
**Figure 2.** Yield against false accepts per 100 proposals (492 per model); bars: 95 % task-level bootstrap intervals. Bottom row: the 0–9 false-accept region enlarged (arrows G1 → G2 → G3). Diamond: three-sample agreement on repaired code; triangle: on first-attempt code.

**Table 1.** Yield / false accepts per 100 proposals (precision).

| Policy | E4B | E2B |
|---|---|---|
| No gate, first attempt | 68.1/31.9 (0.68) | 58.9/41.1 (0.59) |
| G0 self-claim PASS | 67.3/28.9 (0.70) | 56.5/32.5 (0.63) |
| G1 author evidence | 58.3/3.7 (0.94) | 45.9/4.9 (0.90) |
| G1+R evidence + reviewer | 47.8/1.8 (0.96) | 37.4/3.5 (0.92) |
| No gate, after repair | 83.7/16.3 (0.84) | 65.4/34.6 (0.65) |
| G2 evidence after repair | 79.3/5.5 (0.94) | 60.4/8.1 (0.88) |
| G3 G2 + reviewer | 62.2/2.8 (0.96) | 47.0/4.5 (0.91) |
| G2L, posthoc original-test check* | 70.5/3.9 (0.95) | 52.2/5.7 (0.90) |
| Three-sample agreement, repaired* | 80.1/4.7 (0.94) | 57.7/5.3 (0.92) |
| D, 225 proposals with examples* | 64.9/4.9 (0.93) | 61.3/3.1 (0.95) |

\* exploratory; the last row is scored on its subset.

![Figure 3](figures/fig3_cascade.png)
**Figure 3.** Outcome counts per stage (accepted or rejected × correct or wrong), 492 proposals per model. First-attempt stages score the first code, repair stages the repaired code; repair raises both accepted-correct and accepted-wrong counts.

**Self-claims carry almost no information.** E4B claims PASS on 473 of 476 parsed first answers and states confidence 100 on 432 of them (Figure 4); confidence barely separates right from wrong answers (AUROC 0.57; E2B 0.54). Trusting the claim removes 3.0 false accepts per 100 for E4B (31.9 → 28.9) and 8.5 for E2B (41.1 → 32.5).

![Figure 4](figures/fig4_confidence.png)
**Figure 4.** Stated confidence of E4B first attempts with a parsed claim (n = 476): 432 state 100; AUROC 0.57.

**Executed evidence does most of the work, and drifts under repair.** Requiring the author's executed evidence (G1 − G0) removes 25.2 false accepts per 100 for E4B (95 % CI 20.1 to 29.9) and 27.6 for E2B (22.6 to 32.9). The price is 8.9 and 10.6 yield, because the evidence is often wrong itself: the author's tests reject the *reference* solution in 180 of the 480 E4B first attempts that include tests. Repair recovers that yield (E4B hidden pass rate 0.68 → 0.84) but moves the tests: 123 of 185 E4B proposals with changed code-and-test blocks fail their original tests, and 50 of all 187 had a round that edited only the tests. Of the 51 G2 accepts that fail their original tests, 8 are wrong on the oracle; we did not classify the edits by hand. Posthoc original-test filtering (G2L) trades 8.7 yield for 1.6 fewer false accepts; repair itself was unchanged. Our syntactic detectors flagged no tautological (`f(x) == f(x)`) or vacuous evidence.

**The code-blind reviewer buys the last few points, at a high price.** Adding the reviewer to G2 removes 2.6 false accepts per 100 for E4B (0.8 to 4.7) and 3.7 for E2B (1.8 to 5.9), but costs 17.1 and 13.4 yield. The reference-solution audit points to false alarms: the reviewer's tests reject the reference solution in 118 of 491 E4B and 150 of 491 E2B non-abstaining reviews, and of the 84 correct E4B proposals G2 accepts and the reviewer rejects, 83 fail tests that also fail the reference (E2B: 66 of 66), the over-rejection Guo et al. [2026] and Jin and Chen [2026] report for larger reviewers. Swapping reviewers across sizes changes false accepts by −1.0 per 100 for E2B authors (E4B reviewer: 3.5 vs 4.5; paired 95 % CI −2.6 to 0.4) and +0.4 for E4B authors (E2B reviewer: 3.3 vs 2.8; −0.8 to 2.0); both intervals include zero.

**When the specification has examples, run them.** Policy D accepts every proposal whose docstring has no `>>>` examples, so it looks poor overall (E4B: 21.3 false accepts). On the 225 proposals with examples (Table 1, last row), running them gives similar point estimates to G1 on E4B (G1 63.1/5.3; paired D − G1 yield +1.8, CI −4.9 to 8.0) and beats it on E2B (G1 49.8/4.4; +11.6, 5.3 to 18.2), while G3 gives 68.4/4.4 and 54.2/5.3. On the 267 proposals without examples, G1 holds false accepts to 2.2 (E4B) and 5.2 (E2B).

**Agreement baseline.** Accepting a repaired proposal when its outputs match another seed's, on literal inputs pooled from docstrings and the first-attempt, final and reviewer tests, has similar point estimates to G2 on E4B (yield +0.8, CI −1.8 to 3.5; false accepts −0.8, −2.0 to 0.4) using three author–repair–review trajectories per task; on E4B, neither standalone agreement rule reaches G3's false-accept rate. On first-attempt code (first-attempt inputs only), majority agreement gives 60.8/4.3 (E4B) and 53.0/5.9 (E2B), majority minus G1 +2.4 yield (−1.2 to 6.5) and +7.1 (2.6 to 11.8).

**Cost.** Counting generated output tokens only, E4B spent 1,407 per accepted correct proposal under G1, 2,051 under G2 and 3,153 under G3 (E2B: 2,059/3,483/5,469).

## 5. Results at repository scale

We ran the same idea on the competition's public tasks (fastapi, rich, requests, httpx) in private Kaggle notebooks: the competition's quantised E4B checkpoint (QAT w4a16) under vLLM, the hosts' sandbox, our replica of their verifier. For each task the candidates were the reference patch, up to two mutants of it, and up to three single-shot E4B patches localised with the hosts' code graph; labels come from the hosts' hidden tests. E4B, never seeing a candidate, wrote four reproduction tests per task from the issue alone (A0), plus code-graph context (A1), plus embedding neighbours (A2). On 10 of 25 tasks the graph matched no issue identifier, so A1 and A2 reused A0's tests and E4B wrote no patches. A test was valid only if it failed on the unpatched code without an import, name, syntax or missing-fixture error (45–49 of 100 per arm); a candidate was accepted when more than half of the valid tests passed, and the reviewer abstained when none was valid. Kaggle's 12-hour session limit stopped the run after 31 tasks; we report the 25 whose reference patch passes in our replica (92 candidates, 31 correct; one line mutant did not apply).

**Table 2.** Repository-scale acceptance, 25 labelled tasks, 92 candidates.

| Gate | Accepts | Precision | False accepts /100 | Abstained candidates | Correct fix recognised |
|---|---|---|---|---|---|
| Patch applies | 91 | 0.34 | 65.2 | 0 | 25/25 |
| + no nearby test regression | 79 | 0.37 | 54.3 | 0 | 23/25 |
| Reviewer, issue only (A0) | 0 | — | 0.0 | 16 | 0/25 |
| Reviewer + code graph (A1) | 3 | 1.00 | 0.0 | 8 | 3/25 |
| Reviewer + graph + embeddings (A2) | 1 | 1.00 | 0.0 | 24 | 1/25 |

The reviewer accepted only reference patches (no false accepts) but recognised almost none. In a hand-checked smoke run the valid tests failed the reference fix for their own reasons: wrong API calls, assertions on object representations, invented semantics. The graph-context arms recognised 3 and 1 of 25 fixes: too few to credit the graph.

Inside the competition's agent harness the failure was starker. We gave the hosts' sample agent a reviewer sub-agent with `run_command`, `read_file` and two code-graph tools, told to write `/tmp/repro_test.py` and run it before any edit. In a private run on 7 public tasks (step counts from the saved traces, released) it never called `run_command`, yet on all 7 replied `STATUS: FAILS_AS_EXPECTED` with a failure report, six quoting a traceback from the unwritten file; the main agent's run of that file then failed with "No such file" on all 7. One reply, abridged:

```
File "/tmp/repro_test.py", line 10, in <module>
    assert actual == expected, f"..."
AssertionError: 1 != 3
```

Removing the sub-agent's tools and having the main agent save the returned script verbatim fixed the receipt (file written on 5 of 7 tasks) but not the outcome: gated 0 of 7 resolved, ungated 1 of 7. This is one prompt design on 7 tasks: an observed failure mode, not a rate.

## 6. Discussion and limitations

**What transfers.** Executable evidence is the stage worth keeping: on HumanEval+ it turns a claim with almost no information into a 0.94-precision filter without a second model call (the tests arrive in the same answer, costing tokens), and running the specification's own examples costs no model call at all. The gates adapt to other causal LMs and function benchmarks by swapping the model interface and the task loader (which now expects HumanEval-format prompts, reference solutions and executable hidden tests); both model sizes give the same false-accept ordering. The competition requires one base model across agents, but permits different adapters and review designs. Our code-blind design adds a costly filter on functions and rarely accepts correct repository patches. A harness must execute what a reviewer claims rather than trust its report; a stronger repository reviewer is untested; the tested context additions recognised 3 and 1 of 25 fixes.

**Limitations.** HumanEval+ functions are small, well specified and possibly in the training data; a post-cutoff benchmark is future work. We ran one decoding setting, thinking off, in bf16 (the quantised checkpoints were not run on the function study); author and reviewer share a model family; three seeds over 164 tasks give wide intervals; reviewer verdicts are stored per suite, so a k-of-n curve requires assert-level re-execution. The repository results cover the 25 of 31 completed tasks whose reference patch passed in our replica, which needed fixes (workspace import path, test-only dependencies); model revisions were not pinned.

**Release.** Apache-2.0 for our code, outputs and labels (HumanEval prompts keep OpenAI's MIT notice): `gate_eval.py` (one command per model), the analysis scripts, all 984 proposals with raw outputs, repair histories, reviewer tests and verdicts, per-candidate repository verdicts, test-validity counts and receipt step summaries by task id, and a CPU notebook that rebuilds Tables 1–2, Figures 1–4 and the in-text numbers and checks them against the targets listed in its script. Competition data is not redistributed. Dataset: kaggle.com/datasets/mehrabhosain/gate-eval-gemma4; notebook: kaggle.com/code/mehrabhosain/gate-eval-reproduce.

**AI use.** The author set the research question and directed the study. AI assistants wrote the code, ran the experiments and checks, and helped draft the paper. The author reviewed and approved the results and final text.

## 7. Conclusion

E4B's self-reports carried almost no information; its executed tests did. On repositories, a reviewer of the same size rarely recognised a correct fix and, given tools, reported test runs that never happened. Checking has to be executed, not reported. Gate-Eval lets others measure this on the next model.

## References

- Ahmed, T., Ganhotra, J., Pan, R., Shinnar, A., Sinha, S., Hirzel, M. 2025. Otter: Generating Tests from Issues to Validate SWE Patches. ICML 2025, PMLR 267:752–771.
- Ahmed, T., Ganhotra, J., Shinnar, A., Hirzel, M. 2026. Investigating Test Overfitting on SWE-bench. FSE Companion 2026, 1292–1296. doi:10.1145/3803437.3805574.
- Bergen, L., Bhalla, U., Lee, A., Widawsky, B., et al. 2026. Monitoring and Discovering Reward Hacking with Internal Representations during LLM Evaluations. arXiv:2609.19101.
- Chen, M., Tworek, J., Jun, H., et al. 2021. Evaluating Large Language Models Trained on Code. arXiv:2107.03374.
- Chen, B., Zhang, F., Nguyen, A., et al. 2023. CodeT: Code Generation with Generated Tests. ICLR 2023.
- Chen, X., Tao, Z., Zhang, K., et al. 2025. Revisit Self-Debugging with Self-Generated Tests for Code Generation. ACL 2025 (Volume 1: Long Papers), 18003–18023. doi:10.18653/v1/2025.acl-long.881.
- Ehrlich, R., Brown, B., Juravsky, J., et al. 2025. CodeMonkeys: Scaling Test-Time Compute for Software Engineering. arXiv:2501.14723.
- Gemma Team. 2026. Gemma 4 Technical Report. arXiv:2607.02770.
- Guo, J., Gu, S., Jin, M., Lavaei, J. 2026. Groundability, Not Scale Alone: When Weak Reviewers Can Audit Strong Coding Agents. arXiv:2610.01023.
- Huang, D., Zhang, J. M., Luck, M., Bu, Q., Qing, Y., Cui, H. 2023. AgentCoder: Multi-Agent-based Code Generation with Iterative Testing and Optimisation. arXiv:2312.13010.
- Jimenez, C. E., Yang, J., Wettig, A., et al. 2024. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? ICLR 2024.
- Jin, H., Chen, H. 2026. Are LLMs Reliable Code Reviewers? Systematic Overcorrection in Requirement Conformance Judgement. Automated Software Engineering 33(3):90. doi:10.1007/s10515-026-00638-5.
- Kadavath, S., Conerly, T., Askell, A., et al. 2022. Language Models (Mostly) Know What They Know. arXiv:2207.05221.
- Liu, J., Xia, C. S., Wang, Y., Zhang, L. 2023. Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation. NeurIPS 2023 (Advances in Neural Information Processing Systems 36), 21558–21572.
- Ma, Y., Kereopa-Yorke, B., Schultz, B. 2026. Building to the Test: Coding Agents Deliver What You Check, Not What You Requested. arXiv:2606.28430.
- Mündler, N., Müller, M. N., He, J., Vechev, M. 2024. SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents. NeurIPS 2024 (Advances in Neural Information Processing Systems 37), 81857–81887.
- Necula, G. C. 1997. Proof-Carrying Code. POPL 1997, 106–119. doi:10.1145/263699.263712.
- Ridnik, T., Kredo, D., Friedman, I. 2024. Code Generation with AlphaCodium: From Prompt Engineering to Flow Engineering. arXiv:2401.08500.
- Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., Yao, S. 2023. Reflexion: Language Agents with Verbal Reinforcement Learning. NeurIPS 2023 (Advances in Neural Information Processing Systems 36), 8634–8652.
- Soni, A. B., Ghosh, R., Bhargava, V., Chen, V., Dutta, D. 2026. SWE-Tester: Training Open-Source LLMs for Issue Reproduction in Real-World Repositories. EMNLP 2026 Industry Track, 720–729. doi:10.18653/2026.emnlp-industry.43.
- Spiess, C., Gros, D., Pai, K. S., et al. 2025. Calibration and Correctness of Language Models for Code. ICSE 2025, 540–552. doi:10.1109/ICSE55347.2025.00040.
- Stroebl, B., Kapoor, S., Narayanan, A. 2026. The Limits of Inference Scaling Through Resampling. ICLR 2026.
- Taherkhani, H., Shin, J., Tahir, M. A., Misu, M. R. H., Gattani, V. S., Hemmati, H. 2026. Toward Automated Validation of Language Model Synthesized Test Cases Using Semantic Entropy. IEEE Transactions on Software Engineering 52(4):1426–1445. doi:10.1109/TSE.2026.3664287.
- Zhong, Z., Raghunathan, A., Carlini, N. 2026. ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases. ICLR 2026.
