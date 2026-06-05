# Saudan AG — Website mit CMS

Statische Multi-Page-Website mit Decap CMS (kostenloses Editor-Interface).

## 🚀 Quick Start

### Lokal anschauen

Doppelklick auf `index.html` — fertig.

Für Development mit Live-Reload:
```bash
python3 -m http.server 8000
# → http://localhost:8000
```

## 📝 CMS einrichten (einmalig)

Nach dem ersten `git push` zum GitHub-Repo:

### 1. Netlify-Site mit Repo verbinden

1. Auf [app.netlify.com](https://app.netlify.com) einloggen
2. **"Add new site" → "Import an existing project"**
3. GitHub Repository auswählen (`rojithragavan/saudan`)
4. Build-Settings: **leer lassen** (Publish directory: `.`)
5. Deploy

### 2. Netlify Identity aktivieren

1. Im Netlify-Dashboard → **Site Settings → Identity**
2. **"Enable Identity"** klicken
3. **Registration preferences** → "Invite only"
4. **External providers** (optional) → GitHub/Google
5. **Services → Git Gateway** → "Enable Git Gateway"

### 3. Editoren einladen

1. **Identity → Invite users**
2. E-Mail-Adressen der Editoren eingeben
3. Diese erhalten eine Einladungs-Mail mit Setup-Link

### 4. CMS aufrufen

Editoren öffnen:
```
https://saudan.ch/admin/
```

→ Login mit ihrer E-Mail → Editor-UI öffnet sich

## 📂 Editierbare Inhalte

Im Admin-Interface sind folgende Bereiche editierbar:

| Bereich | Beschreibung |
|---|---|
| ⚙️ **Globale Einstellungen** | Telefon, E-Mail, Adresse, Öffnungszeiten, Social Media |
| 📄 **Seiten** | Homepage Hero/Stats/Sections, Über uns, Kontakt, Kundendienst |
| 🛁 **Leistungen** | Sanitär, Heizung, Spenglerei, Flachdach — je 6 Items + Ansprechpartner |
| 👥 **Team** | Alle 19 Mitarbeiter:innen mit Foto, Rolle, Abteilung |
| 🏗 **Referenzen** | 6 Projekte mit mehreren Bildern, Tag, Architekt, Beschreibung |
| 💼 **Offene Stellen** | Jobs mit Gewerk, Pensum, Startdatum, Beschreibung |
| 🎓 **Lehrstellen** | Lehrstellen mit Mentor und Beschreibung |
| 📰 **Aktuelles** | News-Artikel mit Markdown-Editor, Bild und Tag |

## 📁 Verzeichnisstruktur

```
saudan/
├── index.html              Homepage
├── unternehmen/, team/, ... Unterseiten (1:1 wie saudan.ch URLs)
├── admin/
│   ├── index.html          Decap CMS Loader
│   └── config.yml          CMS-Schema (alle editierbaren Felder)
├── content/                ← Hier landen die CMS-Edits
│   ├── settings/global.json
│   ├── pages/home.json
│   ├── services/*.json
│   ├── team/*.json         (1 Datei pro Person)
│   ├── references/*.json
│   ├── jobs/*.json
│   ├── apprenticeships/*.json
│   └── news/*.json
├── assets/
│   ├── css/, js/, img/, video/
├── netlify.toml            Netlify-Konfig
└── _generate.py            Build-Script (Python, generiert HTML)
```

## 🔄 Workflow

```
Editor öffnet /admin/
    ↓
Bearbeitet Inhalt (z.B. neuen Job)
    ↓
Klick "Publish"
    ↓
Decap committed zu GitHub (content/jobs/neue-stelle.json)
    ↓
Netlify Auto-Deploy
    ↓
Website live in ~1 Min
```

## 🛠 Zwischen-Schritt: HTML-Hydratation

Die statischen HTML-Seiten lesen aktuell noch direkt aus dem Code. Damit
CMS-Änderungen auf der Seite sichtbar werden, gibt es zwei Wege:

**A) Client-side Hydratation (einfacher Start)**
Ein kleines JavaScript lädt die JSON-Dateien und ersetzt die Texte/Bilder
auf der gerenderten Seite. Schnell zu implementieren, leichter SEO-Hit.

**B) Build-Step mit Python/Node (besser für SEO)**
Beim jedem Git-Push baut Netlify die HTML-Seiten aus den JSON-Daten
neu zusammen. Komplettes SSR/SSG-Verhalten.

Aktuell ist **A** vorbereitet — die JSON-Dateien sind da, das Admin-UI
funktioniert. Die Render-JS-Schicht wird im nächsten Schritt eingebaut.

## 📞 Support

Bei Fragen zur CMS-Nutzung oder Setup → rojithragavan@…
