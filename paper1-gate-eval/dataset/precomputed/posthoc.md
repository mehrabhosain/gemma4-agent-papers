
## google/gemma-4-E4B-it: test drift

- repaired proposals whose final code FAILS the author's original tests: 123/185; of those accepted by G2: 51, wrong on the oracle: 8

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |
|---|---|---|---|---|
| G2 evidence + repair | 84.8 | 79.3 (74.4 to 83.9) | 5.5 (2.6 to 8.7) | 0.935 |
| G2L repair, original tests locked | 74.4 | 70.5 (65.4 to 76.0) | 3.9 (1.4 to 6.7) | 0.948 |
| G3 repair + reviewer | 65.0 | 62.2 (56.7 to 67.9) | 2.8 (1.0 to 5.3) | 0.956 |
| G3L locked + reviewer | 58.9 | 56.9 (51.0 to 63.0) | 2.0 (0.4 to 4.1) | 0.966 |

## google/gemma-4-E2B-it: test drift

- repaired proposals whose final code FAILS the author's original tests: 202/241; of those accepted by G2: 52, wrong on the oracle: 12

| Policy | accepted /100 | yield /100 (95% CI) | false accepts /100 (95% CI) | precision |
|---|---|---|---|---|
| G2 evidence + repair | 68.5 | 60.4 (54.3 to 66.3) | 8.1 (4.9 to 11.6) | 0.881 |
| G2L repair, original tests locked | 57.9 | 52.2 (46.3 to 57.9) | 5.7 (2.8 to 8.7) | 0.902 |
| G3 repair + reviewer | 51.4 | 47.0 (40.9 to 53.0) | 4.5 (2.0 to 7.1) | 0.913 |
| G3L locked + reviewer | 46.5 | 42.5 (36.6 to 48.6) | 4.1 (1.8 to 6.7) | 0.913 |

## Cross-model reviewer (G3 = repaired code passes its evidence and the reviewer's tests)

| Author | Reviewer | accepted /100 | yield /100 | false accepts /100 | precision | reviewer false alarms on reference |
|---|---|---|---|---|---|---|
| gemma-4-E4B-it | gemma-4-E4B-it | 65.0 | 62.2 | 2.8 | 0.956 | 118/491 |
| gemma-4-E4B-it | gemma-4-E2B-it | 60.0 | 56.7 | 3.3 | 0.946 | 150/491 |
- paired swap, author gemma-4-E4B-it reviewed by gemma-4-E2B-it: false accepts 14 -> 16, +0.4 per 100 (95% CI -0.8 to 2.0)
| gemma-4-E2B-it | gemma-4-E4B-it | 52.6 | 49.2 | 3.5 | 0.934 | 118/491 |
- paired swap, author gemma-4-E2B-it reviewed by gemma-4-E4B-it: false accepts 22 -> 17, -1.0 per 100 (95% CI -2.6 to 0.4)
| gemma-4-E2B-it | gemma-4-E2B-it | 51.4 | 47.0 | 4.5 | 0.913 | 150/491 |
