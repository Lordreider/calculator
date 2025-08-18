# 🧮 Python Calculator

Ein **interaktiver Taschenrechner** in Python, der Grundrechenarten, Exponentiation und Wurzeln unterstützt. Perfekt für Anfänger und als kleines Python-Projekt für dein Portfolio.

---

## ✨ Features

- ➕ Addition
- ➖ Subtraktion
- ✖️ Multiplikation
- ➗ Division
- ^ Exponentiation
- √ Quadratwurzel
- ⚠️ Fehlerbehandlung (ungültige Eingaben / Division durch Null)
- 💻 Interaktives Text-Interface
- 🛠️ Einfach erweiterbar

---

## 🛠️ Installation

```bash
# Repository klonen
git clone https://github.com/Lordreider/calculator.git
cd calculator

# Virtuelle Umgebung erstellen (optional, empfohlen)
python -m venv .venv

# Aktivieren
# Windows
.\.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Benötigte Pakete installieren (falls vorhanden)
pip install -r requirements.txt
```
---

## ▶️ Nutzung

```bash
python calculator.py
```

### Beispiele im Terminal-Stil:

```
Gebe die erste Zahl ein: 9
Welche Operation? (+, -, *, /, ^, sqrt): sqrt
[92m3.0[0m
```

```
Gebe die erste Zahl ein: 5
Welche Operation? (+, -, *, /, ^, sqrt): +
Gebe die zweite Zahl ein: 7
[92m12.0[0m
```

Gebe `q` ein, um den Taschenrechner zu beenden.

---

## 📂 Projektstruktur

```
calculator/
│
├── mainr.py            # Hauptskript
├── README.md           # Projektbeschreibung
└── .venv/              # Optionale virtuelle Umgebung
```

---

## 📝 Lizenz

MIT License © 2025 Lordreider
