# Entry 84

# Determinanten

## Determinante und Rang

Kombiniert man die letztgenannten Punkte mit den Kenntnissen über den Endzustand der Matrix \(\tilde{A}\) beim Gauß-Algorithmus, so ergibt sich wieherhin:

- Ist \(\text{rang}(\tilde{A}) = n\), so ist \(\det(\tilde{A}) \neq 0\).
- Ist \(\text{rang}(\tilde{A}) < n\), so ist \(\det(\tilde{A}) = 0\).

Dabei ist natürlich immer \(\tilde{A} \in \mathbb{K}^{n \times n}\) anzusetzen.

Das bedeutet, dass man die eindeutige Lösbarkeit eines linearen Gleichungssystems leicht mit der Determinante verifizieren kann.

## Beispiel

Seien alle \(\alpha \in \mathbb{R}\), für das LGS \(\tilde{A}\tilde{x} = \tilde{b}\) mit
\[
\tilde{A} = \begin{bmatrix}
\alpha & 0 & 0 \\
0 & 2\alpha & 1 \\
0 & 1 & 1
\end{bmatrix}
\]
und beliebigem \(\tilde{b} \in \mathbb{R}^3\) eine eindeutige Lösung bestimmt.

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
181 / 303