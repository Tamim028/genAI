"""Run every prompting strategy on every paper pair and save the model's JSON output.

Usage (from the repository root, with the venv active):
    python src/run.py                      # all strategies, all pairs
    python src/run.py --strategies zero_shot --pairs pair1
    python src/run.py --dry-run            # print the prompts only, no API call

Outputs are written to outputs/<strategy>/<pair_id>.json
"""
import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

from prompts import CONFLICT_TYPES, STRATEGIES, build_messages

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "pairs.json"
OUT = ROOT / "outputs"

DEFAULT_MODEL = "openai/gpt-oss-120b"  # same Groq model as in Exercise 4
REQUIRED_KEYS = ("conflicting_claim", "conflict_type", "explanation")


def parse_json(text: str) -> dict:
    """Parse the model answer; tolerate code fences or text around the JSON object."""
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.S)
        if not match:
            raise
        return json.loads(match.group(0))


def call_model(client, model: str, messages: list, temperature: float) -> str:
    kwargs = dict(model=model, messages=messages, temperature=temperature, max_completion_tokens=4096)
    try:
        resp = client.chat.completions.create(response_format={"type": "json_object"}, **kwargs)
    except Exception as err:  # some models reject JSON mode: retry without it
        print(f"  JSON mode failed ({err.__class__.__name__}); retrying without it", file=sys.stderr)
        resp = client.chat.completions.create(**kwargs)
    return resp.choices[0].message.content or ""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--strategies", nargs="+", default=list(STRATEGIES), choices=list(STRATEGIES))
    parser.add_argument("--pairs", nargs="+", help="pair ids to run (default: all)")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--dry-run", action="store_true", help="print the prompts, do not call the API")
    args = parser.parse_args()

    pairs = json.loads(DATA.read_text(encoding="utf-8"))
    if args.pairs:
        pairs = [p for p in pairs if p["pair_id"] in args.pairs]

    client = None
    if not args.dry_run:
        try:
            from dotenv import load_dotenv
            load_dotenv(ROOT / ".env")
        except ImportError:
            pass
        if not os.environ.get("GROQ_API_KEY"):
            sys.exit("GROQ_API_KEY is not set. Put it in .env (see .env.example) or export it.")
        from groq import Groq
        client = Groq()

    for strategy in args.strategies:
        for pair in pairs:
            messages = build_messages(strategy, pair)
            print(f"[{strategy}] {pair['pair_id']}")
            if args.dry_run:
                for m in messages:
                    print(f"--- {m['role']} ---\n{m['content']}\n")
                continue

            raw = call_model(client, args.model, messages, args.temperature)
            try:
                answer = parse_json(raw)
            except json.JSONDecodeError:
                answer = {"error": "model did not return valid JSON"}
            missing = [k for k in REQUIRED_KEYS if k not in answer]
            if missing:
                print(f"  WARNING: missing keys {missing}", file=sys.stderr)
            if answer.get("conflict_type") not in CONFLICT_TYPES:
                print(f"  WARNING: unknown conflict_type {answer.get('conflict_type')!r}", file=sys.stderr)

            record = {
                "pair_id": pair["pair_id"],
                "strategy": strategy,
                "model": args.model,
                "temperature": args.temperature,
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
                "output": answer,
                "raw_response": raw,
            }
            path = OUT / strategy / f"{pair['pair_id']}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"  -> {path.relative_to(ROOT)}  conflict_type={answer.get('conflict_type')}")


if __name__ == "__main__":
    main()
