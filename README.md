# 🏃 Marathon Trainingslog

Ein Python-Tool zum Tracken und Visualisieren deiner Lauftrainings für die Marathon-Vorbereitung.

## Features

- ✅ **Trainingseinheiten erfassen** - Distanz, Zeit, Pace, Gefühl und Trainingstyp
- 📊 **Automatische Pace-Berechnung** - Keine manuelle Umrechnung nötig
- 📈 **Umfassende Statistiken** - Gesamt-, Wochen- und Monatsübersicht
- ⚠️ **10%-Regel-Check** - Warnung vor zu schneller Trainingsintensivierung
- 🎨 **Visualisierungen** - 4 aussagekräftige Diagramme zur Fortschrittskontrolle
- 💾 **Persistente Datenspeicherung** - Alle Daten in JSON-Format

## Installation

### Voraussetzungen

- Python 3.6 oder höher
- matplotlib

### Setup

```bash
# Repository klonen
git clone https://github.com/sozialwelten/Marathon-Trainingslog.git
cd marathon-trainingslog

# Abhängigkeiten installieren
pip install matplotlib
```

## Verwendung

```bash
python training_log.py
```

### Menüoptionen

1. **Training hinzufügen** - Neue Trainingseinheit erfassen
2. **Statistiken anzeigen** - Übersicht über deine Trainingsdaten
3. **Visualisierung erstellen** - Dashboard mit 4 Diagrammen generieren
4. **Letzte Trainings anzeigen** - Die letzten 10 Einheiten auflisten
5. **Beenden** - Programm verlassen

### Beispiel: Training hinzufügen

```
Datum (DD.MM.YYYY, Enter für heute): 22.11.2024
Distanz in km: 15
Zeit (MM:SS oder HH:MM:SS): 1:15:30
Gefühl (1-5, 5=super): 4
Notizen (optional): Gutes Tempo, leichte Steigungen
Typ (Dauerlauf/Intervall/Tempo/Lang/Regeneration): Lang
```

## Visualisierungen

Das Tool erstellt automatisch ein Dashboard mit folgenden Grafiken:

- **Distanz pro Lauf** - Entwicklung deiner Laufdistanzen
- **Pace-Entwicklung** - Verbesserung deiner Geschwindigkeit über Zeit
- **Wöchentliche Kilometer** - Trainingsvolumen pro Woche
- **Trainingsgefühl** - Subjektives Wohlbefinden während der Läufe

Das Dashboard wird als `training_dashboard.png` gespeichert.

## Datenspeicherung

Alle Trainingsdaten werden in `training_log.json` gespeichert. Die Datei wird automatisch erstellt und kann manuell bearbeitet oder gesichert werden.

## Trainingstypen

- **Dauerlauf** - Standard-Training in moderatem Tempo
- **Intervall** - Hochintensive Intervalleinheiten
- **Tempo** - Tempo-Training im Zielwettkampftempo
- **Lang** - Lange, langsame Läufe (Long Runs)
- **Regeneration** - Lockere Erholungsläufe

## Lizenz

Dieses Projekt ist lizenziert unter der GNU General Public License v3.0 - siehe [LICENSE](LICENSE) für Details.

## Autor

**Michael Karbacher**

---

*Viel Erfolg bei deiner Marathon-Vorbereitung! 🎯*