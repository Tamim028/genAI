# Project Context (for AI assistants)

Paste this file into a new chat (ChatGPT, Claude, etc.) so the assistant knows the project.
Last updated: 2026-12-07.

---

## 1. Course and assignment

- **Course:** Engineering with Generative AI (RPTU, Winter Semester 2026/27), 4 CP.
- **Assignment 1:** "Detecting Scientific Conflicts with Prompting". Individual work, graded Pass/Fail.
- **Deadline:** Monday, 7 December 2026, 23:59.
- **Course arc:** the same 3 paper pairs and the same Git repo are used in all three assignments.
  - A1 = prompting (this one): give an LLM two abstracts and ask it to identify the conflict.
  - A2 = RAG: retrieve evidence from the full papers.
  - A3 = agents: analyse and check the proposed conflict.
  - Passing 2 of the 3 assignments is required for exam admission.

### What A1 requires
1. **Three paper pairs** on the same research question that disagree substantively. Full-text PDFs must be openly available (needed for A2).
2. **A gold-label JSON per pair**, written by the student before testing the model. Fields: `pair_id`, `domain`, `paper_a{title,authors,year,doi_or_url}`, `paper_b{...}`, `conflicting_claim`, `conflict_type`, `evidence_a`, `evidence_b`, `explanation`. Use a section, table, figure, or specific description of the result.
3. **At least 2 prompting strategies run on all 3 pairs.** The model returns JSON with `conflicting_claim`, `conflict_type` (one of 6 categories) and `explanation` (2–4 sentences). Paper texts must stay identical across strategies.
4. **Evaluation per pair × strategy:** conflict type correct? conflicting claim correct? explanation score 1 (wrong) to 5 (as good as gold, judged manually). Present as a small table.
5. **Submission:** the 3 pairs + 3 gold JSONs; code in Git with a README explaining how to reproduce; a report of at most 2 pages with: how the pairs were found and why they conflict, the prompts, a results table, ≥1 explained failure case, a discussion of "can a conflict be identified from abstracts alone? what evidence was missing?", and a statement of which AI tools were used and for what.
6. **Pass criteria:** 3 genuinely conflicting pairs with complete gold JSONs; code that runs ≥2 strategies on all pairs and produces JSON; a report with prompts, a comparison table and ≥1 explained failure. A well-documented failure is fine.

### The 6 conflict types (use these exact labels)
| Label | Meaning |
|---|---|
| `contradictory_results` | Opposing findings for the same question |
| `methodological_disagreement` | Differences in methods, data or setups lead to different conclusions |
| `replication_failure` | A later study cannot reproduce an earlier result |
| `definition_scope_mismatch` | Apparent conflict from different definitions, populations or conditions |
| `effect_size_disagreement` | Same direction, very different magnitudes |
| `outdated_information` | An earlier claim is challenged by newer evidence |

---

## 2. The three paper pairs (with gold labels)

### Pair 1: Attention and explainability → `methodological_disagreement`
- **A:** Jain & Wallace (2019), *Attention is not Explanation*, NAACL. doi:10.18653/v1/N19-1357
- **B:** Wiegreffe & Pinter (2019), *Attention is not not Explanation*, EMNLP. doi:10.18653/v1/D19-1002
- **Claim:** Attention weights in RNN-based NLP classifiers provide meaningful explanations of predictions.
- **Evidence A:** §4.1, Table 2 / Fig. 2: attention is weakly correlated (Kendall τ) with gradient and leave-one-out importance. §4.2, Figs. 3–5: permuted or adversarial attention leaves predictions unchanged.
- **Evidence B:** §3.2, Table 2: uniform attention performs about as well on several datasets, so those tasks can't test attention. §3.3, Fig. 3: adversarial JSD is comparable to seed variance. §3.4, Table 3: pretrained attention helps a diagnostic MLP. §4, Table 4: model-consistent adversarial attention performs poorly in the diagnostic. §5: the answer depends on the definition of explanation.
- **Why:** different test designs (per-instance swapping without retraining vs. model-consistent training and baselines) and different definitions of "explanation".

