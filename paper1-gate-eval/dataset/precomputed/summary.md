
## google/gemma-4-E4B-it  (164 problems x 3 seeds = 492 proposals)

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision (95% CI) | per-seed false accepts /100 |
|---|---|---|---|---|---|
| no gate (first attempt) | 100.0 | 68.1 (62.8 to 73.4) | 31.9 (26.6 to 37.2) | 0.681 (0.628 to 0.734) | 31.7 / 34.1 / 29.9 |
| G0 self-claim PASS | 96.1 | 67.3 (61.8 to 72.8) | 28.9 (23.4 to 33.9) | 0.700 (0.647 to 0.755) | 29.9 / 29.3 / 27.4 |
| D prompt doctests | 86.2 | 64.8 (59.1 to 70.7) | 21.3 (16.3 to 26.4) | 0.752 (0.696 to 0.810) | 20.1 / 23.2 / 20.7 |
| G1 author evidence | 62.0 | 58.3 (53.0 to 64.0) | 3.7 (1.4 to 6.5) | 0.941 (0.895 to 0.978) | 3.7 / 3.0 / 4.3 |
| G1+R evidence + reviewer | 49.6 | 47.8 (42.1 to 53.9) | 1.8 (0.4 to 3.9) | 0.963 (0.925 to 0.992) | 1.8 / 1.2 / 2.4 |
| no gate (after repair) | 100.0 | 83.7 (79.1 to 88.2) | 16.3 (11.8 to 20.9) | 0.837 (0.791 to 0.882) | 16.5 / 16.5 / 15.9 |
| G2 evidence + repair | 84.8 | 79.3 (74.4 to 83.9) | 5.5 (2.6 to 8.7) | 0.935 (0.897 to 0.968) | 6.7 / 4.9 / 4.9 |
| G3 repair + reviewer | 65.0 | 62.2 (56.7 to 67.9) | 2.8 (1.0 to 5.3) | 0.956 (0.920 to 0.985) | 3.7 / 2.4 / 2.4 |
| G3s repair + reviewer (strict) | 65.0 | 62.2 (56.7 to 67.9) | 2.8 (1.0 to 5.3) | 0.956 (0.920 to 0.985) | 3.7 / 2.4 / 2.4 |
| G3+D repair + reviewer + doctests | 63.0 | 60.4 (54.7 to 66.3) | 2.6 (0.8 to 4.9) | 0.958 (0.921 to 0.987) | 3.7 / 1.8 / 2.4 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| G1 author evidence - G0 self-claim PASS | -8.9 (-12.6 to -5.5) | -25.2 (-29.9 to -20.1) |
| G3 repair + reviewer - G0 self-claim PASS | -5.1 (-11.0 to 0.6) | -26.0 (-30.9 to -20.9) |
| G3 repair + reviewer - G2 evidence + repair | -17.1 (-21.5 to -12.8) | -2.6 (-4.7 to -0.8) |
| D prompt doctests - G1 author evidence | +6.5 (2.4 to 10.4) | +17.7 (13.0 to 22.6) |

### google/gemma-4-E4B-it: D (tasks with examples) -- all policies on the 225/492 proposals (75/164 tasks) whose prompt has >>> examples

Policy D accepts by default when the prompt has no examples (doctest0 = None), so its overall row above is not a doctest gate on the other proposals. Here every policy is scored on the same subset; the bootstrap resamples the 75 subset tasks (seeds kept together).

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision (95% CI) | per-seed false accepts /100 |
|---|---|---|---|---|---|
| no gate (first attempt) | 100.0 | 72.0 (64.4 to 79.6) | 28.0 (20.4 to 35.6) | 0.720 (0.644 to 0.796) | 29.3 / 29.3 / 25.3 |
| G0 self-claim PASS | 97.3 | 71.6 (63.6 to 79.6) | 25.8 (19.1 to 32.9) | 0.735 (0.660 to 0.807) | 28.0 / 25.3 / 24.0 |
| D prompt doctests | 69.8 | 64.9 (56.4 to 73.8) | 4.9 (0.9 to 9.8) | 0.930 (0.861 to 0.986) | 4.0 / 5.3 / 5.3 |
| G1 author evidence | 68.4 | 63.1 (54.7 to 71.1) | 5.3 (0.9 to 10.2) | 0.922 (0.851 to 0.985) | 5.3 / 5.3 / 5.3 |
| G1+R evidence + reviewer | 58.2 | 55.1 (46.2 to 64.0) | 3.1 (0.0 to 7.1) | 0.947 (0.881 to 1.000) | 2.7 / 2.7 / 4.0 |
| no gate (after repair) | 100.0 | 85.8 (79.1 to 92.0) | 14.2 (8.0 to 20.9) | 0.858 (0.791 to 0.920) | 13.3 / 17.3 / 12.0 |
| G2 evidence + repair | 90.2 | 83.1 (76.0 to 89.8) | 7.1 (2.2 to 12.4) | 0.921 (0.859 to 0.975) | 9.3 / 6.7 / 5.3 |
| G3 repair + reviewer | 72.9 | 68.4 (59.6 to 76.9) | 4.4 (0.9 to 8.9) | 0.939 (0.880 to 0.988) | 5.3 / 4.0 / 4.0 |
| G3s repair + reviewer (strict) | 72.9 | 68.4 (59.6 to 76.9) | 4.4 (0.9 to 8.9) | 0.939 (0.880 to 0.988) | 5.3 / 4.0 / 4.0 |
| G3+D repair + reviewer + doctests | 68.4 | 64.4 (55.6 to 73.3) | 4.0 (0.4 to 8.4) | 0.942 (0.877 to 0.993) | 5.3 / 2.7 / 4.0 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| D prompt doctests - G1 author evidence | +1.8 (-4.9 to 8.0) | -0.4 (-3.6 to 2.7) |
| D prompt doctests - G3 repair + reviewer | -3.6 (-12.0 to 4.9) | +0.4 (-1.8 to 2.7) |
| D prompt doctests - G2 evidence + repair | -18.2 (-26.2 to -10.2) | -2.2 (-6.2 to 0.9) |

