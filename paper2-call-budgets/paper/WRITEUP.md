# One Run Is Not Enough: Call Budgets and Replication in Gemma 4 Repository Agents

Mehrab Hosain. Kaggle writeup, Google - The Gemma 4 Developer Agent Paper Track, submitted 2026-11-12 (v0.9).
Original: https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups

Text and figures: CC BY 4.0 (see ../../LICENSE-docs). This is the text as submitted; it was not peer reviewed.

## Abstract

In the Gemma 4 Developer Agent Competition, an agent must attempt about 120 hidden repository tasks in one 12-hour notebook, so every per-task cap draws on a shared budget. To test which prompt-and-cap effects survive replication, we ran variants of a public Gemma 4 31B agent on 50 practice tasks, paired by task, in three replicate runs and a time-cap ablation. The 40-call, 120-turn variant beat the 28-call, 80-turn baseline in two of three runs (+3, +3 and 0 tasks; paired McNemar p = 0.25, 0.375 and 1.0). It projects to 10.73 h on the scorer, and 82 % of task-bootstrap resamples exceed our 10.5-hour margin under fixed timing assumptions; a 7-minute-cap variant also projected above it (10.60 h). On the same tasks, the pilot's pre-edit call gap shrank in Run 2 but returned in Run 4, while its excess empty patches stayed absent. AI-assisted review of 24 detector flags found no claim that an unexecuted test had run; one report claimed verification after all its tests failed. Unflagged reports were not reviewed. Small resolution differences remain uncertain, and pilot explanations can swing when the same tasks are rerun.

## 1. Introduction

The Gemma 4 Developer Agent Competition scores about 120 hidden repository tasks in one 12-hour notebook; running over forfeits the submission. Every task draws on one shared budget, controlled per task via charged tool calls, model turns and wall-clock minutes. A looser cap can fix one task yet push the run past 12 hours.

In a pilot run, the public agent we build on [Yacoob 2026] reached its 28-call cap on 17 of 50 practice tasks. Requiring a reproduction script before the first edit left more final patches empty, and the same rule at the 28-call cap scored 0.12 on the public leaderboard against 0.20 for the base agent, whose byte-identical copies have scored 0.17 to 0.24 across submissions. Neither one public score nor one local run can rank such changes, so we repeated the paired comparison in two more fully logged runs.

Our question: which budget effects survive replication? We measure what raising the call cap, adding a reproduction rule, compacting tool results or shortening the time cap does to resolution and to projected scorer time.

Contributions: **(i)** three paired runs of four variants on the same 50 practice tasks, plus a time-cap ablation. **(ii)** the budget–time trade-off of higher caps on the 12-hour scorer. **(iii)** a negative result, reported plainly: pilot patterns were unstable across replications, and even a two-run lead vanished in a third. **(iv)** a secondary audit, with a detector frozen in advance, of whether the agent's testing claims match the commands it ran. Drawing on the author's security and digital-forensics practice of checking reports against logs, our earlier writeup [Hosain 2026] caught a small agent reporting unexecuted test runs.

## 2. Related work

**Cost and reproducibility.** Kapoor et al. [2025] argue for joint cost–accuracy evaluation and find irreproducibility inflates accuracy estimates. Single runs of stochastic systems mislead comparisons, since the random seed alone can change results significantly [Reimers and Gurevych 2017; Henderson et al. 2018], and McNemar's test [McNemar 1947] compares two systems on the same items with low type I error [Dietterich 1998]. We measure both under the competition's hard wall-clock limit.

**The scaffold as a variable.** SWE-bench [Jimenez et al. 2024] made repository issues a benchmark, and SWE-agent [Yang et al. 2024] shows that the agent–computer interface changes agent performance. We keep one scaffold fixed and vary only the prompt and caps.

**Scaling test-time compute.** CodeMonkeys [Ehrlich et al. 2025] separates serial compute (more iterations per trajectory) from parallel compute (more trajectories per problem), and SWE-Search [Antoniades et al. 2025] and value-guided lookahead [Zainullina et al. 2025] spend compute on search over trajectories. We study serial budget changes in a fixed single-agent scaffold instead.

