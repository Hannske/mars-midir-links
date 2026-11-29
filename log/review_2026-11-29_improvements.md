# Überarbeitung: „Mid-infrared versus 1.55 µm laser links from the Martian surface"

Kontext für den Agenten: PHYS1002 Research Essay (HKUST). Paper ist auf Englisch und bleibt auf Englisch. Bewertungsraster siehe `PHYS1002_Research_Essay_Guidelines.pdf`. Ergebnisse, Zahlen und Code nur ändern, wenn unten ausdrücklich verlangt.

## Allgemein

- **Seitenlimit: maximal 10 Seiten, Ziel 9 Seiten**, gezählt ohne References (Text, Abbildungen, Tabellen; der neue Disclosure-Abschnitt zählt mit und bleibt kurz).
  - Ausgangslage: Der Text endet derzeit auf S. 10 nach etwa einem Drittel Spalte (≈ 9.3 Seiten). Die Ergänzungen aus dieser Datei kommen hinzu. Es muss also etwa 1 Seite gekürzt werden, um auf 9 zu kommen.
  - **Leichte Lesbarkeit hat Vorrang vor Kürze.** Das Ziel darf nicht durch längere, verschachtelte oder komplexere Sätze erreicht werden. Kurze, klare Sätze, ein Gedanke pro Satz, Fachbegriffe erklärt.
  - Nicht durch Layout-Tricks kürzen: keine kleinere Schrift, keine engeren Ränder oder Zeilenabstände, Abbildungen nicht bis zur Unlesbarkeit verkleinern. Stattdessen Wörter und Wiederholungen streichen.
  - Kürzungskandidaten:
    - Die ersten beiden Absätze der Introduction (auf die Hälfte, siehe dort).
    - Doppelung Section 7 / Section 8 „Limits“ (siehe dort).
    - Zahlen, die mehrfach wiederholt werden: Results → Discussion „Against the baseline“ / „When the mid-infrared is worth it“ → Conclusion. In der Discussion nur interpretieren, nicht dieselben Zahlen erneut aufzählen.
    - Fließtext, der nur Werte aus Table 3 nacherzählt.
    - Grün markierte Passagen im annotierten PDF: FSO-Definition / Erklärung von Gl. (1) in der Introduction, Hardware-Absatz (MLCD, DSOC, QCL…, Randnotiz „shorter“), Absatz „Three other routes compete…“ in Section 2. Hier gezielt straffen, aber die Literaturabdeckung erhalten (Bewertungskriterium Literaturreview).
  - Nicht kürzen: Inhalte, die das Bewertungsraster verlangt (Forschungsfrage, Literatur, eigener Beitrag, Methoden, Validierung, Unsicherheiten, Antwort und offene Fragen).
  - Nach dem Überarbeiten kompilieren und die Seitenzahl prüfen. In der Research Note (Teil B) die finale Länge angeben.

- Disclosure-Abschnitt am Ende des Papers ergänzen (vor den References), nach den Konventionen der Zieljournal-Vorgaben:
  - AI disclosure: welche KI-Tools/Modelle wofür genutzt wurden (Recherche, Code, Text), mit Verweis auf die Research Note.
  - Data availability: Herkunft der Eingangsdaten nennen (HITRAN2020, Mars Pathfinder ASI/MET aus dem PDS, Mars Climate Database / Montabone-Dust-Maps, Wolff-Brechungsindizes).
  - Code availability: Repository mit den Skripten verlinken.
- Code verlinken: Das Paper nennt `src/atmosphere.py`, `src/gas.py`, `src/run_link.py`, `tests/test_physics.py` usw., gibt aber keinen Link an. Die Guidelines verlangen „Include or link the supporting calculations, … data, or code“.
  - Repository-Link (z. B. GitHub, Zenodo) in Section 5 (Methods, erster Absatz) und im Code-Availability-Statement nennen.
  - Platzhalter `[REPO-LINK]` einsetzen, falls noch kein Link existiert, und im Text markieren, damit er vor der Abgabe ersetzt wird.
