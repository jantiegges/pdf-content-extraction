# Entry 71

### Lineare Gleichungssysteme
**Gauß- vs. Gauß-Jordan-Verfahren**

Ob man ein LGS mittels Gauß- oder Gauß-Jordan-Verfahren löst, ist letztlich Geschmackssache.

Beim Gauß-Jordan-Verfahren spart man das Rückwärtssetzen, muss aber eine höhere Anzahl elementarer Umformungen in Kauf nehmen.

Besonders vorteilhaft ist Gauß-Jordan jedoch dann, wenn es um die Lösung mehrerer LGS mit gleicher Koeffizientenmatrix \( A \in \mathbb{R}^{n \times n} \), \(\text{rang}(A) = n \), und verschiedenen rechten Seiten geht:

\[ A \vec{x} = \vec{b}_1, \quad A \vec{x} = \vec{b}_2, \quad \ldots, \quad A \vec{x} = \vec{b}_\ell \]

Diese Aufgabe ist gleichbedeutend mit der Lösung der Matrixgleichung

\[ A X = B, \]

wobei \( X \in \mathbb{R}^{n \times \ell} \) gesucht ist, und \( B \in \mathbb{R}^{n \times \ell} \) als Spalten gerade die rechten Seiten \( \vec{b}_i \) enthält.

---

**Oliver Ernst (Numerische Mathematik)**

**Mathematik I**

**Wintersemester 2015/16**

**169 / 303**