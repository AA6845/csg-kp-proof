# Prüfprompt — CSG-KP v11 (Falsifikations-Audit)

**Input:** `csg_kp_proof_paper_v11_en.tex`, `csg_kp_proof_paper_v11_de.tex`, `csg_kp_pipeline.py`.

**Ziel:** Die Arbeit *brechen*, nicht bestätigen. Gesuchter schwerer Treffer:
(a) ein als „bewiesen" getiertes Theorem, das nicht reproduzierbar ist;
(b) verstecktes Hardcoding im Herleitungspfad;
(c) eine Prämisse, die als Herleitung verkleidet ist.
Findest du keinen, sag das ebenso klar.

**Pflicht — selbst rechnen, weder Pipeline noch Paper trauen:**
1. `a_γ=31/180` zweifach unabhängig mit eigenem Code reproduzieren: (i) Gilkey-b₄ from scratch
   (konformer Skalar, Maxwell-Vektor, 2 Geist-Skalare), (ii) Spektral-ζ(0) auf echten S⁴-Eigenwerten
   und -Entartungen. Kein 31/180/45 darf in den Check einfließen.
2. Magnitude-Kette auf ≥30 Stellen nachrechnen: μ=(6χa_γ)^¼, Exponent 3C_Qμ=24π²μ,
   ΛL_P²=(2χ)³e^{−3C_Qμ}, ρ_Λ L_P⁴=ΛL_P²/8π, |Ω_K|=a_γ²/2π², Hebel d ln Λ/d ln a_γ=−6π²μ.
   Determinante ζ′(0) eigenständig (z. B. Hurwitz-Fortsetzung). Vorzeichen und Einheiten prüfen.
3. Hardcoding: bestätigen, dass 31/180, 31/45, −2/45 nur in Kommentaren und `certify()`-Assertions
   stehen, nicht im Live-Pfad (Zeilen nennen). Pipeline-Exitcode prüfen.

**Literatur — erst Quelle, dann Vorwurf (arXiv-Nr. angeben):**
4. Jeden Literatur-Anspruch gegen die Quelle prüfen, *bevor* du ihn als Fehlzitat markierst.
   Besonders: CosMIn-Exponent *und* -Vorfaktor (Padmanabhan — welche arXiv-Nr., wörtliche Formel?)
   und jede Berufung auf ein Anomalie-Nichtrenormierungs-Theorem (Spur- vs. chirale Anomalie).
   Ein falsch behaupteter Fehlzitat-Vorwurf ist selbst ein Fehler.

**Tier-Disziplin:**
5. Jede Aussage gegen ihren deklarierten Status (D/P/M/E) prüfen. Konkret:
   – Ist „eine Prämisse" ehrlich gezählt (Identifikationen + datengewählte Faktoren)?
   – Werden Stütz-Aussagen (I_c-Residuum, Zwei-Punkt-a_γ) als *unabhängig* dargestellt, obwohl sie
     an die 0,7-%-Magnitude-Lücke gekoppelt sind?
   – Wird die Magnitude-Originalität korrekt zugeschrieben (eigener vs. importierter Exponent/Vorfaktor)?
6. EN- und DE-Fassung müssen inhaltlich und numerisch deckungsgleich sein — Abweichungen melden.

**Ausgabe:**
- Verdikt je Tier (D/P/M/E), beide Seiten gleichgewichtig, jede quantitative Behauptung mit *deinem*
  nachgerechneten Wert daneben.
- Explizit: was du *nicht* brechen konntest.
- Schwere trennen: Tier-Fehler (Theorem nicht reproduzierbar, Prämisse als Satz, verstecktes Hardcoding)
  = schwer; Rhetorik/Zitat/Kosmetik = leicht.
- Null Bestätigungsbias. Aber: kein Vorwurf ohne eigene Rechnung oder Quelle — lieber ein begründeter
  Zweifel mehr als ein oberflächlicher Fehltreffer.
