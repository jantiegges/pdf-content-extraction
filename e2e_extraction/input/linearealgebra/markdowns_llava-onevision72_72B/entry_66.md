# Entry 66

# Lineare Gleichungssysteme
## Gauß-Jordan-Algorithmus

Beim Gauß-Jordan-Algorithmus wird das LGS $A\vec{x} = \vec{b}$, $A \in \mathbb{K}^{m \times n}$, in ein äquivalentes System mit Trapezform überführt.

Alles fällt man die Umformungen noch weiter und ergibt schlussendlich eine Matrix $[\tilde{A}|\tilde{b}]$, in der $\tilde{A}$ folgende Blockstruktur besitzt:
$$
\tilde{A} = \begin{bmatrix}
I_r & R \\
0 & 0
\end{bmatrix}
$$
Dabei ist $I_r$ die $r$-dimensionale Einheitsmatrix und $R \in \mathbb{K}^{r \times (n-r)}$ eine beliebige Restmatrix, die auch entfallen kann.

Wir wollen hier nur den Fall betrachten, dass $\tilde{A}\vec{x} = \vec{b}$ eindeutig lösbar ist ($r = n$). Das Gleichungssystem wird dann in ein äquivalentes System $I_n \vec{x} = \vec{b}$ überführt, dessen Lösung $\vec{x} = \vec{b}$ direkt abgelesen werden kann.

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
165 / 303