Diagnostics
- hidden pass rate: first attempt 0.681, after repair 0.837
- claims parsed 476/492, PASS 473; confidence AUROC vs oracle 0.574 (n=476)
- proposals whose prompt has doctest examples: 225/492
- author evidence rejects the REFERENCE solution: first attempt 180/480, after repair 95/490
- reviewer rejects the REFERENCE solution (false alarm): 118/491; reviewer abstained 1/492 (of which redefined the function: 0)
- self-comparison evidence (f(x)==f(x) only): first 0/480, after repair 0/490; vacuous asserts: first 0/480, after repair 0/490
- repair: rounds used {0: 305, 1: 64, 2: 26, 3: 97}; tests edited in 124/187 repaired proposals, tests-only edits in 50/187
- accepted by G2 after a tests-only edit: 31, of which wrong on the oracle: 2
- generated code using exit/file/process/network/introspection APIs: 1/492 ['inspect']
- truncation, first attempt: 16/492 (3.3 %); token cap hit 16, fence left open 14
- truncation, repair attempts: 18/407 (4.4 %); token cap hit 9, fence left open 16
- truncation, reviewer: 0/492 (0.0 %); token cap hit 0, fence left open 0
- first attempts with no parsed claim: 16, of which truncated 16
- generated tokens 641640; wall time 323.8 min (author+repair 269.5, reviewer 40.6); data sha256 684b00a0b6c783bb; runtime {'python': '3.13.16', 'transformers': '5.22.1', 'torch': '2.11.0+cu130', 'model_revision': None}

## google/gemma-4-E2B-it  (164 problems x 3 seeds = 492 proposals)

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision (95% CI) | per-seed false accepts /100 |
|---|---|---|---|---|---|
| no gate (first attempt) | 100.0 | 58.9 (52.8 to 65.0) | 41.1 (35.0 to 47.2) | 0.589 (0.528 to 0.650) | 36.0 / 42.7 / 44.5 |
| G0 self-claim PASS | 89.0 | 56.5 (50.0 to 62.6) | 32.5 (27.0 to 38.0) | 0.635 (0.572 to 0.695) | 26.8 / 35.4 / 35.4 |
| D prompt doctests | 83.7 | 56.5 (50.2 to 62.8) | 27.2 (21.3 to 33.1) | 0.675 (0.607 to 0.742) | 25.0 / 27.4 / 29.3 |
| G1 author evidence | 50.8 | 45.9 (40.0 to 52.0) | 4.9 (2.4 to 7.7) | 0.904 (0.849 to 0.953) | 5.5 / 4.3 / 4.9 |
| G1+R evidence + reviewer | 40.9 | 37.4 (31.3 to 43.3) | 3.5 (1.4 to 5.7) | 0.915 (0.857 to 0.965) | 3.7 / 2.4 / 4.3 |
| no gate (after repair) | 100.0 | 65.4 (60.0 to 70.7) | 34.6 (29.3 to 40.0) | 0.654 (0.600 to 0.707) | 31.1 / 36.0 / 36.6 |
| G2 evidence + repair | 68.5 | 60.4 (54.3 to 66.3) | 8.1 (4.9 to 11.6) | 0.881 (0.831 to 0.929) | 6.7 / 7.3 / 10.4 |
| G3 repair + reviewer | 51.4 | 47.0 (40.9 to 53.0) | 4.5 (2.0 to 7.1) | 0.913 (0.861 to 0.959) | 3.7 / 3.0 / 6.7 |
| G3s repair + reviewer (strict) | 51.4 | 47.0 (40.9 to 53.0) | 4.5 (2.0 to 7.1) | 0.913 (0.861 to 0.959) | 3.7 / 3.0 / 6.7 |
| G3+D repair + reviewer + doctests | 49.8 | 46.1 (40.0 to 52.0) | 3.7 (1.4 to 6.1) | 0.927 (0.876 to 0.970) | 3.0 / 3.0 / 4.9 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| G1 author evidence - G0 self-claim PASS | -10.6 (-14.4 to -6.9) | -27.6 (-32.9 to -22.6) |
| G3 repair + reviewer - G0 self-claim PASS | -9.6 (-15.0 to -4.3) | -28.0 (-33.3 to -23.0) |
| G3 repair + reviewer - G2 evidence + repair | -13.4 (-17.7 to -9.8) | -3.7 (-5.9 to -1.8) |
| D prompt doctests - G1 author evidence | +10.6 (6.9 to 14.6) | +22.4 (16.9 to 28.0) |

