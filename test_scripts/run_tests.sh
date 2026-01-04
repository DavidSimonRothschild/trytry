#!/bin/bash
# Sinnloses Test-Script

echo "========================================"
echo "       TRYTRY TEST RUNNER"
echo "========================================"
echo ""

# Systeminfo
echo "Datum: $(date)"
echo "Benutzer: $(whoami)"
echo "Verzeichnis: $(pwd)"
echo ""

# Python Tests
echo "--- Python Scripts ---"
if command -v python3 &> /dev/null; then
    echo "Python gefunden: $(python3 --version)"
    python3 test_scripts/sinnlos.py
    echo ""
    python3 test_scripts/daten_analyse.py
else
    echo "Python nicht gefunden!"
fi

echo ""

# R Tests (optional)
echo "--- R Scripts ---"
if command -v Rscript &> /dev/null; then
    echo "R gefunden: $(Rscript --version 2>&1 | head -1)"
    Rscript test_scripts/quatsch.R
else
    echo "R nicht installiert - übersprungen"
fi

echo ""
echo "========================================"
echo "       TESTS ABGESCHLOSSEN"
echo "========================================"