- **Expliziter Beitrag am Ende der Introduction.** Originalität zählt 5 von 25 Punkten. Bisher steht der Beitrag nur indirekt am Ende von Section 2 („no study has computed this comparison“). Vor dem Gliederungsabsatz („Section 2 reviews…“) 2–3 kurze Sätze ergänzen, z. B. „This paper adds: (i) a line-by-line gas calculation in the 4–5 µm band under Martian conditions, (ii) a grain-size-resolved Mie comparison of dust extinction at both wavelengths, which shows that the advantage reverses above r*, and (iii) a nine-year climatology of link closure at Gale crater.“
- **Abbildungen näher an den Text.** Fig. 2–4 werden in Section 6 (S. 6) eingeführt, stehen aber erst auf S. 8. Die Floats so platzieren, dass jede Abbildung möglichst auf der Seite ihrer ersten Erwähnung oder der folgenden steht. Die große Lücke in der rechten Spalte auf S. 9 (zwischen „…though none has been built for Mars.“ und „Limits.“) beseitigen.

## Abstract

- Begriff „link closes“ beim ersten Auftreten definieren: „…rises from 1.5 to 4.9 dB, so the link closes (margin ≥ 3 dB).“

## 1 Introduction

- Die ersten beiden Absätze kürzen. Gemeint sind „A rover on Mars is limited less by…“ bis „…with comparable mass and power [2].“ Sie stellen nur das Problem dar.
  - Auf etwa die Hälfte kürzen: derzeit ca. 180 Wörter, Ziel ca. 90 Wörter.
  - Behalten:
    - Der Engpass ist die Funkstrecke Oberfläche → Orbit, nicht die Instrumente: Curiosity schafft max. 2 Mbit/s, nur über MRO, ca. 8 min Sichtkontakt pro Sol, 100–250 Mbit pro Überflug [1].
    - Funk ist durch Strahlbreite und Frequenzzuteilung begrenzt. Ein Laser divergiert weniger und erreicht 10–100× höhere Datenraten bei kleineren, leichteren, sparsameren Terminals [2].
  - Streichen: die Doppelung „nearly two orders of magnitude more data than today's UHF relays“ (sagt dasselbe wie 10–100×). Die Angabe „tens of terahertz of bandwidth“ darf ebenfalls weg.
  - Weiterhin kurze, leicht verständliche Sätze, Zitate [1] und [2] beibehalten.
- Table 1 (Datenraten Curiosity) direkt in diesen gekürzten Abschnitt verschieben, gleich nach dem Absatz zum Engpass, damit der Zusammenhang sofort klar ist.
  - Im LaTeX-Quelltext die Tabelle direkt hinter diesen Absatz setzen, einspaltig (`table`, nicht `table*`), Platzierung z. B. `[!ht]`.
  - Im Text bleibt der Verweis „(… Table 1)“ erhalten.
- **Agent bitte prüfen** (gleiches Thema wie 3.4): „For a 1.5 µm grain, the size parameter x = 2πr/λ is about 6 at 1.55 µm, close to where the extinction efficiency peaks“. Laut Mie-Rechnung liegt das erste Maximum bei x ≈ 4.4, x ≈ 6 liegt also knapp dahinter (Q_ext ≈ 2.9 statt ≈ 4.3 im Maximum). Falls bestätigt, z. B. umformulieren zu „in the range of strong extinction just beyond the first maximum“.

- Im Absatz zu Fernández Rodríguez et al. [5] („leaves a margin of 1.8 dB, below their 3 dB threshold“) kurz erklären, was Marge und Schwelle sind: Marge = empfangene minus benötigte Leistung in dB; der Link „closes“, wenn die Marge ≥ 3 dB ist. Ein Halbsatz reicht, die ausführliche Definition bleibt in Section 5.

## 2 Literature review

- **Agent bitte prüfen: Faktor 1.1 vs. Ångström-Exponent.** Im Text steht, [5] konvertieren „with an Ångström exponent of −0.082 … so that τ₁.₅₅ = 1.1 τ₀.₆₇“. Nachgerechnet: (1.55/0.67)^0.082 = 1.07, nicht 1.1. Auf 1.1 käme man z. B. mit 0.44 µm als Bezugswellenlänge.
  - In [5] nachsehen, welcher Exponent, welche Bezugswellenlänge und welcher Faktor dort tatsächlich stehen.
  - Konsistent korrigieren an allen Stellen: Section 2 (dieser Satz), Fußnote a von Table 2 (Ableitung τ₀.₆₇ = 1.51), Section 7 („agrees with their Ångström factor of 1.1 to within 4 %“ — mit 1.07 wären es ca. 7 %), Section 8 („single Ångström factor of 1.1“).
  - Falls sich τ₀.₆₇ für Szenario B ändert, Table 3, Fig. 2, Fig. 4 und alle abhängigen Zahlen mit dem Code neu erzeugen. Nicht von Hand anpassen.

