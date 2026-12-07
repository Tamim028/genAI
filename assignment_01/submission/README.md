# Engineering with GenAI: Detecting Scientific Conflicts

Assignment 1 (Prompting): give an LLM the abstracts of two papers that disagree, ask it to
identify the conflict, and evaluate its answer against a hand-written gold label.

## Repository layout

| Path | Content |
|---|---|
| `Selected_Paper_Pairs` | The three paper pairs, with links and a one-line description of each disagreement |
| `data/pairs.json` | Input texts (abstracts of Paper A and Paper B) sent to the model, identical for all strategies |
| `gold/pair{1,2,3}.json` | Gold-label reference answers (one JSON per pair) |
| `src/prompts.py` | The two prompting strategies (`zero_shot`, `few_shot_cot`) |
| `src/run.py` | Runs every strategy on every pair and writes `outputs/<strategy>/<pair>.json` |
| `src/evaluate.py` | Compares outputs with gold labels and writes `results/results_table.md` |
| `results/manual_scores.json` | Manual judgements: claim correct (yes/no) and explanation score (1-5) |
| `report/` | Report draft |

## Paper pairs

| Pair | Paper A | Paper B | Gold conflict type |
|---|---|---|---|
| 1 | Jain & Wallace (2019), *Attention is not Explanation* | Wiegreffe & Pinter (2019), *Attention is not not Explanation* | methodological_disagreement |
| 2 | Contractor & Reyes (2026), *Experimental Evidence on the Learning Impact of Generative AI* | Barcaui (2025), *ChatGPT as a Cognitive Crutch* | contradictory_results |
| 3 | Zhao et al. (2024), *LongRAG* | Li et al. (2024), *RAG or Long-Context LLMs?* | methodological_disagreement |

## Prompting strategies

1. **`zero_shot`**: a direct instruction with the six conflict-type definitions and the required JSON schema.
2. **`few_shot_cot`**: an expert-reviewer persona, one worked example from a pair outside the evaluation set
   (the power-posing replication, Carney et al. 2010 vs. Ranehill et al. 2015) and a five-step structured
   comparison (research question → findings → method differences → direct or not → label), returned in an
   `analysis` field before the final answer.

Both use the same model (`openai/gpt-oss-120b` via Groq, as in Exercise 4), `temperature = 0`, and the same input texts.

## How to run

```bash
# 1. Create and activate the virtual environment
python3 -m venv assignment_1_pyVE
source assignment_1_pyVE/bin/activate
pip install -r requirements.txt

# 2. Add your Groq API key (https://console.groq.com/keys)
cp .env.example .env        # then edit .env

# 3. Optional: inspect the exact prompts without calling the API
python src/run.py --dry-run

# 4. Run both strategies on all three pairs  ->  outputs/<strategy>/<pair>.json
python src/run.py

# 5. Build the results table  ->  results/results_table.md
python src/evaluate.py
#    fill in results/manual_scores.json (claim_correct, explanation_score), then re-run:
python src/evaluate.py
```

Options: `--strategies zero_shot`, `--pairs pair2`, `--model <groq-model-id>`, `--temperature 0.0`.

## Evaluation

For every pair and strategy:

- **Conflict type**: exact match with the gold label (computed automatically).
- **Conflicting claim**: does it name the actual point of disagreement? (manual, yes/no)
- **Explanation quality**: 1 (wrong) to 5 (as good as the gold explanation) (manual).
