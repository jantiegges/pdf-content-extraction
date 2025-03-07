# Entry 70

```markdown
# Lineare Gleichungssysteme
## Bestimmung der Lösung im Gauss-Jordan-Algorithmus

Fehl in (3.4) der eindeutige Lösung, der man direkt ablesen kann:
\[
\vec{x} = \tilde{b}
\]

Ist das Gleichungssystem äquivalent zu \([I_r \, R]\vec{x} = \tilde{b}\) mit \(r < n\), so teilt man \(\vec{x}\) in zwei Teile \(\vec{x}^1 = [x_1, \ldots, x_r]^T\) und \(\vec{x}^2 = [x_{r+1}, \ldots, x_n]^T\). Die Variablen \(x_{r+1}, \ldots, x_n\) können als Parameter frei gewählt werden. Wegen
\[
\tilde{b} = \begin{bmatrix} I_r & R \end{bmatrix} \begin{bmatrix} \vec{x}^1 \\ \vec{x}^2 \end{bmatrix} = \vec{x}^1 + R\vec{x}^2
\]
ist die Lösung von \(A\vec{x} = \vec{b}\) gegeben durch
\[
\mathcal{L} = \left\{ \vec{x} = \begin{bmatrix} \vec{x}^1 \\ \vec{x}^2 \end{bmatrix} : \vec{x}^2 \in \mathbb{R}^{n-r} \text{ beliebig und } \vec{x}^1 = \tilde{b} - R\vec{x}^2 \right\}.
\]

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
168 / 303
```