## 3 Theory

- 3.1: **Agent bitte prüfen.** Der Satz „the larger beam footprint at longer wavelengths is exactly compensated by the smaller diffraction loss of the receiving aperture“ ist physikalisch missverständlich.
  - Wenn θ durch die Ausrichtgenauigkeit festliegt, ist der Lichtfleck am Orbiter (≈ θR) bei beiden Wellenlängen gleich groß. Das λ in G_r und L_fs ist nur eine Konvention der Buchhaltung und kürzt sich deshalb heraus.
  - Falls bestätigt: Satz entsprechend umformulieren, z. B. „With θ fixed by pointing, the beam footprint at the orbiter is the same at both wavelengths, so the receiver collects the same fraction of the power; the λ in G_r and L_fs cancels.“
  - Optional prüfen und ergänzen, um die Annahme zu stützen: Für θ = 380 µrad (volle Divergenz) reicht bei 4,6 µm ein Gauß-Strahl von ca. 1,5 cm Durchmesser (θ ≈ 4λ/(πD)), damit die Ausrichtung dominiert und nicht die Beugung. Zahl selbst nachrechnen, bevor sie in den Text kommt.
- 3.2: Definition der optischen Tiefe in Worten ergänzen, direkt bei Gl. (3).
  - Sinngemäß: „The optical depth τ measures how opaque the atmosphere is along the vertical: a beam crossing an optical depth τ keeps a fraction e^(−τ) of its power, so τ = 1 lets 37 % through, a loss of 4.3 dB.“
  - Kurz ergänzen, dass 1/sin ε den längeren schrägen Weg beschreibt (bei 30° doppelte Weglänge, also doppelter Verlust in dB).
- 3.4: **Agent bitte prüfen.** Die Faustregel „maxima where Δφ = (2p+1)π … first maximum near x ≈ π, or r ≈ λ/2: about 0.8 µm at 1.55 µm but about 2.3 µm at 4.6 µm“ scheint zu tief zu liegen.
  - Eigene Mie-Nachrechnung (miepython, Einzelkorn, m = 1.489 − 0.00272i bzw. 1.457 − 0.0114i): Das erste Maximum von Q_ext liegt bei x ≈ 4.4, also r ≈ 0.7 λ ≈ 1.1 µm bei 1.55 µm und ≈ 3.2 µm bei 4.6 µm.
  - Auch in der Anomalous-Diffraction-Näherung liegt das erste Maximum bei Δφ ≈ 4.1, nicht bei π.
  - Prüfen, ob Bohren & Huffman [29, Sect. 4.4] die Aussage „(2p+1)π“ tatsächlich so stützt.
  - Falls bestätigt: Faustregel und Zahlen korrigieren und den Folgesatz („grains of about 0.5–2 µm, which straddle the first maximum at 1.55 µm but lie below it at 4.6 µm“) auf Konsistenz prüfen. Die Ergebnisse (R, r*) sind nicht betroffen, da sie aus dem vollen Mie-Code stammen.
- 3.4, letzter Satz: **Widerspruch zu den eigenen Ergebnissen, korrigieren.**
  - Im Text steht: „The higher absorption of dust at 4.6 µm (Section 4) moves this crossover to smaller grains.“ Section 6 und Fig. 3 zeigen das Gegenteil: Mehr k gibt ein größeres r* (k × 0.5 → 2.60 µm, k × 2 → 2.67 µm bei v_eff = 0.3).
  - Eigene Nachrechnung bestätigt das: k × 0 / 0.5 / 1 / 2 → r* = 2.58 / 2.60 / 2.63 / 2.68 µm.
  - Physikalische Begründung: Absorption dämpft das Mie-Maximum bei 4.6 µm, das die großen Körner treffen. Dadurch verschiebt sich die Umkehr zu größeren Körnern.
  - Satz ändern zu z. B. „The higher absorption of dust at 4.6 µm damps the 4.6 µm maximum and so moves this crossover slightly to larger grains (Section 6).“ **Mit dem Code abgleichen.**