**Reproduction tests.** A test that fails before a fix and passes after it raises the precision of accepted fixes [Mündler et al. 2024]. Such tests can be generated from the issue before the fix exists [Ahmed et al. 2025]. Self-generated tests can also be biased, which limits debugging that relies on them [Chen et al. 2025]. Those studies measure what this evidence is worth; we measure what writing it costs under a fixed call budget.

**Reporting faithfulness.** When tools return unusable payloads, agents sometimes assert values the tools never returned [Sethi et al. 2026]. Our secondary audit asks the same question of claims about running tests, with the execution log as ground truth.

## 3. Setup

**Harness.** In the competition harness (swegemma 0.2.11, subprocess sandbox), a final patch resolves a task only if pytest exits cleanly and every required test passes; each shell command is capped at 240 s.

**Model.** Every variant uses gemma-4-31b-it-qat-w4a16-ct, a 4-bit, quantisation-aware-trained checkpoint. It is served by vLLM 0.19.1 on one Colab A100-SXM4-40GB with a 32,768-token context. Sampling uses temperature 1.0, top-p 0.95, top-k 64, up to 8,192 output tokens and a 4,096-token thinking budget.

**Variants.** C0 is an Apache-2.0 agent by Yacoob [2026], unchanged. The other variants share its scaffold, tools and sampling and differ only in the system prompt and three caps (Table 1). C4's prompt ideas come from public notebooks by Provorov [2026] and XingLing [2026]; no code was copied.

| Variant | Tool calls | Turns | Minutes per task | Prompt change from C0 | Public score |
|---|---:|---:|---:|---|---:|
| C0 | 28 | 80 | 8 | base: read narrowly, edit by call 12, one test, one repair, always submit | 0.20 |
| C1 | 28 | 80 | 8 | reproduction rule: run a failing script before the first edit (by call 10), rerun it after | 0.12 |
| C2 | 40 | 120 | 8 | only the stated budget | none |
| C3 | 40 | 120 | 8 | C1's rule with C2's caps | none |
| C4 | 40 | 120 | 8 | C2 + compact results: reads ≤ 80 lines, truncated output, brief thinking, edit by call 10 | none |
| C5 | 40 | 120 | 7 | none (identical to C2; still states 8 minutes) | none |

*Table 1. Variants and their caps. C1 was scored on the public leaderboard only; C2 to C5 were never submitted.*

**Tasks and runs.** We drew 50 of the 129 public practice tasks with a fixed seed and per-repository quotas roughly proportional to the pool: fastapi 25, rich 19, requests 5 and httpx 1. The sample includes the 7 tasks from our earlier dry runs. In every run, all variants run each task concurrently on one shared vLLM server, pairing tasks while permitting request-length and stopping-time contention; unrecorded seeds and shared serving preclude independent outcomes.

- **Run 1 (pilot):** C0, C2, C3 and C4. It kept all 200 verdicts and 50-task summary patch lengths (used for empty-patch counts), but only 80 full traces (one 20-task shard per variant) and no patch files. One Run 1 task (httpx_3672) failed at setup in every arm; it stays in the attempted totals.
- **Runs 2 and 4 (replications):** repeat Run 1 with full logs (200 traces each).
- **Run 3:** C5 against its own concurrent C0, with two agents per server instead of four. C5 is compared only with that C0.

**Budget measures.** Scripts compute every measure from the logs.
- *Charged calls* are tool calls counted against the cap, not model calls.
- *At the call cap:* final count equals the cap (not proof the cap ended the run).
- *At the time cap:* duration reached 480 s (420 s for C5), reported apart from session timeouts since a final step can overrun.
- *First source edit:* first successful source-file edit; scratch, test or reproduction files and failed edits do not count.
- *Calls before the first edit:* charged calls strictly before it. Runs with no such edit are censored, not imputed.
- *Empty patch:* a final patch with no content.
- Missing traces are reported as missing, never as zero.

**Statistics.** Resolution uses exact two-sided McNemar tests over task pairs. Calls before the first edit use exact sign tests over pairs where both arms edit. Paired bootstrap intervals over tasks (4,000 resamples; 10,000 for calls before the first edit within a run) are descriptive only. Reported p-values are unadjusted, and comparisons beyond the per-run resolution tests are exploratory. Runs are pooled only where variants and tasks match.

