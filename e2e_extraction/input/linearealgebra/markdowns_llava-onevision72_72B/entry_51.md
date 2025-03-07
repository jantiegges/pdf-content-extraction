# Entry 51

# Lineare Gleichungssysteme
## Lösbarkeit linearer Gleichungssysteme

Ein homogenes System besteht immer (mindenstens) eine Lösung, nämlich \(\vec{x} = 0\). Die Lösungsmenge von \(A\vec{x} = 0\) ist gerade der Kern \(N(A)\) von \(A\).

Bei inhomogenen Systemen ist die Lösche komplizierter. Wir beginnen mit folgendem Satz:

### Satz 3.1.18
Ist \(A \in \mathbb{K}^{m \times n}\) und ist \(\vec{b} \in \mathbb{R}^m\), d. h. es gibt (mindenstens) ein \(\vec{x}_0 \in \mathbb{K}^n\) mit \(A\vec{x}_0 = \vec{b}\), dann gilt:
\[
\{\vec{x} \in \mathbb{K}^n : A\vec{x} = \vec{b}\} = \{\vec{x}_0\} + N(A)
\]
\[
= \{\vec{x}_0 + \vec{y} : \vec{y} \in N(A)\}.
\]

[Image: A slide from a lecture on linear algebra, discussing the solvability of linear systems and the concept of the null space of a matrix.]