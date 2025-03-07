# Entry 70

# Lineare Gleichungssysteme

Bestimmung der Lösung im Gauß-Jordan-Algorithmus

Fehlt in (3.4) der Block $R$, so ist das Gleichungssystem $A \vec{x}=\vec{b}$ äquivalent zu $I_{n} \vec{x}=\vec{b}$. Es gibt eine eindeutige Lösung, die man direkt ablesen kann:

$\vec{x}=\vec{b}$

Ist das Gleichungssystem äquivalent zu $\left[\begin{array}{ll}I_{r} & R\end{array}\right] \vec{x}=\vec{b}$ mit $r<n$, so teilt man $\vec{x}$ in zwei Teile $\vec{x}^{1}=\left[x_{1}, \ldots, x_{r}\right]^{T}$ und $\vec{x}^{2}=\left[x_{r+1}, \ldots, x_{n}\right]^{T}$.

Die Variablen $x_{r+1}, \ldots, x_{n}$ können als Parameter frei gewählt werden. Wegen

$\vec{b}=\left[\begin{array}{ll}I_{r} & R\end{array}\right]\left[\begin{array}{l}\vec{x}^{1} \\ \vec{x}^{2}\end{array}\right]=\vec{x}^{1}+R \vec{x}^{2}$

ist die Lösung von $A \vec{x}=\vec{b}$ gegeben durch

$\mathscr{L}=\left\{\vec{x}=\left[\begin{array}{l}\vec{x}^{1} \\ \vec{x}^{2}\end{array}\right]: \vec{x}^{2} \in \mathbb{R}^{n-r} \text { beliebig und } \vec{x}^{1}=\vec{b}-R \vec{x}^{2}\right\} .$