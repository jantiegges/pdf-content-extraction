Lineare Gleichungssysteme

Gauß-Jordan-Algorithmus

Beim Gauß-Jordan-Algorithmus wird das LGS $A \vec{x}=\vec{b}, A \in \mathbb{K}^{m \times n}$, ebenfalls in ein äquivalentes System mit Trapezform überführt.

Allerdings führt man die Umformungen noch weiter und erzeugt schließlich eine Matrix $[\tilde{A} \mid \tilde{b}]$, in der $\tilde{A}$ folgende Blockstruktur besitzt:

$\tilde{A}=\left[I_{r} \quad R\right]=\left[\begin{array}{cccccc}1 & 0 & \ldots & 0 & * & \ldots * \\0 & 1 & \ldots & 0 & * & \ldots * \\\vdots & \vdots & \ddots & \vdots & \vdots & \vdots \\0 & 0 & \ldots & 1 & * & \ldots *\end{array}\right] .$

Dabei ist $I_{r}$ die $r$-dimensionale Einheitsmatrix und $R \in \mathbb{K}^{r \times(n-r)}$ eine beliebige Restmatrix, die auch entfallen kann

Wir wollen hier nur den Fall betrachten, dass $A \vec{x}=\vec{b}$ eindeutig lösbar ist $(r=n)$. Das Gleichungssystem wird dann in ein äquivalentes System $I_{n} \vec{x}=\tilde{b}$ überführt, dessen Lösung $\vec{x}=\tilde{b}$ direkt abgelesen werden kann.