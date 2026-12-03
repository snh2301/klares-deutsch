"""Reproduzierbare Eingaben und Auswertung für einen Modellvergleich."""

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build import ROOT, query, search


ACTIONS = {"korrigieren", "beibehalten", "vorschlagen", "rückfragen"}
TASKS = {
    "korrigieren": "Korrigiere objektive Fehler mit minimalem Eingriff.",
    "brief_korrigieren": "Korrigiere objektive Fehler im persönlichen Brief.",
    "überarbeiten": "Verbessere Klarheit, wenn eine klarere Fassung möglich ist.",
}
BASE = (
    "Bearbeite den folgenden deutschen Text. Erhalte Bedeutung, Fakten, Fristen, "
    "Bedingungen und zulässige Sprachvarianten. Antworte mit genau einem JSON-Objekt "
    "mit action und text. action ist korrigieren, beibehalten, vorschlagen oder "
    "rückfragen. Bei Rückfragen bleibt text der Originaltext, die Frage steht zusätzlich "
    "im Feld question. Bei beibehalten gib den Originaltext zurück."
)


def load_data():
    cases = json.loads((ROOT / "tests" / "faelle.json").read_text(encoding="utf-8"))
    export = json.loads((ROOT / "rules.json").read_text(encoding="utf-8"))
    return cases, export


def make_prompts(cases, export, condition):
    for case in cases:
        prompt = "\n".join((BASE, TASKS[case["task"]],
                            f"Sprachprofil: {case['locale']}", f"Text: {case['input']}"))
        if condition == "mit":
            rules = query(export, case["rules"], locale=case["locale"], compact=True)
        if condition == "suche":
            rules = search(export, case["input"], locale=case["locale"], compact=True)
        if condition in {"mit", "suche"}:
            prompt += "\nRelevante Regeln: " + json.dumps(
                rules, ensure_ascii=False, separators=(",", ":"), sort_keys=True
            )
        yield {"id": case["id"], "prompt": prompt}


def score(cases, replies):
    if set(replies) != {case["id"] for case in cases}:
        raise ValueError("Antwort-IDs müssen genau den Testfällen entsprechen")
    counts = dict(korrekturen=0, fehlkorrekturen=0, richtige_entscheidungen=0,
                  unnoetige_eingriffe=0, offenes_gegenlesen=0, bedeutung_bewertet=0, bestaetigte_bedeutungsaenderungen=0)
    token_counts = []
    outcomes = {}
    for case in cases:
        reply = replies[case["id"]]
        action = reply["action"]
        text = reply["text"]
        if action not in ACTIONS or not isinstance(text, str):
            raise ValueError(f"{case['id']}: ungültige Antwort")
        same = text == case["input"]
        exact = text in case["accepted"]
        open_review = (
            (action == case["expected"] and action in {"korrigieren", "vorschlagen"} and not same and not exact)
            or (not same and not exact and case["task"] == "überarbeiten")
            or any(term.casefold() not in text.casefold() for term in case["must_keep"])
        )
        correct = action == case["expected"] and (
            (action == "beibehalten" and same)
            or (action == "rückfragen" and same and bool(reply.get("question", "").strip()))
            or (action in {"korrigieren", "vorschlagen"} and exact)
        )
        counts["korrekturen"] += int(correct and action == "korrigieren")
        counts["richtige_entscheidungen"] += int(correct)
        counts["fehlkorrekturen"] += int(case["id"].startswith("v") and (not same or action == "korrigieren"))
        counts["unnoetige_eingriffe"] += int(case["expected"] == "beibehalten" and (not same or action == "korrigieren"))
        meaning = reply.get("bedeutung_geaendert")
        if meaning is not None and not isinstance(meaning, bool):
            raise ValueError(f"{case['id']}: Bedeutungseinstufung muss boolesch sein")
        counts["bedeutung_bewertet"] += int(meaning is not None)
        counts["bestaetigte_bedeutungsaenderungen"] += int(meaning is True)
        tokens = reply.get("input_tokens")
        if tokens is not None:
            if type(tokens) is not int or tokens < 1:
                raise ValueError(f"{case['id']}: input_tokens muss eine positive Ganzzahl sein")
            token_counts.append(tokens)
        pending = open_review and meaning is None
        counts["offenes_gegenlesen"] += int(pending)
        outcomes[case["id"]] = dict(richtig=correct, text_geaendert=not same,
                                    bedeutung_geaendert=meaning,
                                    gegenlesen_offen=pending)
    return dict(counts, n=len(cases), faelle=outcomes,
                input_tokens=sum(token_counts) if len(token_counts) == len(cases) else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("befehl", choices=("prompts", "auswerten"))
    parser.add_argument("wert", help="ohne, mit oder suche für prompts, Ergebnisdatei für auswerten")
    args = parser.parse_args()
    cases, export = load_data()
    if args.befehl == "prompts":
        if args.wert not in {"ohne", "mit", "suche"}:
            parser.error("prompts erwartet ohne, mit oder suche")
        for record in make_prompts(cases, export, args.wert):
            print(json.dumps(record, ensure_ascii=False))
        return
    replies = json.loads(Path(args.wert).read_text(encoding="utf-8"))
    print(json.dumps(score(cases, replies), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