## 4 The Martian atmosphere

- „Dust sets most of the loss“ präzisieren:
  - Sagen, welcher Verlust gemeint ist: der atmosphärische Verlust L_a aus Gl. (3).
  - Kurz belegen: Im Gasfenster kostet das Gas nur 0.01–0.05 dB, der Staub schon bei klarem Himmel (Szenario A) 1.6–3 dB (Section 6, Table 3).
  - Klarstellen, dass die genannten optischen Tiefen sichtbare Werte (τ₀.₆₇) sind, und auf die Definition verweisen: „optical depth (Section 3.2)“.
- **Agent bitte prüfen:** „Under normal conditions the dust optical depth is a few tenths, and it reaches about 1 in dust storms or thick clouds [5]“ widerspricht dem Rest des Absatzes und der Tabelle 2. Im selben Absatz steht τ = 8.5 im Sturm 2018, und schon die normale staubige Jahreszeit (Szenario B) hat τ₀.₆₇ = 1.51.
  - In [5] nachsehen, was dort genau steht (evtl. regionale Stürme oder ein anderer Bezug).
  - Satz entsprechend korrigieren, z. B. „reaches about 1 in regional storms and up to 8.5 in a global storm [6]“, falls die Quelle das stützt.
- Brechungsindex / „Dust thus absorbs about four times more strongly at 4.6 µm“:
  - **Agent bitte prüfen:** „four times“ bezieht sich auf k (0.0114/0.00272 ≈ 4.2). Der Absorptionskoeffizient im Material, 4πk/λ, ist bei 4.6 µm aber nur ca. 1.4× größer als bei 1.55 µm. Die Formulierung übertreibt also. Umformulieren, z. B. „the absorption index k is about four times larger at 4.6 µm (the absorption per unit path, 4πk/λ, about 1.4 times)“.
  - Direkt danach einordnen, warum das wenig ausmacht: Für den Link zählt die Extinktion, also Absorption plus Streuung. Eigene Nachrechnung (miepython, r_eff = 1.5 µm, v_eff = 0.3): Absorption macht bei 4.6 µm nur ca. 6 % der Extinktion aus (Single-Scattering-Albedo ≈ 0.94), und eine Verdopplung von k ändert ⟨Q_ext⟩ um < 1 %. Diese Zahlen mit dem Code des Papers (`src/dust.py`) nachrechnen, bevor sie in den Text kommen.
  - Auf das bestehende Ergebnis verweisen: Halbieren oder Verdoppeln von k verschiebt r* nur um < 0.08 µm (Section 6, Fig. 3). Die eigentliche Unsicherheit ist, dass k bei 4–5 µm schlecht gemessen ist (Section 2), nicht sein Betrag.
- Table 2 im Text erklären. Derzeit steht nur „Table 2 lists the scenarios built from these observations.“ Ergänzen (kurz, 3–5 Sätze, leicht verständlich):
  - Zweck: Die fünf Szenarien sind die Eingaben für das Linkbudget in Table 3 und reichen vom klaren Himmel bis zum Sturm-Höhepunkt.
  - A = Bestfall vor dem Sturm; B = staubige Jahreszeit, identisch mit dem „warm“-Fall von [5], damit der Vergleich mit [5] vom selben Staub startet; C = Beginn des Sturms 2018.
  - D und E: gleiche Staubmenge (τ₀.₆₇ = 8.5), aber unterschiedliche Korngrößen, weil Boden- (Curiosity [6]) und Orbitmessungen (ACS [25]) beim selben Sturm verschiedene Größen liefern. Beide Fälle klammern die Unsicherheit am Sturm-Höhepunkt ein (vgl. Section 8, „The unresolved issue“).
  - „sol 2081“ erklären: Curiosity-Missionstag 2081, ca. 14. Juni 2018 (aus Landedatum und Sol-Länge abgeschätzt; Datum bzw. L_s mit [6] abgleichen).
  - Fußnote a in Worten erklären (Fußnote oder Fließtext): [5] gibt keinen τ-Wert an, sondern 7.2 dB bei 1.55 µm. Daraus folgt τ₁.₅₅ = 7.2/4.343 ≈ 1.66 und mit dem Faktor 1.1 aus [5] τ₀.₆₇ = 1.51. Den Skriptnamen `src/run_link.py` aus der Fußnote nehmen oder in den Code-Hinweis verschieben.
  - Optional in der Tabellenüberschrift die Spalten kurz erklären: r_eff = mittlere Korngröße, v_eff = Breite der Größenverteilung.

