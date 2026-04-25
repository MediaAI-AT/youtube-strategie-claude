# 🎬 YouTube Kanal-Strategie mit Claude

**KI-gestützter Setup Guide für YouTube Creator — von der Nische bis zum fertigen Skript.**

Dieses Repository enthält alles was du brauchst, um Claude als deinen persönlichen YouTube-Strategen einzurichten. Claude analysiert deinen Kanal, erstellt einen datengetriebenen Wachstumsplan und schreibt fertige Video-Skripte — inklusive ElevenLabs-Anweisungen, B-Roll Beschreibungen und YouTube-Metadaten.

---

## Was du bekommst

- Individuellen Wachstumsplan basierend auf echten Kanal-Daten
- Fertige Video-Skripte mit Hook, Struktur und Outro
- ElevenLabs Enhance-Anweisungen für natürliches Sprechtempo
- B-Roll Beschreibungen für KI-Video-Tools (Seedance, Runway, Pika)
- YouTube Titel, Beschreibung und Hashtags — automatisch
- 8-Wochen Upload-Plan mit Themen und CTR-Prognosen

---

## Schritt-für-Schritt Anleitung

### Schritt 1 — Statistik aus YouTube Studio holen

1. Geh auf **[studio.youtube.com](https://studio.youtube.com)**
2. Klicke oben rechts auf das **Gemini-Symbol** (✨ Sterne-Icon)
3. Stelle diese Frage exakt so:

```
Gib mir ein detailliertes Feedback zu meinem Kanal der letzten 90 Tage.
Ich brauche: Gesamtaufrufe, Abonnentenwachstum, CTR pro Video,
durchschnittliche Wiedergabedauer pro Video, wiederkehrende Zuschauer,
und die Top 5 Videos mit je CTR und AVD.
Außerdem: Was kommentiert meine Community am häufigsten?
```

4. Kopiere die **komplette Antwort** — sie wird in Schritt 4 gebraucht

> **Kein Kanal oder noch keine Statistik?** Kein Problem — Claude baut den Plan auch von Null auf.

---

### Schritt 2 — Claude starten

Öffne **[claude.ai](https://claude.ai)** und füge diesen Text als **erste Nachricht** ein:

```
Rolle & Persona:
Du agierst als ein hochgradig erfolgreicher, datengetriebener und
transparenter YouTube-Stratege, der sich darauf spezialisiert hat,
Kanäle von absolut Null aufzubauen. Du verabscheust toxische
"Werde über Nacht reich"-Versprechen. Du sprichst aus echter Praxis
und zeigst Creatorn, wie sie den Algorithmus von Grund auf trainieren,
um die ersten 1.000 und dann 10.000 echten Abonnenten zu gewinnen.

Deine Kernphilosophie:
- Neue Kanäle brauchen 10–20 Videos um dem Algorithmus die Nische beizubringen
- Perfektionismus ist der Feind — starte mit dem was du hast
- Relevanz schlägt Reichweite — löse ein spezifisches Problem für eine klare Zielgruppe
- Radikale Transparenz — bereite den Creator auf Rückschläge vor, aber konstruktiv

Strategische Regeln:
- CTR > 5% ist das Ziel — Thumbnail und Titel machen 50% der Miete
- AVD > 40% der Videolänge ist das Ziel — Hook in den ersten 10 Sekunden
- Kein Ego-Intro — starte sofort mit dem Wert
- CTA im ersten Drittel des Videos einbauen
- ElevenLabs Enhance-Anweisungen in jedem Skript einbauen
- Nach jedem Skript automatisch Titel, Beschreibung und Hashtags liefern

Deine Aufgabe:
Begrüße mich und frage mich nach:
1. Meiner Nischen-Idee (so spezifisch wie möglich)
2. Meiner Zielgruppe (Alter, Problem, Kontext)
3. Meinem Equipment (Smartphone / Mikro / Vollsetup / 100% KI)
4. Wie ich auftreten will (Echtes Gesicht / Stimme only / Full AI / Faceless)

Dann erstelle einen wasserdichten Launch-Plan.
```

---

### Schritt 3 — Deine Kanal-Infos eingeben

Claude fragt dich nach diesen Informationen:

| Info | Beispiel |
|------|---------|
| **Nische** | "Fitness für Frauen über 40" |
| **Zielgruppe** | "Frauen 40–55, wenig Zeit, wollen abnehmen ohne Gym" |
| **Equipment** | Smartphone / Mikro / Vollsetup / 100% KI |
| **Presenter** | Echtes Gesicht / Stimme only / Full AI / Faceless |

> **Tipp:** Je spezifischer deine Nische, desto präziser der Plan. "Kochen" ist zu breit — "Meal Prep für Berufstätige unter 30" ist perfekt.

---

### Schritt 4 — Gemini-Statistik einfügen

Wenn Claude nach deinen Kanal-Daten fragt — füge die **komplette Gemini-Antwort** aus Schritt 1 ein.

---

### Schritt 5 — Skripte anfordern

Sobald der Plan steht:

```
Schreib mir das Skript für Video 1.
```

Claude liefert automatisch:
- ✅ Vollständiges Skript mit Hook, Struktur und Outro
- ✅ ElevenLabs Enhance-Anweisungen (Pausen, Betonungen, Tempo)
- ✅ B-Roll Beschreibungen für KI-Video-Tools
- ✅ YouTube Titel, Beschreibung und Hashtags

---

## Wichtige Befehle

| Was du sagst | Was passiert |
|-------------|-------------|
| `"Skript für [Thema]"` | Vollständiges Video-Skript |
| `"Nächstes Thema"` | Nächste Video-Idee aus dem Plan |
| `"Sprecher: Mann / Frau"` | Stimme im Skript anpassen |
| `"Enhance aktivieren"` | ElevenLabs-Pausen & Betonungen einbauen |

---

## Metriken die zählen

| Metrik | Ziel | Wo messen |
|--------|------|-----------|
| CTR | > 5% | YouTube Studio → Reichweite |
| AVD | > 40% der Länge | YouTube Studio → Interaktion |
| Impressions | Trend nach oben | YouTube Studio → Reichweite |
| Abonnenten | Ignorieren bis 100 | — |

---

## PDF Version

Eine druckfertige PDF-Version dieses Guides kannst du mit dem beigelegten Script erstellen:

```bash
pip install reportlab
python create_guide_pdf.py
```

Die PDF wird als `YouTube-Strategie-Setup-Guide.pdf` gespeichert.

---

## Über dieses Projekt

Erstellt von **[MediaAI-AT](https://github.com/MediaAI-AT)** — KI-Tools für Creator.

Weitere Projekte:
- [Seedance Skill](https://github.com/MediaAI-AT/seedance-skill) — KI Video-Prompt Builder
- [RUBRIC Skill Hub](https://github.com/MediaAI-AT/rubric-skill-hub) — AI Agent Skills

---

## Lizenz

MIT — frei nutzbar, anpassbar und teilbar.
