#!/usr/bin/env python3
"""Sinnlose Datenanalyse für Testzwecke."""

import random
import statistics

def generiere_daten(n=20):
    return [random.randint(1, 100) for _ in range(n)]

def analysiere(daten):
    return {
        "anzahl": len(daten),
        "summe": sum(daten),
        "mittelwert": round(statistics.mean(daten), 2),
        "median": statistics.median(daten),
        "minimum": min(daten),
        "maximum": max(daten),
        "standardabweichung": round(statistics.stdev(daten), 2) if len(daten) > 1 else 0
    }

def bewerte_zahl(zahl):
    if zahl < 25:
        return "klein"
    elif zahl < 50:
        return "mittel"
    elif zahl < 75:
        return "gross"
    else:
        return "riesig"

def erstelle_histogramm(daten, breite=40):
    max_val = max(daten)
    for i, wert in enumerate(daten):
        balken = "#" * int((wert / max_val) * breite)
        print(f"{i+1:3} | {balken} {wert}")

if __name__ == "__main__":
    print("=== Sinnlose Datenanalyse ===\n")
    
    daten = generiere_daten(15)
    print(f"Generierte Daten: {daten}\n")
    
    stats = analysiere(daten)
    print("Statistiken:")
    for key, val in stats.items():
        print(f"  {key}: {val}")
    
    print(f"\nBewertung des Mittelwerts: {bewerte_zahl(stats['mittelwert'])}")
    
    print("\nHistogramm:")
    erstelle_histogramm(daten)
