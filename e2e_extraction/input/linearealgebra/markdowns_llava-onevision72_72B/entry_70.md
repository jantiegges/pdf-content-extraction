# Entry 70

# Lineare Gleichungssysteme
## Bestimmung der Lösung im Gauß-Jordan-Algorithmus

Fehlt in (3.4) der Block R, so ist das Gleichungssystem A^T x = b äquivalent zu
\[ I_n x = b \]
Es gibt eine eindeutige Lösung, die man direkt ablesen kann:
\[ x = b \]

Ist das Gleichungssystem äquivalent zu
\[ \begin{bmatrix} I_r & R \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = b \]
mit \( r < n \), so teilt man \( x \) in zwei Teile \( x_1 \) und \( x_2 \) mit \( x_1 \in \mathbb{R}^r \) und \( x_2 \in \mathbb{R}^{n-r} \).

Die Variablen \( x_{r+1}, \ldots, x_n \) können als Parameter frei gewählt werden. Wegen
\[ \begin{bmatrix} I_r & R \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} I_r & R \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 \\ R x_2 \end{bmatrix} = b \]
ist die Lösung von \( A^T x = b \) gegeben durch
\[ L = \{ x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} : x_2 \in \mathbb{R}^{n-r} \text{ beliebig und } x_1 = b - R x_2 \} \]

---

Oliver Ernst (Numerische Mathematik)
Mathematik I
Wintersemester 2015/16
168 / 303