# Entry 66

```markdown
# Lineare Gleichungssysteme

## Gauß-Jordan-Algoritmus

Beim Gauß-Jordan-Algoritmus wird das LGS \( A\vec{x} = \vec{b}, A \in \mathbb{K}^{m \times n}, \) auf eine trapeziforme Form überführt.

Allerdings führt man die Umformungen nicht weiter und erzeugt stattdessen eine Matrix \([A|\vec{b}],\) in der \(A\) folgende Blockstruktur besitzt:

\[
A = \begin{bmatrix}
1 & 0 & \cdots & 0 & * \\
0 & 1 & \cdots & 0 & * \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & \cdots & 1 & * \\
\end{bmatrix}
\]

Dabei ist \(I_r\), die \(r\)-dimensionale Einheitsmatrix und \(R \in \mathbb{K}^{r \times (n-r)}\) eine beliebige Restmatrix, die auch entfallen kann.

Wir werden hier nur den Fall betrachten, dass \(A\vec{x} = \vec{b}\) eine eindeutige Lösung \(\vec{x} = \vec{x}_0\) besitzt, d. h. \(\vec{x}_0\) ist die einzig mögliche Lösung.

Das Gleichungssystem wird dann in ein aquivalentes System \(I_n\vec{x} = \vec{x}_0\) überführt, dessen Lösung \(\vec{x}_0\) direkt abgelesen werden kann.

---

## Literatur

Oliver Ernst (Numerische Mathematik)

Mathematik I

Wintersemester 2015/16

165 / 303
```

Please note that the LaTeX code is provided for the mathematical expressions and the Markdown format is used for the text structure. The image is not included in the Markdown conversion as per your request.