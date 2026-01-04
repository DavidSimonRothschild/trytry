# Sinnlose Visualisierung für Testzwecke

# Zufällige Daten generieren
set.seed(42)
x <- 1:20
y <- cumsum(rnorm(20, mean = 5, sd = 3))
kategorien <- sample(c("A", "B", "C"), 20, replace = TRUE)

# Datenframe erstellen
df <- data.frame(x = x, y = y, kategorie = kategorien)
print("Generierte Daten:")
print(head(df, 10))

# Einfache Statistiken
cat("\n--- Statistiken ---\n")
cat("Mittelwert y:", mean(df$y), "\n")
cat("Standardabweichung y:", sd(df$y), "\n")
cat("Korrelation x-y:", cor(df$x, df$y), "\n")

# Häufigkeitstabelle
cat("\nKategorie-Verteilung:\n")
print(table(df$kategorie))

# ASCII Plot (funktioniert überall)
cat("\nASCII Trend:\n")
normalisiert <- round((df$y - min(df$y)) / (max(df$y) - min(df$y)) * 20)
for (i in seq_along(normalisiert)) {
  cat(sprintf("%2d |%s*\n", i, strrep("-", normalisiert[i])))
}
