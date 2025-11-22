#!/usr/bin/env python3
"""
Marathon Trainingslog - Tracke deine Läufe und visualisiere deinen Fortschritt
"""

import json
import os
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
from collections import defaultdict

DATA_FILE = "training_log.json"


def load_data():
    """Lade bestehende Trainingsdaten"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []


def save_data(data):
    """Speichere Trainingsdaten"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)


def add_training():
    """Füge eine neue Trainingseinheit hinzu"""
    print("\n=== Neue Trainingseinheit ===")

    date = input("Datum (DD.MM.YYYY, Enter für heute): ").strip()
    if not date:
        date = datetime.now().strftime("%d.%m.%Y")
    else:
        # Konvertiere Eingabe zu Standard-Format für interne Speicherung
        try:
            date_obj = datetime.strptime(date, "%d.%m.%Y")
            date = date_obj.strftime("%d.%m.%Y")
        except ValueError:
            print("Ungültiges Datumsformat! Bitte DD.MM.YYYY verwenden.")
            return

    distance = float(input("Distanz in km: "))

    time_str = input("Zeit (MM:SS oder HH:MM:SS): ")
    time_parts = time_str.split(':')
    if len(time_parts) == 2:
        minutes, seconds = map(int, time_parts)
        total_minutes = minutes + seconds / 60
    else:
        hours, minutes, seconds = map(int, time_parts)
        total_minutes = hours * 60 + minutes + seconds / 60

    pace = total_minutes / distance
    pace_min = int(pace)
    pace_sec = int((pace - pace_min) * 60)

    feeling = input("Gefühl (1-5, 5=super): ")
    notes = input("Notizen (optional): ")
    training_type = input("Typ (Dauerlauf/Intervall/Tempo/Lang/Regeneration): ").strip()

    entry = {
        "date": date,
        "distance": distance,
        "time_minutes": round(total_minutes, 2),
        "pace_per_km": f"{pace_min}:{pace_sec:02d}",
        "feeling": int(feeling),
        "type": training_type if training_type else "Dauerlauf",
        "notes": notes
    }

    data = load_data()
    data.append(entry)
    data.sort(key=lambda x: x["date"])
    save_data(data)

    print(f"\n✓ Training gespeichert! Pace: {pace_min}:{pace_sec:02d} min/km")


def show_stats():
    """Zeige Statistiken"""
    data = load_data()
    if not data:
        print("\nNoch keine Daten vorhanden!")
        return

    print("\n=== Trainingsstatistik ===")

    total_distance = sum(e["distance"] for e in data)
    total_runs = len(data)
    avg_distance = total_distance / total_runs

    last_7_days = [e for e in data if (datetime.now() - datetime.strptime(e["date"], "%d.%m.%Y")).days <= 7]
    last_30_days = [e for e in data if (datetime.now() - datetime.strptime(e["date"], "%d.%m.%Y")).days <= 30]

    print(f"\nGesamt:")
    print(f"  Läufe: {total_runs}")
    print(f"  Gesamtdistanz: {total_distance:.1f} km")
    print(f"  Durchschnitt pro Lauf: {avg_distance:.1f} km")

    if last_7_days:
        week_km = sum(e["distance"] for e in last_7_days)
        print(f"\nLetzte 7 Tage: {week_km:.1f} km ({len(last_7_days)} Läufe)")

    if last_30_days:
        month_km = sum(e["distance"] for e in last_30_days)
        print(f"Letzte 30 Tage: {month_km:.1f} km ({len(last_30_days)} Läufe)")

    # 10%-Regel Check
    if len(data) >= 2:
        recent_weeks = defaultdict(float)
        for e in data:
            date = datetime.strptime(e["date"], "%d.%m.%Y")
            week = date.isocalendar()[1]
            year = date.year
            recent_weeks[(year, week)] += e["distance"]

        if len(recent_weeks) >= 2:
            sorted_weeks = sorted(recent_weeks.items())
            last_week = sorted_weeks[-1][1]
            prev_week = sorted_weeks[-2][1] if len(sorted_weeks) > 1 else 0

            if prev_week > 0:
                increase = ((last_week - prev_week) / prev_week) * 100
                print(f"\nWochenvergleich:")
                print(f"  Vorletzte Woche: {prev_week:.1f} km")
                print(f"  Letzte Woche: {last_week:.1f} km")
                if increase > 10:
                    print(f"  ⚠️  Steigerung: +{increase:.0f}% (empfohlen: max. 10%)")
                else:
                    print(f"  ✓ Steigerung: +{increase:.0f}%")


