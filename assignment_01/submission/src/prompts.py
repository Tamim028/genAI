"""Prompt templates for the two prompting strategies.

Strategy 1 - zero_shot:      direct instruction, category definitions, JSON output.
Strategy 2 - few_shot_cot:   expert persona + one worked example (from a paper pair that
                             is NOT in the evaluation set) + an explicit step-by-step
                             evidence comparison before the final JSON answer.

Both strategies receive exactly the same paper texts (see data/pairs.json), so the
only thing that changes between runs is the prompt.
"""

CONFLICT_TYPES = {
    "contradictory_results": "The studies report opposing findings for the same question.",
    "methodological_disagreement": "Differences in methods, data, or experimental setups lead to different conclusions.",
    "replication_failure": "A later study cannot reproduce a result reported by an earlier study.",
    "definition_scope_mismatch": "The apparent conflict may come from different definitions, populations, or conditions.",
    "effect_size_disagreement": "Both studies find an effect in the same direction but estimate very different magnitudes.",
    "outdated_information": "A claim from an earlier paper is challenged by more recent evidence.",
}

_TYPE_LIST = "\n".join(f"- {k}: {v}" for k, v in CONFLICT_TYPES.items())

_PAPERS_BLOCK = """<paper_a>
Title: {a_title}
{a_text}
</paper_a>

<paper_b>
Title: {b_title}
{b_text}
</paper_b>"""


# ---------------------------------------------------------------------------
# Strategy 1: zero-shot
# ---------------------------------------------------------------------------
ZERO_SHOT_SYSTEM = "You are a helpful assistant. You always answer with a single valid JSON object."

ZERO_SHOT_USER = """Below are texts from two scientific papers, Paper A and Paper B. They address the same research question but disagree.

""" + _PAPERS_BLOCK + """

Identify the scientific conflict between Paper A and Paper B.

Choose conflict_type from exactly one of these categories:
""" + _TYPE_LIST + """

Return only a JSON object with these keys:
{{
  "conflicting_claim": "<the main claim on which the papers disagree, one sentence>",
  "conflict_type": "<one category name from the list above>",
  "explanation": "<two to four sentences explaining the disagreement>"
}}"""


# ---------------------------------------------------------------------------
# Strategy 2: persona + few-shot + chain-of-thought (structured evidence comparison)
# ---------------------------------------------------------------------------
FEW_SHOT_COT_SYSTEM = (
    "You are an experienced meta-scientist and peer reviewer who specialises in "
    "analysing disagreements between research papers. You reason carefully about "
    "methods, data, populations and definitions before judging whether two papers "
    "truly contradict each other. You always answer with a single valid JSON object."
)

_WORKED_EXAMPLE = """<example>
<paper_a>
Title: Power Posing: Brief Nonverbal Displays Affect Neuroendocrine Levels and Risk Tolerance (Carney, Cuddy & Yap, 2010)
Participants (n = 42) who held high-power poses for two minutes showed increased testosterone, decreased cortisol, increased feelings of power and greater risk tolerance compared with participants who held low-power poses.
</paper_a>
<paper_b>
Title: Assessing the Robustness of Power Posing: No Effect on Hormones and Risk Tolerance in a Large Sample of Men and Women (Ranehill et al., 2015)
In a conceptual replication with a much larger sample (n = 200), power posing had no significant effect on testosterone, cortisol, or financial risk taking. It only increased self-reported feelings of power.
</paper_b>

Answer:
{{
  "analysis": {{
    "research_question": "Do brief high-power poses change hormone levels and risk-taking behaviour?",
    "finding_a": "Power poses raise testosterone, lower cortisol and increase risk tolerance (n = 42).",
    "finding_b": "No effect on hormones or risk taking in n = 200; only self-reported power increases.",
    "method_differences": "Paper B is a later, larger replication with a similar protocol; sample size and statistical power differ most.",
    "direct_contradiction_or_not": "Direct: the behavioural and hormonal effects reported by A are not reproduced by B."
  }},
  "conflicting_claim": "Holding high-power poses for a short time increases testosterone, lowers cortisol and increases risk tolerance.",
  "conflict_type": "replication_failure",
  "explanation": "Paper A reports hormonal and behavioural effects of brief power poses in a small sample. Paper B repeats the experiment with almost five times as many participants and finds no hormonal or risk-taking effect, only a change in self-reported feelings of power. Because a later, better-powered study fails to reproduce the original result, this is a replication failure."
}}
</example>"""

FEW_SHOT_COT_USER = """Your task is to identify the scientific conflict between two papers.

Conflict categories (choose exactly one):
""" + _TYPE_LIST + """

Work step by step before deciding:
1. State the shared research question.
2. Summarise the key finding of Paper A and of Paper B, quoting numbers where available.
3. Compare methods, data, models, populations, time frames and definitions.
4. Decide whether this is a direct contradiction, or whether the difference is explained by methods or scope.
5. Only then choose the conflict_type and write the explanation.

Here is a worked example of the expected reasoning and output:

""" + _WORKED_EXAMPLE + """

Now analyse the following pair:

""" + _PAPERS_BLOCK + """

Return only a JSON object with exactly these keys:
{{
  "analysis": {{
    "research_question": "...",
    "finding_a": "...",
    "finding_b": "...",
    "method_differences": "...",
    "direct_contradiction_or_not": "..."
  }},
  "conflicting_claim": "<the main claim on which the papers disagree, one sentence>",
  "conflict_type": "<one category name from the list>",
  "explanation": "<two to four sentences explaining the disagreement>"
}}"""


STRATEGIES = {
    "zero_shot": (ZERO_SHOT_SYSTEM, ZERO_SHOT_USER),
    "few_shot_cot": (FEW_SHOT_COT_SYSTEM, FEW_SHOT_COT_USER),
}


def build_messages(strategy: str, pair: dict) -> list[dict]:
    system, user_tpl = STRATEGIES[strategy]
    user = user_tpl.format(
        a_title=pair["paper_a"]["title"],
        a_text=pair["paper_a"]["text"],
        b_title=pair["paper_b"]["title"],
        b_text=pair["paper_b"]["text"],
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]