## 5 Methods

- Gas: **Fehlende Referenz für TIPS-2021.** [26] ist nur das HAPI-Paper. Vermutlich Gamache et al. (2021), „Total internal partition sums for the HITRAN2020 database“, JQSRT 271, 107713. **Agent bitte prüfen** (Existenz, bibliografische Angaben) und als neue Referenz einfügen.
- Gas: **Quelle für den Faktor 1.7** (H₂O-Linien mit 1.7 × Luftverbreiterung, weil HITRAN keine CO₂-Verbreiterung für H₂O hat) fehlt. **Agent bitte eine belastbare Quelle suchen und zitieren.** Falls keine gefunden wird, den Wert als Annahme kennzeichnen und anmerken, dass Wasser laut Section 6 < 10⁻⁵ dB beiträgt, der Faktor also das Ergebnis nicht beeinflusst.
- Gas, Linien-Cut-offs („S > 10⁻²² … 25 cm⁻¹ … weaker lines to 1 cm⁻¹ … below 10⁻⁶ are skipped“): Einen Halbsatz ergänzen, dass diese Abkürzungen nur Rechenzeit sparen und das Ergebnis nicht ändern. Beleg mit Verweis auf Section 7: Die unabhängige Nachrechnung ohne Stärke-Cut und mit 25 cm⁻¹ für alle Linien ergibt 0.0136 statt 0.0137 dB. Sonst wirken die Schwellenwerte willkürlich.
- Gas, Laserband Δν = 0.5 cm⁻¹:
  - Optional die Begründung in einem Halbsatz greifbarer machen: Bandbreite ≈ Datenrate (10 Gbit/s → ~10 GHz, 15 GHz mit Puffer). Die Doppler-Verschiebung des Orbiters (~3.4 km/s → ~0.7 GHz bei 4.557 µm, ~2 GHz bei 1.55 µm) ist klein dagegen. **Zahlen vorher nachrechnen.**
  - Optional als Intuition: Die CO-Linien liegen ~3.8 cm⁻¹ auseinander und sind nur ~0.004 cm⁻¹ breit (Doppler), ein 0.5 cm⁻¹-Band passt also bequem in eine Lücke.
- Gas, Wahl der Wellenlänge: **Begründungen fehlen.**
  - Warum wird nur zwischen 4.55 und 4.65 µm gesucht?
  - Warum wird 4.557 µm gewählt, obwohl Section 6 ein noch klareres Fenster bei 4.669 µm (0.008 dB statt 0.014 dB) nennt?
  - Begründung ergänzen. Falls es keinen physikalischen oder technischen Grund gibt, offen sagen, dass der Unterschied (< 0.01 dB) vernachlässigbar ist und die Wahl das Ergebnis nicht beeinflusst. **Agent bitte im Code / in den Notizen nachsehen, ob es einen Grund gab.**
- Gas, Sensitivitätsläufe: optional einen Halbsatz ergänzen, was „one-at-a-time“ heißt (jeweils ein unsicherer Input wird verändert, alle anderen bleiben nominal) und wozu das dient (prüfen, ob ein einzelner Input das Ergebnis kippt).
- Link, „The dust optical depth is assumed to have the same size distribution throughout the column“: Das ist die wichtigste Vereinfachung des Papers und sollte als solche benannt werden. Argument ergänzen, das die Szenarien D/E aufwertet:
  - Die Extinktion ist pro Schicht additiv: τ_dust(λ) = Σ_l τ₀.₆₇,l · R(λ; r_eff,l). Der Verlustunterschied ist damit ein τ-gewichteter Mittelwert über die Schichten.
  - Solange alle Schichten Korngrößen zwischen denen von D (Bodenansicht) und E (Orbitansicht) haben und ΔL monoton in r_eff ist (vgl. Fig. 2), liegt der wahre Wert für eine höhenabhängige Verteilung zwischen D und E. D und E klammern das Ergebnis also ein und sind nicht nur zwei Beispiele.
  - **Agent bitte prüfen**, ob die Monotonie im relevanten Bereich gilt (Fig. 2 / `src/run_dust.py`). Einschränkung nennen: Verschiedene v_eff in D (0.3) und E (0.1) machen das nur näherungsweise gültig. Das Argument passt auch in Section 8 („The unresolved issue“), dort ggf. darauf verweisen.
