# Klares Deutsch

Ein quellenbasiertes Regelwerk für klare deutsche Sach- und Gebrauchstexte. Jede Regel beantwortet eine konkrete Frage. Die Markdown-Fassung enthält 40 Regeln. Das erzeugte [`rules.json`](rules.json) bietet dieselben Regeln zur maschinellen Auswertung.

## Sofort verwenden

**Ohne Programmcode.** Öffne den passenden Eintrag im Inhaltsverzeichnis. Kopiere bei der Kommasetzung etwa [zei-01](regeln/zei-01.md) und [zei-02](regeln/zei-02.md) zusammen mit dem zu prüfenden Satz in die KI. Für mehrere Abrufe dient `rules.json` als Nachschlagewerk.

**Mit Programmcode.** Lade das Repository lokal. Python 3.9 oder neuer genügt.

```sh
python3 build.py --id zei-01 --id zei-02 --variante de-CH --kompakt
python3 build.py --thema sprachvarianten --variante de-AT
python3 build.py --suche "im Park oder in den Park" --kompakt
```

Der Export enthält `schema_version`, `version` und das Objekt `rules` mit der Regel-ID als Schlüssel. Der Export v2 enthält zusätzlich Suchbegriffe aus den Markdown-Dateien. Die Freitextsuche ordnet Vorschläge nach passenden Wörtern und Wortgruppen. Nutze eine kurze Frage zur sprachlichen Schwierigkeit. Die Abrufparameter lassen sich kombinieren. Das Profil `de` ruft überregionale Regeln ab. `de-DE`, `de-AT` und `de-CH` schließen die überregionalen Regeln ein. Ein Abruf ohne Profil berücksichtigt alle. `--kompakt` liefert nur Status, Geltung, Entscheidung und Grenzfall. Für Beispiele und Quellen verwende den vollständigen Abruf.

## Vorlage für KI-Aufträge

> Bearbeite den folgenden deutschen Sachtext im Modus Schreiben, Korrigieren oder Überarbeiten. Wende nur die auf Textsorte und Sprachprofil passenden Regeln an. Korrigiere belegte Fehler. Erhalte zulässige Varianten. Setze Stilempfehlungen im Korrekturmodus als Vorschläge um. Halte Bedeutung, Akteure, Zahlen, Fristen, Bedingungen, Zusagen und Unsicherheit fest. Bewahre Zitate und Eigennamen. Frage gezielt nach, wenn eine Korrektur eine unbelegte Lesart voraussetzen würde. Nenne bei begründungsbedürftigen Änderungen die Regel-ID.

Eine Regel mit **Pflicht** gilt im beschriebenen Fall. **Variante** bezeichnet mehrere belegte Formen. **Empfehlung** hängt von Zielgruppe, Textsorte und Zweck ab. Beim Schreiben wende Empfehlungen auf belegte Eingaben an. Beim Überarbeiten prüfe die Wirkung im Absatz und bewahre die Aussage. Das Profil bleibt beim Lektorat erhalten, wenn es feststeht.

### Stilprüfung in drei Schritten

1. **Schützen.** Halte fest, welche Aussagen, Zuschreibungen, Zahlen, Fristen, Bedingungen, Zitate und Unsicherheiten erhalten bleiben müssen.
2. **Prüfen.** Markiere leere Formeln, unklare Belege oder eine Wiederholung, die das Lesen erschwert. Prüfe ihre Funktion im Absatz und in der Textsorte.
3. **Gegenlesen.** Vergleiche Ausgangstext und Fassung. Übernimm eine Änderung nur, wenn der Satz klarer wird und die geschützten Angaben erhalten bleiben. Eine Beleglücke bleibt erkennbar oder führt zu einer gezielten Rückfrage.

## Regeln

### Rechtschreibung

- [ort-01 · Substantive und substantivierte Infinitive großschreiben](regeln/ort-01.md)
- [ort-02 · Trennbare Verben passend zur Satzstellung schreiben](regeln/ort-02.md)
- [ort-03 · Zusammensetzungen mit Kürzeln oder Ziffern koppeln](regeln/ort-03.md)
- [ort-04 · Höfliche Anrede und vertrauliche Anrede richtig schreiben](regeln/ort-04.md)
- [ort-05 · Konjunktion „dass“ von Artikel und Pronomen „das“ unterscheiden](regeln/ort-05.md)
- [ort-06 · Anerkannte Varianten der Getrennt- und Zusammenschreibung erhalten](regeln/ort-06.md)

### Zeichensetzung

- [zei-01 · Nebensätze mit Komma abgrenzen](regeln/zei-01.md)
- [zei-02 · Einfache zu-Infinitive als Varianten behandeln](regeln/zei-02.md)
- [zei-03 · Gleichrangige Glieder in Aufzählungen trennen](regeln/zei-03.md)
- [zei-04 · Komma zwischen selbstständigen und- oder oder-Sätzen tolerieren](regeln/zei-04.md)
- [zei-05 · Eingeschobene Namenserläuterungen beidseitig abgrenzen](regeln/zei-05.md)
- [zei-06 · Nach dem Doppelpunkt nach der folgenden Einheit entscheiden](regeln/zei-06.md)
- [zei-07 · Freistehende Überschriften ohne Schlusspunkt schreiben](regeln/zei-07.md)
- [zei-08 · Bei direkter Rede Satzzeichen richtig zuordnen](regeln/zei-08.md)