### Pair 2: GenAI and student learning → `contradictory_results` (could be argued as `definition_scope_mismatch`)
- **A:** Contractor & Reyes (2026), *Experimental Evidence on the Learning Impact of Generative AI*, arXiv:2607.08849
- **B:** Barcaui (2025), *ChatGPT as a Cognitive Crutch: Evidence from a Randomized Controlled Trial on Knowledge Retention*, Social Sciences & Humanities Open, doi:10.1016/j.ssaho.2025.102287
- **Claim:** Using generative AI while studying improves retained knowledge on a delayed, unaided test.
- **Evidence A:** §4.2, Table 4: proctored, in-person, single-session RCT (Middlebury College). AI access gives +7.2 pp (0.28 SD, p = .021) on the immediate test and +3.9 pp (0.21 SD, p = .068) one week later. §5.3, Table 7: gains persist for "augmentation" (AI as tutor) and fade for "automation" (AI writes).
- **Evidence B:** RCT, n = 120 undergraduates, unrestricted ChatGPT vs. traditional study. Surprise test 45 days later: 57.5% vs. 68.5%, t(83) = −3.19, p = .002, d = 0.68. The [published open PDF](https://www.csueastbay.edu/writing/files/docs/chat-gpt-as-cognitive-crutch.pdf#page=7) confirms the results in §9, Figs. 4–5. Sections 8.5–8.6 describe the assessment. Of 120 participants, 85 completed the delayed test. The gold JSON now cites the published version.
- **Why:** opposite directions, but the task, the type of AI use, the restrictions and the delay (1 week vs. 45 days) differ. A's "automation fades" result agrees with B's "cognitive crutch" mechanism.

### Pair 3: RAG vs. long-context LLMs → `methodological_disagreement`
- **A:** Zhao et al. (2024), *LongRAG: A Dual-Perspective RAG Paradigm for Long-Context QA*, EMNLP. doi:10.18653/v1/2024.emnlp-main.1259
- **B:** Li et al. (2024), *Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach*, EMNLP Industry. doi:10.18653/v1/2024.emnlp-industry.66
- **Claim:** For long-context QA, RAG outperforms feeding the full context to a long-context LLM.
- **Evidence A:** §5, Table 1 (HotpotQA, 2WikiMQA, MuSiQue): LongRAG-Llama2-13B averages 46.88 vs. 39.94 for LongLoRA-13B-32k (the "+6.94") and 34.18 for LongAlign-7B-64k. The long-context baselines are small Llama-2 models.
- **Evidence B:** §3, Table 1 (Contriever retriever, 9 LongBench/∞Bench tasks): long context beats plain top-k RAG on average for Gemini-1.5-Pro (49.70 vs. 37.33), GPT-4o (48.67 vs. 32.60) and GPT-3.5-Turbo (32.07 vs. 30.33). §5.3, Table 2: same with the Dragon retriever. §4: Self-Route matches long-context performance at lower cost.
- **Why:** an engineered, fine-tuned RAG pipeline vs. small long-context models in A, and plain RAG vs. frontier long-context models in B. "RAG" and "long-context LLM" mean different things in the two papers.

---

## 3. Repository layout (current state)

```
GenAIGit/
├── AI_CONTEXT.md
├── Class_Resources/
└── assignment_01/
    ├── todo/
    │   └── Assignment_1_TODO.pdf
    └── submission/
        ├── README.md and SubmissionsReadme.txt
        ├── Selected_Paper_Pairs
        ├── data/pairs.json
        ├── gold/
        ├── src/
        ├── outputs/ and results/
        ├── report/
        ├── requirements.txt and .env.example
        └── assignment_1_pyVE/  (Git-ignored)
```

### Prompting strategies (in `src/prompts.py`)
1. **`zero_shot`:** a generic system prompt plus a direct instruction with the 6 category definitions and the JSON schema.
2. **`few_shot_cot`:** an expert meta-scientist persona; one worked example from a pair OUTSIDE the evaluation set (power posing: Carney et al. 2010 vs. Ranehill et al. 2015, labelled `replication_failure`); 5 explicit steps (research question → findings A/B with numbers → method/scope differences → direct contradiction or not → label). Returns an extra `analysis` object before the 3 required keys.

Both strategies: papers wrapped in `<paper_a>` / `<paper_b>` tags. Model `openai/gpt-oss-120b` via the Groq API (same as Exercise 4), temperature 0, JSON mode with a fallback parser.

### How to run
```bash
cd assignment_01/submission
source assignment_1_pyVE/bin/activate
pip install -r requirements.txt
cp .env.example .env            # add GROQ_API_KEY
python src/run.py --dry-run     # print prompts only
python src/run.py               # → outputs/
python src/evaluate.py          # → results/results_table.md + results/manual_scores.json
# fill manual_scores.json (claim_correct: true/false, explanation_score: 1-5), then:
python src/evaluate.py
```

---

## 4. Assignment 1 verification

**Status — incomplete.** Checked against the local assignment brief on 7 December 2026.

| Requirement | Verified status |
|---|---|
| Three paper pairs with open full text | Three pairs are listed, and full-text PDFs were located for all six papers. Pair 2 needs the most care in explaining the disagreement. |
| Three student-authored gold answers | All three JSON files parse and contain the required fields. Pair 2 now cites the published evidence. Review all three references against the papers and finalize them and record any corrections transparently, since the outputs have already been generated. |
| Two strategies tested on all three pairs | The dry run rendered all six prompts. The live Groq run completed and saved six valid JSON outputs. |
| Six scored comparisons | The results table records six type comparisons. Both strategies matched the recorded label on 1 of 3 pairs. Codex drafted all six claim and explanation ratings with reasons. The student should review them before submission. |
| Report of at most two pages | The draft includes the type results, an observed Pair 3 failure, and the AI-use statement. It includes provisional claim and explanation scores. It still needs student review of those scores, the actual search process, prompt text, and a page-count check after export. |
| Code and README in Git | The README has reproduction instructions. Only the initial README is tracked at the time of this check, and the assignment deliverables are pending commit. |

### Options for Pair 2

- **Recommended — keep the pair and use `definition_scope_mismatch` if it matches your reading.** Paper A has a positive one-week point estimate (+0.21 SD, p = .068). Paper B reports lower retention after 45 days under a different study protocol. Explain how the timing, task, and AI-use conditions affect what each result supports. The published citation and §9 evidence are in the draft gold JSON. [Contractor and Reyes PDF](https://arxiv.org/pdf/2607.08849) · [Barcaui PDF](https://www.csueastbay.edu/writing/files/docs/chat-gpt-as-cognitive-crutch.pdf#page=7)
- **Keep `contradictory_results` if you can defend the comparison.** State that the point estimates have opposite signs and give the p-value and design differences. Explain which shared claim makes this a substantive disagreement.
- **Replace the pair if the comparison is too weak.** Choose two open-PDF studies with more comparable interventions, outcomes, and follow-up periods. Update the paper list, input abstracts, gold file, README, and report before running both strategies. The chosen pairs carry forward to Assignments 2 and 3.

### Suggestions for finishing

1. Finalize the three gold answers yourself. For Pair 2, align the cited paper version, abstract, evidence, and label across the submission files.
2. Set `GROQ_API_KEY` locally and run `python src/run.py`. Check for six outputs with the required JSON fields, a valid conflict label, and a two- to four-sentence explanation.
3. Judge all six claims and explanations manually, record the scores with brief reasons, and regenerate the comparison table.
4. Include the prompt wording within the two-page report and point to `src/prompts.py` for the complete runnable templates. Analyze an observed error or weak explanation using the saved output and relevant paper evidence. Update the AI-use disclosure to reflect what you actually did, including any audit assistance you relied on.
5. Export the report and confirm the page count. Commit the reproducible deliverables, check that `.env` is excluded, and verify that the submission repository contains the intended files.

### Observed disagreements with the recorded gold labels
- Pair 2 was labelled `definition_scope_mismatch` by the few-shot strategy. The zero-shot label matched the recorded gold.
- Pair 3 was labelled `contradictory_results` by the zero-shot strategy: the abstracts don't reveal WHICH long-context baselines LongRAG used, so the methodological cause can't be seen.
- Pair 1 was labelled `definition_scope_mismatch` by both strategies: Paper B's abstract explicitly mentions "definition of explanation".

### Key point for the "abstracts alone?" discussion
Abstracts show THAT the papers disagree but usually not WHY. The decisive evidence is in the full text: the baseline tables (Pair 3), the uniform-attention and seed-variance experiments (Pair 1), the type of AI use and the test protocol (Pair 2). This motivates RAG in Assignment 2.

---

## 5. Notes for the assistant
- Use the exact conflict-type labels above.
- Keep paper texts identical across strategies; only the prompt should change.
- The report has a hard limit of 2 pages.
- Never put API keys in code, notebooks or the report.
- AI-tool use must be disclosed in the report. Claude Code was used to scaffold the repo, fetch the abstracts and draft the gold labels and report outline.
