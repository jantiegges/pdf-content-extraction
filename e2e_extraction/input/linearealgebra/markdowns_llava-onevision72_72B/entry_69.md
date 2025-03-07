# Entry 69

# Lineare Gleichungssysteme
Vorgaben im k-ten Schritt des Gauss-Jordan-Algorithmus

- Ist \(a_{k,k} = 0\), dann tausche die Zeilen (oder Spalten) wie beim Gauss-Algorithmus, so dass \(a_{k,k} \neq 0\).
- Teile nun die k-te Zeile durch \(a_{k,k}\), d.h. erzeuge eine 1 an Position \((k, k)\).
- Erzeuge unter- und oberhalb der Position \((k, k)\) in allen Zeilen Nullen durch Addition des jeweils \(-a_{i,k}\)-fachen der k-ten Zeile zur Zeile \(i\).

Wie beim Gauss-Algorithmus muss dabei überzählige Vorgaben von Variablen (Spaltenvertauschungen) sortiert werden.