- Climatology, „Mars years (MY)“: kurz erklären und zitieren. MY ist die Zählung nach Clancy et al. (2000, JGR); MY 1 begann am 11. April 1955; ein Mars-Jahr hat ~669 Sols; MY34 enthält den globalen Sturm 2018. **Referenz Clancy et al. 2000 prüfen und ergänzen.**
  - Optional begründen, warum MY32–33 fehlen (z. B. keine Maps in [9]/[10] verwendet). **Agent bitte prüfen**, ob es dafür einen Grund gibt.
- Climatology, Korngrößen-Wachstum „linearly through scenarios A, C and D“:
  - **Lücke schließen:** Was gilt unterhalb von τ₀.₆₇ = 0.6 (Szenario A) und oberhalb von 8.5? Konstant gehalten oder linear extrapoliert? Das ist relevant, weil der Median am Gale-Krater bei 0.38–0.51 liegt, also meistens unter A. **Agent bitte im Code (`src/run_climatology.py`) nachsehen** und das Verhalten im Text angeben.
  - Ergänzen, dass die Kurve durch D (Bodenwerte, große Körner) die pessimistische Wahl für das Mittelinfrarot ist. Bezug zu Section 6 herstellen: Das Ergebnis ändert sich dennoch um ≤ 1 Prozentpunkt.
- Checks (Randnotiz „explain method“): Der Absatz ist derzeit eine reine Aufzählung. Umbauen, sodass für jeden Test kurz gesagt wird, **was** er absichert. Zwei Gruppen bilden:
  - (1) Unit-Tests gegen bekannte Grenzfälle:
    - Voigt normiert, mit Doppler- und Lorentz-Grenzfall → Linienform korrekt.
    - Gl. (5) bei 296 K → Temperaturumrechnung konsistent.
    - Glatter Anschluss der Atmosphäre unter 9 km und isotherme Skalenhöhe H = kT/(mg) → Profil-Erweiterung physikalisch.
    - Summe der Schichtsäulen = Bodendruck → Massenerhaltung.
    - Mie: Rayleigh-Gesetz λ⁻⁴ und Q_ext → 2 → Mie-Code korrekt in beiden Grenzbereichen.
    - Größenverteilung liefert ihre r_eff und v_eff → Verteilung korrekt normiert.
    - Gl. (2) → λ kürzt sich im Budget.
  - (2) Vergleiche mit unabhängigen bzw. publizierten Ergebnissen: HAPI-Voigt für die unterste Schicht, Reproduktion von 7.2 dB / 1.8 dB aus [5], R(1.55) gegen den Faktor 1.1 aus [5].
  - Einen Einleitungssatz ergänzen, z. B. „The checks fall into two groups: limits with known answers, and comparisons with independent or published results.“
  - Leicht verständlich bleiben, keine neuen Tests erfinden. Nur beschreiben, was `tests/test_physics.py` und `src/check_hapi.py` tatsächlich tun (**im Code abgleichen**).

## 6 Results

- **9-dB-Reserve und 6-dB-Grenze explizit nennen**, am Anfang von „Link margin“ (alternativ in Methods unter „Link“).
  - Sinngemäß: „Without the atmosphere the budget of [5] leaves 9.0 dB (7.2 dB loss + 1.8 dB margin), so the link closes as long as the atmosphere costs no more than 6.0 dB. Every margin in Table 3 is 9.0 dB minus the loss.“
  - Damit erklären sich Table 3 und die Closure-Limits in der Klimatologie von selbst. **Werte mit `src/run_link.py` abgleichen.**
- „Per unit of visible optical depth, the zenith loss thus falls from 5.0 to 2.7 dB“: einen Halbsatz ergänzen, was das bedeutet.
  - Verlust pro Einheit τ₀.₆₇ (= 4.343 × R), der echte Verlust ist dieser Wert mal der Staubmenge (z. B. Szenario A: 0.6 × 5.0 dB = 3.0 dB).
