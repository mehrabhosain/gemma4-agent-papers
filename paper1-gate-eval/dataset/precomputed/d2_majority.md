
## google/gemma-4-E4B-it: majority vote vs gates (492 proposals, repaired code)

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |
|---|---|---|---|---|
| G2 evidence + repair | 84.8 | 79.3 (74.4 to 83.9) | 5.5 (2.6 to 8.7) | 0.935 |
| G3 repair + reviewer | 65.0 | 62.2 (56.7 to 67.9) | 2.8 (1.0 to 5.3) | 0.956 |
| Majority (2 of 3 agree) | 84.8 | 80.1 (75.0 to 85.0) | 4.7 (1.8 to 7.9) | 0.945 |
| Unanimous (3 of 3) | 70.1 | 66.7 (59.6 to 74.0) | 3.5 (1.0 to 6.5) | 0.951 |
| G2 AND majority | 80.7 | 76.4 (70.9 to 81.7) | 4.3 (1.8 to 7.3) | 0.947 |
| G3 AND majority | 62.6 | 60.4 (54.9 to 66.3) | 2.2 (0.6 to 4.5) | 0.964 |
| G3 AND unanimous | 52.2 | 50.0 (43.3 to 57.1) | 2.2 (0.6 to 4.5) | 0.957 |
| G3 OR majority | 87.2 | 81.9 (77.0 to 86.6) | 5.3 (2.2 to 8.7) | 0.939 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| Majority (2 of 3 agree) - G2 evidence + repair | +0.8 (-1.8 to 3.5) | -0.8 (-2.0 to 0.4) |
| Majority (2 of 3 agree) - G3 repair + reviewer | +17.9 (13.0 to 23.2) | +1.8 (0.0 to 4.1) |
| G3 AND majority - G3 repair + reviewer | -1.8 (-3.7 to -0.4) | -0.6 (-1.4 to 0.0) |
| G3 AND majority - Majority (2 of 3 agree) | -19.7 (-24.6 to -15.2) | -2.4 (-4.7 to -0.8) |
| G2 AND majority - Majority (2 of 3 agree) | -3.7 (-5.7 to -2.0) | -0.4 (-1.2 to 0.0) |
| Unanimous (3 of 3) - G3 repair + reviewer | +4.5 (-2.2 to 11.2) | +0.6 (-0.8 to 2.4) |

Matched false-accept rate: for each policy, the highest-yield policy of the other family whose false-accept rate is at most as high:

- G2 evidence + repair (false accepts 5.5, yield 79.3): Majority (2 of 3 agree) has false accepts 4.7, yield 80.1
- G3 repair + reviewer (false accepts 2.8, yield 62.2): no policy of the other family reaches this false-accept rate
- Majority (2 of 3 agree) (false accepts 4.7, yield 80.1): G3 repair + reviewer has false accepts 2.8, yield 62.2
- Unanimous (3 of 3) (false accepts 3.5, yield 66.7): G3 repair + reviewer has false accepts 2.8, yield 62.2

## google/gemma-4-E4B-it: first-attempt majority vote vs G1 (492 proposals, first-attempt code; agreement inputs from docstrings and first-attempt tests only)

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |
|---|---|---|---|---|
| G1 author evidence | 62.0 | 58.3 (53.0 to 64.0) | 3.7 (1.4 to 6.5) | 0.941 |
| G1+R evidence + reviewer | 49.6 | 47.8 (42.1 to 53.9) | 1.8 (0.4 to 3.9) | 0.963 |
| Majority, first attempt (2 of 3) | 65.0 | 60.8 (54.3 to 67.7) | 4.3 (1.4 to 7.7) | 0.934 |
| Unanimous, first attempt (3 of 3) | 47.6 | 43.9 (36.6 to 51.8) | 3.7 (1.2 to 7.3) | 0.923 |
| G1 AND majority (first attempt) | 56.1 | 52.8 (46.5 to 59.6) | 3.3 (1.0 to 6.1) | 0.942 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| Majority, first attempt (2 of 3) - G1 author evidence | +2.4 (-1.2 to 6.5) | +0.6 (-0.4 to 1.8) |
| Unanimous, first attempt (3 of 3) - G1 author evidence | -14.4 (-20.1 to -8.7) | +0.0 (-1.4 to 1.4) |
| G1 AND majority (first attempt) - G1 author evidence | -5.5 (-7.5 to -3.5) | -0.4 (-1.0 to 0.0) |