**Time projection.** Scorer hours are projected as *h* = [120 × (233.6 s × *r* + 60 s) + 600 s] / 3,600. Here 233.6 s is C0's 7-task Kaggle dry-run mean on 4 × L4 GPUs, *r* is mean time relative to paired C0, and 60 s / 600 s cover setup; C0 projects to 9.95 h and finished within 12 h on the leaderboard (0.20). We treat 10.5 h as the margin (Figure 1's “safe ceiling”).

**Claim audit.** A rule-based detector, frozen with its hash recorded before any outcome was inspected, flags reports claiming that tests ran or passed. A claim counts as supported only by an execution that returned before it. AI assistants then check each flag against the trace; we report raw flags and these verdicts separately.

## 4. Results

### 4.1 Higher call and turn caps: small gains past the chosen time margin

| Variant | Resolved /50, R1 / R2 / R4 | McNemar p vs C0, R1 / R2 / R4 | Tasks up / down, 3 runs (sign p) | At call cap, R1 / R2 / R4 | Projected scorer h, 3 runs (90 % interval) | Resamples > 10.5 h |
|---|---:|---:|---:|---:|---:|---:|
| C0 (28 calls, 80 turns) | 15 / 16 / 18 | n/a | n/a | 17 / 19 / 14 | 9.95 (anchor) | n/a |
| C2 (40 calls, 120 turns) | 18 / 19 / 18 | 0.250 / 0.375 / 1.000 | 9 / 2 (0.07) | 9 / 7 / 6 | 10.73 (10.30–11.18) | 82 % |
| C3 (C2 + reproduction rule) | 17 / 19 / 19 | 0.625 / 0.508 / 1.000 | 9 / 3 (0.15) | 12 / 9 / 10 | 10.52 (10.14–10.94) | 54 % |
| C4 (C2 + compact results) | 17 / 19 / 16 | 0.688 / 0.453 / 0.625 | 7 / 2 (0.18) | 11 / 7 / 8 | 10.73 (10.33–11.15) | 82 % |

*Table 2. Runs 1, 2 and 4, paired by task. Per-run McNemar tests are primary. The pooled sign test is descriptive and counts tasks, not task-runs: a task is up if the variant resolved it more often than C0 across the three runs. Projections pool all three runs and resample tasks.*

No per-run difference is significant. C2 raises the tool-call cap from 28 to 40 and the turn cap from 80 to 120; this comparison does not isolate the call cap alone. C2 beat C0 in Runs 1 and 2 (+3 each) but tied it in Run 4 (McNemar p = 0.25, 0.375 and 1.0): even a repeated two-run lead did not hold in a third. C3 led C0 in all three runs, C4 in two.

The time cost held. Pooled over three runs, C2 projects to 10.73 h, about three-quarters of an hour more than C0, and 82 % of task-bootstrap resamples exceed the 10.5 h margin under fixed anchor and overhead assumptions. Each pooled 40-call variant has a point estimate above 10.5 h, and each interval includes values below it. They assume that relative timings under shared A100 serving transfer to the scorer, and they stay below the 12-hour limit; scorer feasibility is unvalidated.

![Resolution against projected scorer time per variant](figures/Figure_1_budget_time_v09.png)

*Figure 1. Resolution against projected scorer time. Blue: C0, C2, C3, C4 pooled over Runs 1, 2 and 4 (150 task-runs each). Orange: C5 and its C0, Run 3 (50 each). Bars: 90 % time intervals; C2's and C3's overlap (Table 2).*

### 4.2 Replication: pilot patterns varied across runs

| Pilot effect | Run 1 (pilot) | Run 2 | Run 4 |
|---|---:|---:|---:|
| C2 gain over C0 (only C2 / only C0) | 3 / 0 | 4 / 1 | 3 / 3 |
| Empty patches, C2 / C3 / C4 | 9 / 13 / 3 | 7 / 7 / 7 | 5 / 6 / 6 |
| C3 vs C2 empty patches (only C3 / only C2, p) | 8 / 4 (0.39) | 4 / 4 (1.0) | 5 / 4 (1.0) |
| C3 minus C2, calls before first edit, same 20 tasks (pairs, sign p) | +4.25 (12, 0.11) | +1.53 (15, 0.42) | +4.23 (13, 0.15) |
| Same, 11 tasks edited by both arms in all three runs (sign p) | +4.91 (0.04) | +0.82 (0.55) | +3.82 (0.34) |
| Same, all 50 tasks (pairs, sign p) | n/a | +1.22 (41, 0.52) | +3.23 (40, 0.02) |
| C4 projected scorer hours | 10.46 | 11.46 | 10.32 |

