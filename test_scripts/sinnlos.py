#!/usr/bin/env python3
"""Ein sinnloses Python Script für Testzwecke."""

import random

def zufalls_begruessung():
    gruesse = ["Hallo", "Moin", "Servus", "Grüezi", "Tach"]
    return random.choice(gruesse)

def zaehle_buchstaben(text):
    return {char: text.count(char) for char in set(text) if char.isalpha()}

def generiere_unsinn(n=5):
    woerter = ["Banane", "Wolke", "Schmetterling", "Kaktus", "Mondlicht"]
    return " ".join(random.choices(woerter, k=n))

if __name__ == "__main__":
    print(zufalls_begruessung())
    print(f"Unsinn: {generiere_unsinn(7)}")
    print(f"Buchstaben in 'Test': {zaehle_buchstaben('Test')}")
