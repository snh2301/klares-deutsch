"""Markdown-Regeln bauen, prüfen und abrufen. Python 3.9 oder neuer."""

import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HEADINGS = dict(zip(("Geltung", "Entscheidung", "Beispiel", "Grenzfall", "Quellen"),
                    ("scope", "decision", "example", "boundary", "sources")))
TOPICS = dict(zip(("ort", "zei", "gra", "sti", "tex", "arg", "var"),
                  ("rechtschreibung", "zeichensetzung", "grammatik", "stil",
                   "textzusammenhang", "argumentation", "sprachvarianten")))
LOCALES = ("de", "de-DE", "de-AT", "de-CH")
CONTEXT_FIELDS = ("status", "scope", "decision", "boundary")
STOP_WORDS = set("am an auf bei das dem den der des die ein eine einer einem einen er es "
                 "für ich im in ist mit nach oder sich sie sind und von vor wann was "
                 "welche welcher wenn wie wird wo wohin zu zum zur".split())


def read_rule(path, root):
    header, *parts = re.split(r"^## (.+)\n", path.read_text(encoding="utf-8"), flags=re.M)
    labels = r"# ([^\n]+)\n\n- ID: ([^\n]+)\n- Thema: ([^\n]+)\n- Status: ([^\n]+)\n- Varianten: ([^\n]+)\n- Suchbegriffe: ([^\n]+)"
    meta = re.fullmatch(labels, header.strip())
    if not meta or parts[::2] != list(HEADINGS):
        raise ValueError(f"{path.name}: Regelkopf oder Abschnitte weichen von der Vorlage ab")
    title, rule_id, topic, status, locales, keywords = meta.groups()
    if path.stem != rule_id or TOPICS.get(rule_id.split("-")[0]) != topic:
        raise ValueError(f"{path.name}: Dateiname, ID und Thema passen nicht zusammen")
    body = dict(zip(HEADINGS.values(), (part.strip() for part in parts[1::2])))
    if not all(body.values()):
        raise ValueError(f"{path.name}: leerer Regelabschnitt")
    sources = []
    for line in body["sources"].splitlines():
        source = re.fullmatch(r"- \[([^\]]+)\]\((https://[^\s)]+)\)", line)
        if not source:
            raise ValueError(f"{path.name}: ungültiger Quellenlink")
        sources.append({"reference": source[1], "url": source[2]})
    body["sources"] = sources
    return rule_id, {
        "title": title, "topic": topic, "status": status,
        "locales": [locale.strip() for locale in locales.split(",")],
        "keywords": [keyword.strip() for keyword in keywords.split(",")],
        "path": path.relative_to(root).as_posix(), **body,
    }


def validate(value, schema, document, location="$"):
    """Prüft die im mitgelieferten JSON-Schema verwendeten Schlüsselwörter."""
    def require(condition, message):
        if not condition:
            raise ValueError(f"{location}: {message}")

    if "$ref" in schema:
        validate(value, document["$defs"][schema["$ref"].split("/")[-1]], document, location)
    types = {"object": dict, "array": list, "string": str}
    if "type" in schema:
        require(isinstance(value, types[schema["type"]]), f"Typ {schema['type']} erwartet")
    require("const" not in schema or value == schema["const"], "fester Wert erwartet")
    require("enum" not in schema or value in schema["enum"], "unbekannter Wert")
    if isinstance(value, str):
        require(len(value) >= schema.get("minLength", 0), "leerer Wert")
        if "pattern" in schema:
            require(re.search(schema["pattern"], value), "Format verletzt")
    if isinstance(value, list):
        require(len(value) >= schema.get("minItems", 0), "zu wenige Einträge")
        if schema.get("uniqueItems"):
            require(len({json.dumps(x, sort_keys=True) for x in value}) == len(value), "doppelte Einträge")
        if "items" in schema:
            for index, item in enumerate(value):
                validate(item, schema["items"], document, f"{location}[{index}]")
    if isinstance(value, dict):
        require(len(value) >= schema.get("minProperties", 0), "zu wenige Felder")
        missing = set(schema.get("required", [])) - value.keys()
        require(not missing, f"fehlende Felder {', '.join(sorted(missing))}")
        for key, item in value.items():
            field = f"{location}.{key}"
            if "propertyNames" in schema:
                validate(key, schema["propertyNames"], document, field)
            child = schema.get("properties", {}).get(key, schema.get("additionalProperties", True))
            require(child is not False, f"unerwartetes Feld {key}")
            if isinstance(child, dict):
                validate(item, child, document, field)


