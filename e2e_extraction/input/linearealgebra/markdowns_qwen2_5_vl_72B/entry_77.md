# Entry 77

# Determinanten

## Determinanten für $n \geq 4$

Für Determinanten mit $n \geq 4$ gehen wir induktiv vor, greifen also auf Determinanten geringerer Größe zurück.

Für $i, j \in \{1, 2, \ldots, n\}$ bezeichne $A_{i, j} \in \mathbb{K}^{(n-1) \times (n-1)}$ diejenige Matrix, die durch Streichen der Zeile $i$ und der Spalte $j$ aus $A$ entsteht.

Sei $j$ nun ein beliebiger Spaltenindex. Dann definieren wir

$\operatorname{det}(A) := \sum_{i=1}^{n} a_{i, j} (-1)^{i+j} \operatorname{det}(A_{i, j}) \tag{3.5}$

Diese Darstellung wird **Laplace-Entwicklung** nach der $j$-ten Spalte genannt.
