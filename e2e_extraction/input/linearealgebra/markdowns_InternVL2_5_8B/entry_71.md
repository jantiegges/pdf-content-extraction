# Entry 71

```markdown
# Lineare Gleichungssysteme

## Gauß- vs. Gauß-Jordan-Verfahren

Ob man ein LGS mit Gauß- oder Gauß-Jordan-Verfahren löst, letztlich Ge-schmackssache.

Beim Gauß-Jordan-Verfahren spart man das Rückwärtseinsatzzen, muss aber eine höhere Anzahl elementarer Umformungen in Kauf nehmen.

Besonders vorteilhaft ist Gauß-Jordan, wenn um die Lösung mehrerer LGS mit gleicher Koeffizientenmatrix \( A \in \mathbb{R}^{n \times n} \), rang(A) = n, und verschiedenen rechten Seiten geht:

\[ A \vec{x} = \vec{b}_1, \quad A \vec{x} = \vec{b}_2, \quad \ldots, \quad A \vec{x} = \vec{b}_l \]

Diese Aufgabe ist gleichbedeutend mit der Lösung der Matrixgleichung

\[ AX = B, \]

wo \( X \in \mathbb{R}^{n \times l} \) gesucht ist, und \( B \in \mathbb{R}^{n \times l} \) als Spalten gerade die rechten Seiten \(\vec{b}_i \) enthält.
```

![Oliver Ernst (Numerische Mathematik)](https://example.com/oliver_ernst_photo.jpg)

Mathematik I

Wintersemester 2015/16

169 / 303
```