def build(root=ROOT):
    schema = json.loads((root / "rules.schema.json").read_text(encoding="utf-8"))
    rules = {}
    for path in sorted((root / "regeln").glob("*.md")):
        rule_id, rule = read_rule(path, root)
        if rule_id in rules:
            raise ValueError(f"{rule_id}: doppelte Regel-ID")
        if "de" in rule["locales"] and rule["locales"] != ["de"]:
            raise ValueError(f"{rule_id}: de gilt für alle Profile")
        rules[rule_id] = rule
    reference = r"\x60((?:%s)-\d{2})\x60" % "|".join(TOPICS)
    for rule_id, rule in rules.items():
        for key in ("scope", "decision", "example", "boundary"):
            for target in re.findall(reference, rule[key]):
                if target not in rules or target == rule_id:
                    raise ValueError(f"{rule_id}: ungültiger Regelverweis {target}")
    export = {"schema_version": "2",
              "version": (root / "VERSION").read_text(encoding="utf-8").strip(),
              "rules": rules}
    validate(export, schema, schema)
    return export


def project(rule, compact):
    return {field: rule[field] for field in CONTEXT_FIELDS} if compact else rule


def query(export, ids=(), topic=None, locale=None, compact=False):
    """Filter verknüpfen. Allgemeine Regeln gelten in jedem Profil."""
    rules = export["rules"]
    missing = set(ids) - rules.keys()
    if missing:
        raise ValueError(f"Unbekannte Regel-ID: {', '.join(sorted(missing))}")
    selected = {}
    for rule_id, rule in rules.items():
        if ids and rule_id not in ids:
            continue
        if topic and rule["topic"] != topic:
            continue
        if locale and "de" not in rule["locales"] and locale not in rule["locales"]:
            continue
        selected[rule_id] = project(rule, compact)
    return selected


def search_tokens(text):
    words = re.findall(r"[^\W\d_]+", text.casefold())
    return [word for word in words if len(word) > 2 and word not in STOP_WORDS]


def search(export, phrase, topic=None, locale=None, limit=3, compact=False):
    """Ordnet Regelvorschläge nach Wortübereinstimmung. Entscheidet keine Fehlerfälle."""
    if limit < 1:
        raise ValueError("Das Trefferlimit muss positiv sein")
    wanted = set(search_tokens(phrase))
    ranked = []
    for rule_id, rule in query(export, topic=topic, locale=locale).items():
        title = set(search_tokens(rule["title"]))
        terms = [set(search_tokens(keyword)) for keyword in rule["keywords"]]
        indexed = set().union(*terms)
        score = 4 * len(wanted & indexed) + 2 * len(wanted & title)
        score += max((3 * len(term) for term in terms if len(term) > 1 and term <= wanted), default=0)
        if phrase.strip().casefold() == rule_id:
            score += 100
        if score:
            ranked.append((-score, rule_id))
    return {rule_id: project(export["rules"][rule_id], compact)
            for _, rule_id in sorted(ranked)[:limit]}


def serialize(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Export gegen Markdown prüfen")
    parser.add_argument("--id", action="append", default=[], help="Regel-ID, wiederholbar")
    parser.add_argument("--thema", choices=TOPICS.values())
    parser.add_argument("--variante", choices=LOCALES)
    parser.add_argument("--kompakt", action="store_true", help="Nur Entscheidungsfelder ausgeben")
    parser.add_argument("--suche", help="Frage oder Stichwörter ohne bekannte Regel-ID")
    parser.add_argument("--limit", type=int, default=3, help="Trefferlimit bei Freitextsuche")
    args = parser.parse_args()
    if args.id and args.suche is not None:
        parser.error("--id und --suche sind getrennte Abrufarten")
    searching = args.id or args.thema or args.variante or args.kompakt or args.suche is not None
    if args.check and searching:
        parser.error("--check und Abfrageargumente sind getrennte Modi")
    try:
        path = ROOT / "rules.json"
        if searching:
            export = json.loads(path.read_text(encoding="utf-8"))
            if args.suche is None:
                selected = query(export, args.id, args.thema, args.variante, args.kompakt)
            else:
                selected = search(export, args.suche, args.thema, args.variante, args.limit, args.kompakt)
            if args.kompakt:
                print(json.dumps(selected, ensure_ascii=False, separators=(",", ":")))
            else:
                print(serialize(selected), end="")
            return
        expected = serialize(build()).encode("utf-8")
        if args.check:
            if not path.exists() or path.read_bytes() != expected:
                raise ValueError("rules.json entspricht dem Markdown nicht. Führe python3 build.py aus.")
        else:
            path.write_bytes(expected)
        print("Regelexport geprüft.")
    except (OSError, ValueError, KeyError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
