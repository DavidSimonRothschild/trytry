# Ein sinnloses R Script für Testzwecke

# Zufällige Zahlen generieren
zufallszahlen <- runif(10, min = 1, max = 100)
print("Zufallszahlen:")
print(round(zufallszahlen, 2))

# Sinnlose Berechnung
ergebnis <- sum(zufallszahlen) / length(zufallszahlen) * pi
cat("Sinnloses Ergebnis:", ergebnis, "\n")

# Vektor mit Obstnamen
obst <- c("Apfel", "Birne", "Kirsche", "Pflaume", "Traube")
cat("Zufälliges Obst:", sample(obst, 1), "\n")

# Sinnlose Schleife
for (i in 1:3) {
  cat("Durchlauf", i, "- Alles gut!\n")
}
