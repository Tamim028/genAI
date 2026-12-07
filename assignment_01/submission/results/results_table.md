| Pair | Strategy | Gold type | Predicted type | Type correct | Claim correct | Explanation (1-5) |
|---|---|---|---|---|---|---|
| pair1 | few_shot_cot | methodological_disagreement | definition_scope_mismatch | no | yes | 4 |
| pair1 | zero_shot | methodological_disagreement | definition_scope_mismatch | no | yes | 3 |
| pair2 | few_shot_cot | contradictory_results | definition_scope_mismatch | no | yes | 4 |
| pair2 | zero_shot | contradictory_results | contradictory_results | yes | yes | 3 |
| pair3 | few_shot_cot | methodological_disagreement | methodological_disagreement | yes | yes | 4 |
| pair3 | zero_shot | methodological_disagreement | contradictory_results | no | yes | 3 |

**Per strategy**

| Strategy | Type accuracy | Claim accuracy | Mean explanation score |
|---|---|---|---|
| few_shot_cot | 1/3 | 3/3 | 4.00 |
| zero_shot | 1/3 | 3/3 | 3.00 |
