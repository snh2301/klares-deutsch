# Prüfbericht v0.2.0

| Prüfung | Beobachtung |
| --- | --- |
| Regelfassung | 40 Regeln mit Fundstellen und Suchbegriffen. Der JSON-Export wurde aus den Markdown-Dateien neu abgeleitet. IDs, Verweise, Geltungsprofile und Zuordnung der Testfälle wurden geprüft. |
| Sprachfälle | 52 redaktionell bewertete Fälle für 40 Regeln. Sie decken bestimmte Korrekturen, gültige Varianten, gezielte Stilvorschläge und Rückfragen ab. |
| Suche mit gezielten Nutzerfragen | 16/16 erwartete Treffer auf Rang 1. 2 Gegenproben lieferten keinen Treffer. Die Prüfung umfasst redaktionell ausgewählte Fragen. |
| Suche direkt im Satz | Bei 4/52 Sprachfällen erschien mindestens eine zugeordnete Regel unter den ersten drei Treffern. Die Wortsuche eignet sich in dieser Fassung vor allem für kurze Beschreibungen einer sprachlichen Frage. |
| Python | Der Build und die 11 bisherigen Tests bestanden für den Zwischenstand mit den fünf zusätzlichen Regeln und Freitextsuche. Die vollständige Endfassung wurde zusätzlich mit einer unabhängigen Umsetzung der Suchlogik geprüft. Ein Python-Lauf der Endfassung steht aus. |
| Modellantworten und fachliches Gegenlesen | Der dreiarmige Vergleich ist vorbereitet. Reale Modellantworten, Tokenbedarf und unabhängiges fachliches Gegenlesen stehen aus. |

Rang 1 beschreibt die Auswahl einer Regel. Die Auswirkung auf Textqualität kann erst im Modellvergleich beurteilt werden. Der Ablauf steht unter [tests/README.md](tests/README.md).
