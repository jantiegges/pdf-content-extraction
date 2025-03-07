# Entry 70

```markdown
# Lineare Gleichungssysteme
## Bestimmung der Lösung im Gauß-Jordan-Algorithmus

Fehlt in (3.4) der Block \( R \), so ist das Gleichungssystem \( A \vec{x} = \vec{b} \) äquivalent zu \( I_n \vec{x} = \vec{b} \). Es gibt eine eindeutige Lösung, die man direkt ablesen kann:
\[ \vec{x} = \vec{b} \]

Ist das Gleichungssystem äquivalent zu \( [I_r \; R] \vec{x} = \vec{b} \) mit \( r < n \), so teilt man \( \vec{x} \) in zwei Teile \( \vec{x}^1 = [x_1, \ldots, x_r]^T \) und \( \vec{x}^2 = [x_{r+1}, \ldots, x_n]^T \).

Die Variablen \( x_{r+1}, \ldots, x_n \) können als Parameter frei gewählt werden. Wegen
\[ \vec{b} = \begin{bmatrix} I_r & R \end{bmatrix} \begin{bmatrix} \vec{x}^1 \\ \vec{x}^2 \end{bmatrix} = \vec{x}^1 + R \vec{x}^2 \]

ist die Lösung von \( A \vec{x} = \vec{b} \) gegeben durch
\[ \mathcal{L} = \left\{ \vec{x} = \begin{bmatrix} \vec{x}^1 \\ \vec{x}^2 \end{bmatrix} : \vec{x}^2 \in \mathbb{R}^{n-r} \text{ beliebig und } \vec{x}^1 = \vec{b} - R \vec{x}^2 \right\} \]

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
168 / 303
```