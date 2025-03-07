# Entry 77

```markdown
# Determinanten

## Determinanten für \( n \geq 4 \)

Für Determinanten mit \( n \geq 4 \) gehen wir induktiv vor, greifen also auf Determinanten geringerer Größe zurück.

Für \( i, j \in \{1, 2, \ldots, n\} \) bezeichne \( A_{i,j} \in \mathbb{K}^{(n-1) \times (n-1)} \) diejenige Matrix, die durch Streichen der Zeile \( i \) und der Spalte \( j \) aus \( A \) entsteht.

Sei \( j \) nun ein beliebiger Spaltenindex. Dann definieren wir

\[
\det(A) := \sum_{i=1}^{n} a_{i,j} (-1)^{i+j} \det(A_{i,j})
\]

Diese Darstellung wird **Laplace-Entwicklung nach der \( j \)-ten Spalte** genannt.

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
175 / 303
```