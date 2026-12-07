# Assignment 1: Detecting Scientific Conflicts with Prompting*

## 1. Paper pairs and how they were found

The pairs were searched using Chatgpt then verified their authencity in google scholar. Then reverified with Claude for better suggestions. Finally, based on these summary these pairs are selected. [The texts are modified using Claude.]

- **Pair 1: attention as explanation (methodological disagreement).** Jain & Wallace (2019) argue that attention weights are not explanations; Wiegreffe & Pinter (2019) reply directly that this depends on how explanation is defined and tested. This is a meaningful conflict because both papers use the same models and datasets but reach opposite conclusions through different test designs.
- **Pair 2: generative AI and learning (contradictory results).** Contractor & Reyes (2026) find that AI access raises test scores, with a positive one-week estimate (+0.21 SD, p = .068). Barcaui (2025) finds that ChatGPT users retain less after 45 days (d = 0.68). The effects point in opposite directions, although the task, the type of AI use and the delay all differ.
- **Pair 3: RAG vs. long-context LLMs (methodological disagreement).** LongRAG reports beating long-context LLMs by 6.94 points; Li et al. report that long-context LLMs consistently beat RAG. The conflict comes mainly from which baselines are compared (small long-context models vs. Gemini-1.5-Pro and GPT-4o).

## 2. Prompts

Model: `openai/gpt-oss-120b` (Groq), temperature 0. Input: the two abstracts, labelled `<paper_a>` and `<paper_b>`. The full prompt text is in `src/prompts.py`.

- **S1 zero-shot:** a direct instruction plus the six category definitions and the JSON schema.
- **S2 few-shot + CoT:** a reviewer persona, one worked example (power posing, a replication failure) and five reasoning steps (question → findings → method differences → direct contradiction or not → label), returned as an `analysis` object before the answer.

## 3. Results

| Pair | Strategy | Gold type | Predicted type | Type correct | Claim correct | Explanation (1-5) |
|---|---|---|---|---|---|---|
| pair1 | few_shot_cot | methodological_disagreement | definition_scope_mismatch | no | yes | 4 |
| pair1 | zero_shot | methodological_disagreement | definition_scope_mismatch | no | yes | 3 |
| pair2 | few_shot_cot | contradictory_results | definition_scope_mismatch | no | yes | 4 |
| pair2 | zero_shot | contradictory_results | contradictory_results | yes | yes | 3 |
| pair3 | few_shot_cot | methodological_disagreement | methodological_disagreement | yes | yes | 4 |
| pair3 | zero_shot | methodological_disagreement | contradictory_results | no | yes | 3 |

Both strategies matched the recorded conflict type on one of three pairs. All six answers identified the main point of disagreement. The structured prompt averaged 4.0/5 for explanation quality and the zero-shot prompt averaged 3.0/5. These provisional ratings credit accurate comparisons of the findings and account for missing methodological context or overstatements.

## 4. Failure analysis

For Pair 3, the zero-shot answer chose `contradictory_results`. It identified the opposite performance rankings but treated them as evidence for a direct contradiction. LongRAG evaluated a specialized RAG system against smaller long-context baselines on multi-hop QA, while Li et al. compared standard retrieval with larger long-context models on a broader benchmark suite. The abstracts report the different rankings but give limited detail about those comparisons. The structured prompt elicited a comparison of the datasets, model sizes, and evaluation protocols and matched the reference label, `methodological_disagreement`.

## 5. Can a conflict be identified from abstracts alone?


Abstracts are usually enough to see *that* the papers disagree, but often not *why*. The evidence that decides the conflict type sits in the full text: for Pair 3, the baseline models in LongRAG's Table 1 versus the frontier models in Li et al.'s Table 1; for Pair 1, the uniform-attention baseline and the seed-variance results (Wiegreffe & Pinter §3.2–3.3); for Pair 2, the type of AI use (augmentation vs. automation, Contractor & Reyes §5.3) and the study protocol. Retrieving these passages is the motivation for RAG in Assignment 2.

## 6. Use of AI tools

Claude Code (Anthropic) helped scaffold the repository, collect abstracts, and draft the reference answers and report outline. Codex (OpenAI) checked the repository against the brief and verified the published source and evidence for Pair 2. Codex also ran the experiment, drafted the claim and explanation ratings for review, and drafted the failure analysis. Both strategies used GPT-OSS 120B through GroqCloud.

**[GitHub repository](https://github.com/Tamim028/genAI)**