- Climatology, „lets the link close up to τ₀.₆₇ = 1.21 at zenith and 0.60 at 30°…“: kurz herleiten, z. B. „(6.0 dB / 5.0 dB per unit τ₀.₆₇; halved at 30° because the path is twice as long)“. Für 4.557 µm analog (6.0 / 2.7 ≈ 2.2).
- Fachbegriffe beim ersten Auftreten in Worten erklären, kurz und leicht verständlich:
  - **Lapse rate** (erstes Auftreten in Section 5, Atmosphere): Temperaturabnahme mit der Höhe in K/km. Sie wird gebraucht, um das Pathfinder-Profil unter 9 km bis zum Boden zu verlängern.
  - **v_eff** (erstes Auftreten in 3.4 / Table 2): Breite der Größenverteilung (0.1 = fast gleich große Körner, 0.4 = stark gemischt).
  - **L_s** (erstes Auftreten in Section 6, Climatology, „dusty season (L_s ≈ 180–330°)“): Solarlongitude als Jahreszeiten-Winkel des Mars (0° = Frühlingsanfang Nord). Die staubige Jahreszeit liegt um das Perihel (L_s ≈ 251°), wenn der Mars der Sonne am nächsten ist.
- Crossover-Absatz („The crossover depends mainly on the width…“): Erklärung von Fig. 3 bleibt. Konsistenz mit der korrigierten Aussage in 3.4 sicherstellen (mehr k → größeres r*).
- Abbildungsunterschriften ergänzen:
  - **Fig. 2:** Erwähnen, dass Szenario E fehlt, weil es v_eff = 0.1 hat und damit nicht auf diese Karte (v_eff = 0.3) gehört. Optional einen Halbsatz zum Lesen: „ΔL grows linearly with τ₀.₆₇, so colours strengthen upwards.“
  - **Fig. 5a:** Lesehilfe ergänzen: „On days where the curve lies below a line, the link closes at that wavelength and elevation.“
  - **Fig. 1 (optional):** Den regelmäßigen Kamm als Rotationslinien der CO-Fundamentalbande benennen (Abstand ≈ 3.8 cm⁻¹). Optional auch, dass das klarste Fenster bei 4.669 µm in der Bandmitte liegt, wo CO keine Linie hat. Passt zur offenen Frage „warum 4.557 statt 4.669 µm“ (siehe Methods). **Prüfen.**

## 7 Validation and uncertainties

- „An independent re-derivation of the central numbers, first by hand and then with separate scripts…“:
  - Angeben, wer bzw. was nachgerechnet hat. Falls KI-gestützt: so benennen und in der AI-Disclosure sowie der Research Note aufführen.
  - Angeben, welche Schritte tatsächlich von Hand liefen (z. B. Bodendruck), denn Mie-Verhältnisse auf 4 Nachkommastellen sind nicht „by hand“ plausibel.
  - „It found no error in the code“ ersetzen durch „It found no discrepancy“, weil ein Vergleich Fehlerfreiheit nicht beweisen kann.
- „the largest deviation, 8 % for CO, occurs at a single wavenumber (2143.08 cm⁻¹)“: einordnen, dass dieser Punkt in der Linienlücke in der Mitte der CO-Bande liegt (Bandursprung ≈ 2143.3 cm⁻¹, keine Linie). Die Absorption ist dort winzig, eine relative Abweichung also bedeutungslos. **Agent bitte prüfen.**
- „with plausible sub-Lorentzian decay the independent check finds an extra 0.001–0.04 dB“:
  - Angeben, welcher Abfall (welcher χ-Faktor / welche Funktion) angenommen wurde, damit es nachvollziehbar ist.
  - **Agent bitte prüfen:** [28] (Perrin & Hartmann 1989) behandelt CO₂–N₂-Gemische, Mars ist aber fast reines CO₂. Prüfen, ob [28] auch reines CO₂ abdeckt. Falls nicht, eine Quelle für CO₂–CO₂-Linienflügel ergänzen oder die Einschränkung offen benennen.