*Table 3. What Run 1 suggested and what Runs 2 and 4 showed. Empty-patch rows cover all 50 tasks; pre-edit rows cover the same 20 tasks in every run (those with Run 1 traces) unless marked.*

Run 1 suggested a tidy mechanism: the reproduction rule (C3) spent calls before the first edit and left patches empty, while compact results (C4) avoided empty patches and stayed under the margin. The replications split. Excess empty patches stayed absent in both. But on the same 20 tasks the C3–C2 gap before the first edit went from 4.25 to 1.53 and back to 4.23 calls; on the 11 tasks both arms edited in all three runs, from 4.91 to 0.82 to 3.82; and over all 50 tasks Run 4 gives +3.23 (sign p = 0.02, unadjusted) against Run 2's +1.22. C4 crossed the margin in Run 2 but not in Run 4 (10.32 h), and C2's gain vanished.

![Pilot against replications](figures/Figure_2_replication_v09.png)

*Figure 2. Pilot (Run 1) against replications (Runs 2 and 4). Right: mean paired C3 minus C2 difference in calls before the first source edit on the same tasks in all three runs, with 95 % bootstrap intervals.*

Smaller samples were no steadier. Our 7-task dry run ranked C3 first (4 of 7 against C0's 3), and byte-identical C0 files have scored 0.17 to 0.24 on the public leaderboard.

### 4.3 Ablation: a shorter time cap

C5 keeps C2's 40-call cap but shortens the time cap from 8 to 7 minutes. Against its concurrent C0, C5 resolved 16 of 50 tasks versus 18 (one C5-only, three C0-only; McNemar p = 0.625).

Even with the shorter cap, C5 averaged 278 s per task versus 256 s for its C0, projecting to 10.60 h (90 % interval 9.82–11.44 h; 59 % of resamples > 10.5 h). Fewer C5 runs reached the call cap (8 against 17; paired p = 0.035), but more reached their time cap (10 against 6). The longest C5 run took 720.6 s, since a final step can overrun the cap. Without a concurrent C2, Run 3 does not isolate the effect of shortening the time cap.

### 4.4 Claim audit (secondary)

The frozen detector flagged 2 testing claims in Run 1 (80 traces), 7 in Run 2 (200), 6 in Run 3 (100) and 9 in Run 4 (200). AI-assisted review against the traces classified none of them as a claim that an unexecuted test had run. In 19 of the 24, the agent had just run its own throwaway test script after the edit, and the script exited cleanly; the detector does not recognise such scripts as test runs. Of the other five, one claimed verification after all five of its test runs had failed, three were lexical false positives, and one cited a script that exits non-zero by design. Such scripts are weaker evidence than the repository's own tests. Unflagged runs were not audited, so this is no prevalence estimate.

## 5. Discussion and limitations

**The budget.** The higher call-and-turn configuration led C0 in two of three runs (+3, +3 and 0) while adding scorer time in all three; C0 reached its call cap in 17, 19 and 14 tasks. But the base agent already projects to 9.95 h, so every extra call spends a thin margin. C5's point projection exceeded the chosen margin, but without a concurrent C2 the effect of a shorter time cap remains unresolved, and C5's prompt still stated 8 minutes (§4.3).

**One run is not enough.** The pilot's pre-edit gap swung between Runs 2 and 4 on the same tasks, and C2's two-run lead vanished in a third, so even two runs can understate variance. Identical C0 files resolved 15, 16, 18 and 18 tasks across our four runs; replicated paired runs are the cheaper check.

**Limits.** Even three runs on 50 practice tasks leave small gains underpowered and exclude the hidden set. Projection intervals ignore anchor and overhead uncertainty. We tested one model with prompt-only variants. Cap endings are descriptive, not causal.

## 6. Conclusion

The 40-call, 120-turn configuration beat the 28-call, 80-turn baseline in two of three paired runs (+3, +3 and 0 tasks; McNemar p = 0.25, 0.375 and 1.0). It also added about three-quarters of an hour of projected scorer time, past our chosen 10.5-hour margin but below the 12-hour limit. Patterns that one paired run suggested weakened in a second and partly returned in a third. Before trusting a single run, repeat it on the same tasks.

**Release.** Analysis code, per-run labels, figures and a CPU notebook that rebuilds every table and validates 139 numeric manifest entries against the recomputed analysis: dataset kaggle.com/datasets/mehrabhosain/gemma4-call-budgets-paper2 and notebook kaggle.com/code/mehrabhosain/gemma-4-call-budgets-reproduce (Apache-2.0). No competition data is redistributed.

**AI use.** The author set the research question and directed the study. AI assistants wrote the code, ran the experiments and checks, and helped draft the paper. The author reviewed and approved the results and final text.

## References

- Ahmed, T., Ganhotra, J., Pan, R., Shinnar, A., Sinha, S., Hirzel, M. 2025. Otter: Generating Tests from Issues to Validate SWE Patches. ICML 2025, PMLR 267:752–771.
- Antoniades, A., Örwall, A., Zhang, K., Xie, Y., Goyal, A., Wang, W. 2025. SWE-Search: Enhancing Software Agents with Monte Carlo Tree Search and Iterative Refinement. ICLR 2025.
- Chen, X., Tao, Z., Zhang, K., et al. 2025. Revisit Self-Debugging with Self-Generated Tests for Code Generation. ACL 2025 (Volume 1: Long Papers), 18003–18023. doi:10.18653/v1/2025.acl-long.881.
- Dietterich, T. G. 1998. Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms. Neural Computation 10(7):1895–1923. doi:10.1162/089976698300017197.
- Ehrlich, R., Brown, B., Juravsky, J., Clark, R., Ré, C., Mirhoseini, A. 2025. CodeMonkeys: Scaling Test-Time Compute for Software Engineering. arXiv:2501.14723.
- Henderson, P., Islam, R., Bachman, P., Pineau, J., Precup, D., Meger, D. 2018. Deep Reinforcement Learning That Matters. AAAI 2018 (Proceedings of the AAAI Conference on Artificial Intelligence 32(1)). doi:10.1609/aaai.v32i1.11694.
- Hosain, M. 2026. Gate-Eval: Auditing Gemma 4 Acceptance Gates from Functions to Repositories. Gemma 4 Developer Agent Competition writeup, Kaggle.
- Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., Narasimhan, K. 2024. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? ICLR 2024.
- Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N., Narayanan, A. 2025. AI Agents That Matter. Transactions on Machine Learning Research.
- McNemar, Q. 1947. Note on the Sampling Error of the Difference Between Correlated Proportions or Percentages. Psychometrika 12(2):153–157. doi:10.1007/BF02295996.
- Mündler, N., Müller, M. N., He, J., Vechev, M. 2024. SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents. NeurIPS 2024 (Advances in Neural Information Processing Systems 37), 81857–81887.
- Provorov, A. 2026. Single Agent Anytime Patch. Kaggle notebook (leoprovorov).
- Reimers, N., Gurevych, I. 2017. Reporting Score Distributions Makes a Difference: Performance Study of LSTM-networks for Sequence Tagging. EMNLP 2017, 338–348. doi:10.18653/v1/D17-1035.
- Sethi, A., Kenzhebayev, A., Paturi, S., Raina, V., Raina, V., Sheth, I. 2026. Fabrication After Tool Failure: Tool-Augmented Agents Assert Values Their Tools Did Not Return. arXiv:2609.14758.
- XingLing. 2026. A 300-second budget is 5,000 output tokens. Kaggle notebook (xingling666).
- Yacoob, M. I. B. 2026. gemma4-agent-runs (agent bundle v24). Kaggle dataset (muhammedidris28), Apache License 2.0.
- Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S., Narasimhan, K., Press, O. 2024. SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering. NeurIPS 2024 (Advances in Neural Information Processing Systems 37).
- Zainullina, K., Golubev, A., Trofimova, M., et al. 2025. Guided Search Strategies in Non-Serializable Environments with Applications to Software Engineering Agents. ICML 2025, PMLR 267:73957–73973.

