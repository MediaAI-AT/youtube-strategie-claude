# 🎬 YouTube Kanal-Strategie mit Claude · YouTube Channel Strategy with Claude

**[🇩🇪 Deutsch](#deutsch) · [🇬🇧 English](#english)**

---

<a name="deutsch"></a>
# 🇩🇪 Deutsch

**KI-gestützter Setup Guide für YouTube Creator — von der Nische bis zum fertigen Skript.**

Claude analysiert deinen Kanal, erstellt einen datengetriebenen Wachstumsplan und schreibt fertige Video-Skripte — inklusive ElevenLabs-Anweisungen, B-Roll Beschreibungen und YouTube-Metadaten.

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

Öffne **[claude.ai](https://claude.ai)** und füge den Inhalt der Datei [`claude-prompt-template.md`](./claude-prompt-template.md) als **erste Nachricht** ein.

---

### Schritt 3 — Deine Kanal-Infos eingeben

| Info | Beispiel |
|------|---------|
| **Nische** | "Fitness für Frauen über 40" |
| **Zielgruppe** | "Frauen 40–55, wenig Zeit, wollen abnehmen ohne Gym" |
| **Equipment** | Smartphone / Mikro / Vollsetup / 100% KI |
| **Presenter** | Echtes Gesicht / Stimme only / Full AI / Faceless |

> **Tipp:** Je spezifischer deine Nische, desto präziser der Plan.

---

### Schritt 4 — Gemini-Statistik einfügen

Wenn Claude nach deinen Kanal-Daten fragt — füge die **komplette Gemini-Antwort** aus Schritt 1 ein.

---

### Schritt 5 — Skripte anfordern

```
Schreib mir das Skript für Video 1.
```

Claude liefert automatisch:
- ✅ Vollständiges Skript mit Hook, Struktur und Outro
- ✅ ElevenLabs Enhance-Anweisungen
- ✅ B-Roll Beschreibungen für KI-Video-Tools
- ✅ YouTube Titel, Beschreibung und Hashtags

---

## Wichtige Befehle

| Was du sagst | Was passiert |
|-------------|-------------|
| `"Skript für [Thema]"` | Vollständiges Video-Skript |
| `"Nächstes Thema"` | Nächste Video-Idee aus dem Plan |
| `"Sprecher: Mann / Frau"` | Stimme im Skript anpassen |
| `"YT Zeug dazu"` | Titel, Beschreibung, Hashtags |

---

## Metriken die zählen

| Metrik | Ziel | Wo messen |
|--------|------|-----------|
| CTR | > 5% | YouTube Studio → Reichweite |
| AVD | > 40% der Länge | YouTube Studio → Interaktion |
| Impressions | Trend nach oben | YouTube Studio → Reichweite |
| Abonnenten | Ignorieren bis 100 | — |

---

## PDF Version erstellen

```bash
pip install reportlab
python create_guide_pdf.py
```

---

<a name="english"></a>
# 🇬🇧 English

**AI-powered setup guide for YouTube creators — from niche to finished script.**

Claude analyzes your channel, builds a data-driven growth plan, and writes complete video scripts — including ElevenLabs voice instructions, B-Roll descriptions, and YouTube metadata.

## What You Get

- Custom growth plan based on real channel data
- Complete video scripts with hook, structure, and outro
- ElevenLabs Enhance instructions for natural speaking pace
- B-Roll descriptions for AI video tools (Seedance, Runway, Pika)
- YouTube title, description, and hashtags — automatically
- 8-week upload plan with topics and CTR projections

---

## Step-by-Step Guide

### Step 1 — Get Stats from YouTube Studio

1. Go to **[studio.youtube.com](https://studio.youtube.com)**
2. Click the **Gemini icon** (✨ stars icon) in the top right
3. Ask this question exactly as written:

```
Give me detailed feedback on my channel for the last 90 days.
I need: total views, subscriber growth, CTR per video,
average view duration per video, returning viewers,
and the top 5 videos with CTR and AVD for each.
Also: What does my community comment about most?
```

4. Copy the **complete response** — you'll need it in Step 4

> **No channel yet or no stats?** No problem — Claude builds the plan from scratch too.

---

### Step 2 — Start Claude

Open **[claude.ai](https://claude.ai)** and paste the content of [`claude-prompt-template.md`](./claude-prompt-template.md) as your **first message**.

---

### Step 3 — Enter Your Channel Info

| Info | Example |
|------|---------|
| **Niche** | "Fitness for women over 40" |
| **Target audience** | "Women 40–55, little time, want to lose weight without a gym" |
| **Equipment** | Smartphone / Mic / Full setup / 100% AI |
| **Presenter** | Real face / Voice only / Full AI / Faceless |

> **Tip:** The more specific your niche, the more precise the plan.

---

### Step 4 — Paste the Gemini Stats

When Claude asks for your channel data — paste the **complete Gemini response** from Step 1.

---

### Step 5 — Request Scripts

```
Write me the script for Video 1.
```

Claude automatically delivers:
- ✅ Complete script with hook, structure, and outro
- ✅ ElevenLabs Enhance instructions (pauses, emphasis, pace)
- ✅ B-Roll descriptions for AI video tools
- ✅ YouTube title, description, and hashtags

---

## Key Commands

| What you say | What happens |
|-------------|-------------|
| `"Script for [topic]"` | Complete video script |
| `"Next topic"` | Next video idea from the plan |
| `"Narrator: male / female"` | Adjust voice in script |
| `"YT stuff too"` | Title, description, hashtags |

---

## Metrics That Matter

| Metric | Goal | Where to measure |
|--------|------|-----------------|
| CTR | > 5% | YouTube Studio → Reach |
| AVD | > 40% of length | YouTube Studio → Engagement |
| Impressions | Trending up | YouTube Studio → Reach |
| Subscribers | Ignore until 100 | — |

---

## Generate PDF Version

```bash
pip install reportlab
python create_guide_pdf.py
```

---

## About

Created by **[MediaAI-AT](https://github.com/MediaAI-AT)** — AI tools for creators.

More projects:
- [Seedance Skill](https://github.com/MediaAI-AT/seedance-skill) — AI Video Prompt Builder
- [RUBRIC Skill Hub](https://github.com/MediaAI-AT/rubric-skill-hub) — AI Agent Skills

---

## License

MIT — free to use, modify, and share.
