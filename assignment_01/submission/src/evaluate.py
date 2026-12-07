"""Compare model outputs with the gold labels and build the results table.

Usage:
    python src/evaluate.py

- conflict_type is checked automatically (exact match with the gold label).
- conflicting_claim (correct yes/no) and explanation score (1-5) are MANUAL judgements.
  Fill them in results/manual_scores.json (created with nulls on first run), then
  run this script again to update results/results_table.md.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOLD = ROOT / "gold"
OUT = ROOT / "outputs"
RES = ROOT / "results"
MANUAL = RES / "manual_scores.json"


def main() -> None:
    RES.mkdir(exist_ok=True)
    gold = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(GOLD.glob("*.json"))}
    outputs = sorted(OUT.glob("*/*.json"))
    if not outputs:
        raise SystemExit("No outputs found. Run `python src/run.py` first.")

    manual = json.loads(MANUAL.read_text(encoding="utf-8")) if MANUAL.exists() else {}
    rows = []
    for path in outputs:
        rec = json.loads(path.read_text(encoding="utf-8"))
        key = f"{rec['pair_id']}/{rec['strategy']}"
        g = gold[rec["pair_id"]]
        pred_type = rec["output"].get("conflict_type")
        manual.setdefault(key, {"claim_correct": None, "explanation_score": None, "notes": ""})
        m = manual[key]
        rows.append({
            "pair": rec["pair_id"],
            "strategy": rec["strategy"],
            "gold_type": g["conflict_type"],
            "pred_type": pred_type,
            "type_ok": pred_type == g["conflict_type"],
            "claim_ok": m["claim_correct"],
            "score": m["explanation_score"],
        })

    MANUAL.write_text(json.dumps(manual, indent=2, ensure_ascii=False), encoding="utf-8")

    def fmt(v):
        return "?" if v is None else ("yes" if v is True else "no" if v is False else str(v))

    lines = [
        "| Pair | Strategy | Gold type | Predicted type | Type correct | Claim correct | Explanation (1-5) |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in sorted(rows, key=lambda r: (r["pair"], r["strategy"])):
        lines.append(
            f"| {r['pair']} | {r['strategy']} | {r['gold_type']} | {r['pred_type']} | "
            f"{fmt(r['type_ok'])} | {fmt(r['claim_ok'])} | {fmt(r['score'])} |"
        )

    lines += ["", "**Per strategy**", "", "| Strategy | Type accuracy | Claim accuracy | Mean explanation score |", "|---|---|---|---|"]
    for s in sorted({r["strategy"] for r in rows}):
        rs = [r for r in rows if r["strategy"] == s]
        type_acc = sum(r["type_ok"] for r in rs)
        claims = [r["claim_ok"] for r in rs if r["claim_ok"] is not None]
        scores = [r["score"] for r in rs if r["score"] is not None]
        claim_txt = f"{sum(claims)}/{len(claims)}" if claims else "?"
        score_txt = f"{sum(scores) / len(scores):.2f}" if scores else "?"
        lines.append(f"| {s} | {type_acc}/{len(rs)} | {claim_txt} | {score_txt} |")

    table = "\n".join(lines) + "\n"
    (RES / "results_table.md").write_text(table, encoding="utf-8")
    print(table)
    if any(r["claim_ok"] is None or r["score"] is None for r in rows):
        print(f"Fill in the manual judgements in {MANUAL.relative_to(ROOT)} and re-run.")


if __name__ == "__main__":
    main()