def visualize():
    """Erstelle Visualisierungen"""
    data = load_data()
    if not data:
        print("\nNoch keine Daten vorhanden!")
        return

    dates = [datetime.strptime(e["date"], "%d.%m.%Y") for e in data]
    distances = [e["distance"] for e in data]
    paces = [float(e["time_minutes"]) / e["distance"] for e in data]
    feelings = [e["feeling"] for e in data]

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Marathon Training Dashboard', fontsize=16, fontweight='bold')

    # 1. Distanz über Zeit
    axes[0, 0].plot(dates, distances, marker='o', linewidth=2, markersize=6)
    axes[0, 0].set_title('Distanz pro Lauf')
    axes[0, 0].set_xlabel('Datum')
    axes[0, 0].set_ylabel('Kilometer')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)

    # 2. Pace-Entwicklung
    axes[0, 1].plot(dates, paces, marker='o', color='orange', linewidth=2, markersize=6)
    axes[0, 1].set_title('Pace-Entwicklung')
    axes[0, 1].set_xlabel('Datum')
    axes[0, 1].set_ylabel('Min/km')
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].invert_yaxis()

    # 3. Wöchentliche Kilometer
    weekly_km = defaultdict(float)
    for e in data:
        date = datetime.strptime(e["date"], "%d.%m.%Y")
        week_start = date - timedelta(days=date.weekday())
        weekly_km[week_start] += e["distance"]

    weeks = sorted(weekly_km.keys())
    km_per_week = [weekly_km[w] for w in weeks]

    axes[1, 0].bar(weeks, km_per_week, width=5, color='green', alpha=0.7)
    axes[1, 0].set_title('Wöchentliche Kilometer')
    axes[1, 0].set_xlabel('Woche')
    axes[1, 0].set_ylabel('Kilometer')
    axes[1, 0].grid(True, alpha=0.3, axis='y')
    axes[1, 0].tick_params(axis='x', rotation=45)

    # 4. Gefühl über Zeit
    axes[1, 1].scatter(dates, feelings, c=feelings, cmap='RdYlGn', s=100, alpha=0.6)
    axes[1, 1].set_title('Trainingsgefühl')
    axes[1, 1].set_xlabel('Datum')
    axes[1, 1].set_ylabel('Gefühl (1-5)')
    axes[1, 1].set_ylim(0, 6)
    axes[1, 1].grid(True, alpha=0.3)
    axes[1, 1].tick_params(axis='x', rotation=45)

    plt.tight_layout()
    plt.savefig('training_dashboard.png', dpi=300, bbox_inches='tight')
    print("\n✓ Dashboard gespeichert als 'training_dashboard.png'")
    plt.show()


def list_trainings():
    """Liste alle Trainingseinheiten"""
    data = load_data()
    if not data:
        print("\nNoch keine Daten vorhanden!")
        return

    print("\n=== Alle Trainingseinheiten ===")
    for i, e in enumerate(reversed(data[-10:]), 1):
        print(f"\n{i}. {e['date']} - {e['type']}")
        print(f"   {e['distance']}km in {e['time_minutes']:.0f}min (Pace: {e['pace_per_km']})")
        print(f"   Gefühl: {'⭐' * e['feeling']}")
        if e.get('notes'):
            print(f"   Notiz: {e['notes']}")


def main():
    """Hauptmenü"""
    while True:
        print("\n" + "=" * 50)
        print("🏃 MARATHON TRAININGSLOG 🏃")
        print("=" * 50)
        print("\n1. Training hinzufügen")
        print("2. Statistiken anzeigen")
        print("3. Visualisierung erstellen")
        print("4. Letzte Trainings anzeigen")
        print("5. Beenden")

        choice = input("\nWähle eine Option (1-5): ").strip()

        if choice == '1':
            add_training()
        elif choice == '2':
            show_stats()
        elif choice == '3':
            visualize()
        elif choice == '4':
            list_trainings()
        elif choice == '5':
            print("\nViel Erfolg beim Marathon! 🎯")
            break
        else:
            print("\nUngültige Eingabe!")


if __name__ == "__main__":
    main()