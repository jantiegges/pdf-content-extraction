# Entry 51

### Lineare Gleichungssysteme
**Lösbarkeit linearer Gleichungssysteme**

Ein homogenes System besitzt immer (mindestens) eine Lösung, nämlich $\vec{x} = \vec{0}$. Die Lösungsmenge von $A\vec{x} = \vec{0}$ ist gerade der Kern $\mathcal{N}(A)$ von $A$.

Bei inhomogenen Systemen ist die Sache komplizierter. Wir beginnen mit folgendem Ergebnis:

#### Satz 3.18

Ist $A \in \mathbb{K}^{m \times n}$ und ist $\vec{b} \in \mathcal{R}(A)$, d.h. es gibt (mindestens) ein $\vec{x}_0 \in \mathbb{K}^n$ mit $A\vec{x}_0 = \vec{b}$, dann gilt

\begin{equation}
\{ \vec{x} \in \mathbb{K}^n : A\vec{x} = \vec{b} \} = \{ \vec{x}_0 \} + \mathcal{N}(A)
\end{equation}

\begin{equation}
= \{ \vec{x}_0 + \vec{y} : y \in \mathcal{N}(A) \}.
\end{equation}

Oliver Ernst (Numerische Mathematik) Mathematik I Wintersemester 2015/16 151 / 303