## google/gemma-4-E2B-it: majority vote vs gates (492 proposals, repaired code)

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |
|---|---|---|---|---|
| G2 evidence + repair | 68.5 | 60.4 (54.3 to 66.3) | 8.1 (4.9 to 11.6) | 0.881 |
| G3 repair + reviewer | 51.4 | 47.0 (40.9 to 53.0) | 4.5 (2.0 to 7.1) | 0.913 |
| Majority (2 of 3 agree) | 63.0 | 57.7 (51.0 to 64.2) | 5.3 (2.4 to 8.5) | 0.916 |
| Unanimous (3 of 3) | 45.1 | 42.5 (35.0 to 50.0) | 2.6 (0.6 to 5.3) | 0.941 |
| G2 AND majority | 59.1 | 54.3 (47.2 to 60.8) | 4.9 (2.2 to 7.9) | 0.918 |
| G3 AND majority | 45.7 | 42.3 (36.0 to 48.6) | 3.5 (1.2 to 5.9) | 0.924 |
| G3 AND unanimous | 33.7 | 31.9 (25.4 to 38.4) | 1.8 (0.4 to 3.9) | 0.946 |
| G3 OR majority | 68.7 | 62.4 (56.3 to 68.1) | 6.3 (3.5 to 9.6) | 0.908 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| Majority (2 of 3 agree) - G2 evidence + repair | -2.6 (-6.1 to 1.0) | -2.8 (-5.1 to -1.0) |
| Majority (2 of 3 agree) - G3 repair + reviewer | +10.8 (5.5 to 16.5) | +0.8 (-0.8 to 2.6) |
| G3 AND majority - G3 repair + reviewer | -4.7 (-7.1 to -2.6) | -1.0 (-2.0 to -0.2) |
| G3 AND majority - Majority (2 of 3 agree) | -15.4 (-20.3 to -11.2) | -1.8 (-3.7 to -0.4) |
| G2 AND majority - Majority (2 of 3 agree) | -3.5 (-5.9 to -1.4) | -0.4 (-1.0 to 0.0) |
| Unanimous (3 of 3) - G3 repair + reviewer | -4.5 (-10.6 to 2.0) | -1.8 (-4.1 to 0.2) |

Matched false-accept rate: for each policy, the highest-yield policy of the other family whose false-accept rate is at most as high:

- G2 evidence + repair (false accepts 8.1, yield 60.4): Majority (2 of 3 agree) has false accepts 5.3, yield 57.7
- G3 repair + reviewer (false accepts 4.5, yield 47.0): Unanimous (3 of 3) has false accepts 2.6, yield 42.5
- Majority (2 of 3 agree) (false accepts 5.3, yield 57.7): G3 repair + reviewer has false accepts 4.5, yield 47.0
- Unanimous (3 of 3) (false accepts 2.6, yield 42.5): no policy of the other family reaches this false-accept rate

## google/gemma-4-E2B-it: first-attempt majority vote vs G1 (492 proposals, first-attempt code; agreement inputs from docstrings and first-attempt tests only)

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |
|---|---|---|---|---|
| G1 author evidence | 50.8 | 45.9 (40.0 to 52.0) | 4.9 (2.4 to 7.7) | 0.904 |
| G1+R evidence + reviewer | 40.9 | 37.4 (31.3 to 43.3) | 3.5 (1.4 to 5.7) | 0.915 |
| Majority, first attempt (2 of 3) | 58.9 | 53.0 (46.3 to 59.8) | 5.9 (3.0 to 9.1) | 0.900 |
| Unanimous, first attempt (3 of 3) | 43.9 | 40.4 (32.9 to 48.0) | 3.5 (1.2 to 6.3) | 0.921 |
| G1 AND majority (first attempt) | 44.9 | 41.3 (35.0 to 47.8) | 3.7 (1.4 to 6.3) | 0.919 |

Paired differences (same resampled tasks), per 100 proposals:

| A minus B | d yield (95% CI) | d false accepts (95% CI) |
|---|---|---|
| Majority, first attempt (2 of 3) - G1 author evidence | +7.1 (2.6 to 11.8) | +1.0 (-1.2 to 3.7) |
| Unanimous, first attempt (3 of 3) - G1 author evidence | -5.5 (-11.4 to 0.4) | -1.4 (-3.9 to 1.2) |
| G1 AND majority (first attempt) - G1 author evidence | -4.7 (-6.9 to -2.6) | -1.2 (-2.4 to -0.2) |