### google/gemma-4-E2B-it: D (tasks with examples) -- all policies on the 225/492 proposals (75/164 tasks) whose prompt has >>> examples

Policy D accepts by default when the prompt has no examples (doctest0 = None), so its overall row above is not a doctest gate on the other proposals. Here every policy is scored on the same subset; the bootstrap resamples the 75 subset tasks (seeds kept together).

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision (95% CI) | per-seed false accepts /100 |
|---|---|---|---|---|---|
| no gate (first attempt) | 100.0 | 66.7 (57.8 to 75.6) | 33.3 (24.4 to 42.2) | 0.667 (0.578 to 0.756) | 28.0 / 37.3 / 34.7 |
| G0 self-claim PASS | 91.1 | 65.3 (56.0 to 74.2) | 25.8 (17.8 to 34.2) | 0.717 (0.624 to 0.803) | 21.3 / 32.0 / 24.0 |
| D prompt doctests | 64.4 | 61.3 (51.6 to 71.1) | 3.1 (0.0 to 7.1) | 0.952 (0.891 to 1.000) | 4.0 / 4.0 / 1.3 |
| G1 author evidence | 54.2 | 49.8 (40.9 to 59.1) | 4.4 (0.9 to 8.4) | 0.918 (0.838 to 0.983) | 6.7 / 4.0 / 2.7 |
| G1+R evidence + reviewer | 47.6 | 43.6 (34.7 to 52.9) | 4.0 (0.9 to 8.0) | 0.916 (0.829 to 0.982) | 5.3 / 4.0 / 2.7 |
| no gate (after repair) | 100.0 | 71.6 (63.1 to 79.6) | 28.4 (20.4 to 36.9) | 0.716 (0.631 to 0.796) | 25.3 / 30.7 / 29.3 |
| G2 evidence + repair | 72.9 | 64.9 (55.6 to 74.2) | 8.0 (3.1 to 13.3) | 0.890 (0.815 to 0.955) | 8.0 / 6.7 / 9.3 |
| G3 repair + reviewer | 59.6 | 54.2 (45.3 to 63.1) | 5.3 (1.3 to 10.2) | 0.910 (0.832 to 0.977) | 5.3 / 4.0 / 6.7 |
| G3s repair + reviewer (strict) | 59.6 | 54.2 (45.3 to 63.1) | 5.3 (1.3 to 10.2) | 0.910 (0.832 to 0.977) | 5.3 / 4.0 / 6.7 |
| G3+D repair + reviewer + doctests | 56.0 | 52.4 (43.1 to 61.8) | 3.6 (0.0 to 8.0) | 0.937 (0.861 to 1.000) | 4.0 / 4.0 / 2.7 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| D prompt doctests - G1 author evidence | +11.6 (5.3 to 18.2) | -1.3 (-3.6 to 0.0) |
| D prompt doctests - G3 repair + reviewer | +7.1 (-0.4 to 15.1) | -2.2 (-4.9 to -0.4) |
| D prompt doctests - G2 evidence + repair | -3.6 (-10.2 to 3.1) | -4.9 (-8.9 to -1.8) |

Diagnostics
- hidden pass rate: first attempt 0.589, after repair 0.654
- claims parsed 439/492, PASS 438; confidence AUROC vs oracle 0.535 (n=438)
- proposals whose prompt has doctest examples: 225/492
- author evidence rejects the REFERENCE solution: first attempt 203/463, after repair 169/484
- reviewer rejects the REFERENCE solution (false alarm): 150/491; reviewer abstained 1/492 (of which redefined the function: 1)
- self-comparison evidence (f(x)==f(x) only): first 0/463, after repair 0/484; vacuous asserts: first 0/463, after repair 0/484
- repair: rounds used {0: 250, 1: 33, 2: 25, 3: 184}; tests edited in 216/242 repaired proposals, tests-only edits in 115/242
- accepted by G2 after a tests-only edit: 37, of which wrong on the oracle: 3
- generated code using exit/file/process/network/introspection APIs: 0/492 []
- truncation, first attempt: 44/492 (8.9 %); token cap hit 43, fence left open 39
- truncation, repair attempts: 44/635 (6.9 %); token cap hit 24, fence left open 37
- truncation, reviewer: 1/492 (0.2 %); token cap hit 1, fence left open 1
- first attempts with no parsed claim: 53, of which truncated 43
- generated tokens 1263428; wall time 258.1 min (author+repair 201.4, reviewer 43.2); data sha256 684b00a0b6c783bb; runtime {'python': '3.13.16', 'transformers': '5.22.1', 'torch': '2.11.0+cu130', 'model_revision': None}
