# Mitwirken

1. Beschreibe den konkreten Zweifelsfall und verlinke die Primärquelle mit Abschnitt, Paragraf oder Seite.
2. Prüfe, ob eine vorhandene Regel genügt. Ergänze einen Grenzfall, der einen falschen Eingriff sichtbar macht.
3. Übernimm das Format einer vorhandenen Markdown-Regel und ergänze Suchbegriffe, die auch in einer natürlichen Frage vorkommen. Verwende eine neue ID nur für eine eigenständige Entscheidung. Bestehende IDs bleiben stabil.
4. Verwende eigene Beispielsätze oder dokumentiere die Nutzungsrechte und Herkunft von Fremdbeispielen.
5. Baue den Export neu und führe die Tests aus. Bei einer geänderten Regelentscheidung prüfe betroffene Referenzfälle mit.

```sh
python3 build.py
python3 build.py --check
python3 -m unittest discover -s tests -v
```

Neue Regeln brauchen einen belegten Geltungsbereich, eine begründete Einstufung und ein fachliches Gegenlesen vor der geprüften Freigabe.