### Grammatik und Satzbau

- [gra-01 · Verbzweitstellung im Hauptsatz](regeln/gra-01.md)
- [gra-02 · Finites Verb im eingeleiteten Nebensatz ans Ende setzen](regeln/gra-02.md)
- [gra-03 · Subjekt und finites Verb im Numerus abstimmen](regeln/gra-03.md)
- [gra-04 · Kasus bei „helfen“ und im Relativsatz bestimmen](regeln/gra-04.md)
- [gra-05 · In indirekter Rede die Zuschreibung erhalten](regeln/gra-05.md)
- [gra-06 · Bei Wechselpräpositionen Ort und Ziel unterscheiden](regeln/gra-06.md)
- [gra-07 · Adjektivendungen am Artikel und Kasus ausrichten](regeln/gra-07.md)

### Wortwahl und Stil

- [sti-01 · Den Handelnden nennen, wenn er wichtig ist](regeln/sti-01.md)
- [sti-02 · Eine Handlung mit einem Verb ausdrücken](regeln/sti-02.md)
- [sti-03 · Fachbegriffe am Bedarf der Zielgruppe erklären](regeln/sti-03.md)
- [sti-04 · Lange Sätze an sinnvollen Stellen teilen](regeln/sti-04.md)
- [sti-05 · Abkürzungen beim ersten relevanten Auftreten auflösen](regeln/sti-05.md)
- [sti-06 · Modalität, Menge und Bedingungen erhalten](regeln/sti-06.md)
- [sti-07 · Leerformeln durch belegte Information ersetzen](regeln/sti-07.md)
- [sti-08 · Stilmuster erst im Zusammenhang beurteilen](regeln/sti-08.md)

### Textzusammenhang

- [tex-01 · Grund, Folge, Bedingung und Gegensatz erkennbar verbinden](regeln/tex-01.md)
- [tex-02 · Mehrdeutige Bezüge mit einem Namen oder Begriff klären](regeln/tex-02.md)
- [tex-03 · Bekanntes mit neuer Information verbinden](regeln/tex-03.md)
- [tex-04 · Absätze nach Aufgabe oder Frage gliedern](regeln/tex-04.md)

### Argumentation

- [arg-01 · Behauptung, Begründung und Beleg erkennbar machen](regeln/arg-01.md)
- [arg-02 · Befund und Schlussfolgerung mit ihrer Reichweite formulieren](regeln/arg-02.md)
- [arg-03 · Eine Einschränkung dort nennen, wo sie den Schluss verändert](regeln/arg-03.md)
- [arg-04 · Vage Berufungen auf Quellen klären](regeln/arg-04.md)

### Regionale Varianten

- [var-01 · Schweizer ss-Schreibung erhalten](regeln/var-01.md)
- [var-02 · „Jänner“ als Standardvariante im österreichischen Kontext erhalten](regeln/var-02.md)
- [var-03 · Regionale Perfektformen von stehen, sitzen und liegen erhalten](regeln/var-03.md)

## Bauen und prüfen

```sh
python3 build.py
python3 build.py --check
python3 -m unittest discover -s tests -v
```

Der Build erzeugt `rules.json` deterministisch. Das [JSON-Schema](rules.schema.json) dokumentiert die Schnittstelle. Für Belege, Beispiele und Abnahme siehe [Quellen](QUELLEN.md), [Beispielsammlung](BEISPIELE.md) und [Prüfbericht](PRUEFBERICHT.md). Beiträge folgen [CONTRIBUTING.md](CONTRIBUTING.md). Die Nutzungsrechte stehen in [LICENSE](LICENSE).

## ForwardHaus

**Strategie und Aktivierung für Unternehmen im Aufbruch**

Unternehmen im Aufbruch klären mit uns, wohin sie wachsen, und bringen es in den Alltag.

### Von der Richtung bis zum Arbeitsplatz.

1. **Richtung klären.** Für die Geschäftsführung: Wohin soll das Unternehmen wachsen?<br>
   Ziel am Ende: Ein beschlossener Plan: Ziele, wenige Kennzahlen und was bewusst nicht gemacht wird.
2. **In den Alltag bringen.** Für Führungskräfte: Wer entscheidet, und wer macht was?<br>
   Ziel am Ende: Klare Zuständigkeiten, an einem echten Fall ausprobiert.
3. **Wirkung messen.** Für die Organisation: Kommt es bei den Menschen an?<br>
   Ziel am Ende: Eine Messung vorher und nachher. Danach entscheiden Sie: weitermachen, ändern oder stoppen.

- [Forward Radar](https://radar.forwardhaus.de/): Die Selbsteinschätzung für Ihr Vorhaben.
- [Morgenfähig](https://morgenfaehig.forwardhaus.de): Jeden Sonntag eine klare Reflexion zu Führung, Organisationen und Fähigkeiten der Zukunft.
- [forwardhaus.de](https://forwardhaus.de/)
