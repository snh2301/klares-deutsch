# Modellvergleich

```sh
python3 tests/benchmark.py prompts ohne > prompts-ohne.jsonl
python3 tests/benchmark.py prompts mit > prompts-mit.jsonl
python3 tests/benchmark.py prompts suche > prompts-suche.jsonl
python3 tests/benchmark.py auswerten antworten-ohne.json
python3 tests/benchmark.py auswerten antworten-mit.json
python3 tests/benchmark.py auswerten antworten-suche.json
```

Sende jede Eingabe einzeln ohne Verlauf an dasselbe Modell. Halte Modellkennung, Einstellungen und Datum fest. Nutze dieselben Einstellungen in beiden Bedingungen. Im Arm `mit` werden die Regel-IDs vorgegeben. Im Arm `suche` wählt die Freitextsuche ihre Kandidaten allein aus dem Satz und dem Sprachprofil. Der erste Vergleich zeigt den Einfluss gezielt ausgewählter Regeln. Der zweite zeigt, wie die automatische Vorauswahl die Antwort beeinflusst. Die getrennte Datei `suchfaelle.json` enthält natürliche Fragen und Gegenproben für die Suche. Die erzeugten Eingaben enthalten weder die erwartete Entscheidung noch die Testlösung.

Speichere Antworten als JSON-Objekt mit Fall-ID als Schlüssel, zum Beispiel `{"v01":{"action":"beibehalten","text":"Die Kinder haben versucht einzuschlafen."}}`. Gib bei Rückfragen `question` an. Ein unabhängiger Prüfer kann Bedeutungsänderungen mit `bedeutung_geaendert: true` oder `false` pro Fall kennzeichnen. `input_tokens` enthält den vom Modellanbieter gemeldeten Eingabewert pro Fall. Fehlen Werte, bleibt die Summe offen.

Die Auswertung prüft exakte Referenzen, Änderungen an geschützten Varianten und einige Schlüsselmerkmale. Korrekte Paraphrasen außerhalb der Referenzliste und Bedeutungsverschiebungen brauchen fachliches Gegenlesen. Die Auswertung weist offene Fälle separat aus.