- **Doppelung mit Section 8 „Limits“ entfernen.** Der letzte Absatz der Uncertainties („The model also assumes spherical grains, one size distribution … Finally, the comparison is for the atmosphere only … 2.94 times more photons … neither effect is included“) steht fast wortgleich in Section 8 „Limits“. In Section 7 nur die quantifizierten Unsicherheiten behalten (Korngröße, v_eff, k, Linienflügel, Konversionsfaktor 2.6). Die nicht modellierten Annahmen nur einmal in Section 8 „Limits“ nennen. Das spart auch Platz.

## 8 Discussion

- „Since an orbiter spends most of a pass at low elevation, this is where a longer wavelength would add contact time.“ Das ist eine zentrale, aber unbelegte Aussage. Mit einfacher Geometrie belegen (1 Satz):
  - Eigene Überschlagsrechnung: Kreisbahn 354.5 km, Marsradius 3390 km, Überflug direkt über dem Rover. Etwa die Hälfte der Zeit über 10° Elevation liegt unter 30°; bei Überflügen seitlich der Bahn mehr.
  - **Agent bitte nachrechnen** (Zentriwinkel λ(ε) = arccos(R cos ε / (R + h)) − ε) und erst dann einsetzen.
- „Implications for a terminal“: Die zitierten Mittelinfrarot-Links [14, 15] laufen bei 9 µm, der Link dieses Papers bei 4.557 µm. Einen Beleg ergänzen, dass Quantenkaskadenlaser bei 4–5 µm bei Raumtemperatur ausgereift sind und Leistungen im Watt-Bereich liefern. Damit ist die Sendeleistung von 200 mW im Budget realistisch.
  - Kandidat: Bai et al. (2011), „Room temperature quantum cascade lasers with 27% wall plug efficiency“, Applied Physics Letters 98, 181102 (λ ≈ 4.9 µm). **Agent bitte Existenz und Angaben prüfen**, ggf. eine passendere Quelle wählen.
- „Limits“ als einzige Stelle für die nicht modellierten Annahmen behalten (siehe Doppelung in Section 7).

## 9 Conclusion

- Das Bewertungsraster („Conclusions and significance“) verlangt Antwort, Beitrag, Bedeutung und offene Fragen. Antwort und offene Fragen sind da. Ergänzen, je ein kurzer Satz:
  - **Beitrag gegenüber [5]:** erster Vergleich der Wellenlängen mit korngrößenabhängigem Staub (Mie) und Gas Linie für Linie, statt eines festen Skalierungsfaktors.
  - **Bedeutung:** z. B. ca. 150 zusätzliche nutzbare Sols pro Mars-Jahr bei 30° Elevation, d. h. mehr Kontaktzeit pro Überflug.
- „The next steps are … a detector and noise model“ konkreter machen:
  - Bei 4.6 µm sieht der Empfänger im Orbiter die Wärmestrahlung der Marsoberfläche und des Staubs als Hintergrund, bei 1.55 µm praktisch nicht.
  - Detektoren bei 4–5 µm brauchen in der Regel Kühlung.
  - Beides kurz als spezifische offene Fragen nennen. Formulierung kurz halten, keine Zahlen ohne Quelle.

## References

- **Alle Referenzen prüfen** (Guidelines 1.4): Existenz, korrekte bibliografische Angaben und ob die Quelle die zitierte Aussage tatsächlich stützt. Einheitlich DOIs ergänzen, wo vorhanden.
- Unvollständige Einträge vervollständigen:
  - [4] Karmous et al. 2022: Erscheinungsort fehlt (Journal oder arXiv-Nummer).
  - [8] Flannigan et al. 2022, J. Opt. 24(4): Artikelnummer fehlt.
  - [16] Meyer et al. 2025, „Midinfrared semiconductor photonics – a roadmap“: Erscheinungsort fehlt.
  - [25] Luginin et al. 2020, JGR Planets: Band und Artikelnummer fehlen. Den ANU-Repository-Link durch die DOI ersetzen.
  - [1] und [5] (IAC 2022 / IAC 2024): offizielle Paper-IDs prüfen.
  - [38] miepython: genaue Version angeben (die im Code verwendete).
- Neue Referenzen aus den Punkten oben: TIPS-2021 (Gamache et al. 2021), Quelle für den Faktor 1.7 (H₂O), Clancy et al. (2000) für die MY-Zählung, ggf. CO₂–CO₂-Linienflügel, ggf. QCL bei 4–5 µm (Bai et al. 2011). Jede vor dem Einfügen verifizieren.
