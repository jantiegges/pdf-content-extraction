# Entry 77

# Determinanten

## Determinanten für n ≥ 4

Für Determinanten mit n ≥ 4 gehen wir inductiv vor, greifen also auf Determinanten geringerer Größe zurück.

Für i, j ∈ {1,2,...,n} bestimmte Aij ∈ K^(n-1)×(n-1) die durch Streichen der Zeile i und der Spalte j aus A entstehen.

Sei j nun ein beliebiger Spaltenindex. Dann definieren wir

$$\det(A) := \sum_{i=1}^{n} a_{i,j}(-1)^{i+j}\det(A_{i,j}) \quad (3.5)$$

Diese Darstellung wird Laplace-Entwicklung nach der j-ten Spalte genannt.

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
175 / 303