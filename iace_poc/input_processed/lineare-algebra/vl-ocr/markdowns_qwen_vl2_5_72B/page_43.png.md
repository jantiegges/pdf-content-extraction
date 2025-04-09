# Matrizen und lineare Abbildungen

## Matrix-Vektor-Multiplikation

Ein Spezialfall der Matrizenmultiplikation ist die Multiplikation von Matrix und Vektor.

Für $A=\left[a_{i, j}\right] \in \mathbb{K}^{m \times n}$ und $\vec{x} \in \mathbb{K}^{n}$ ist $\vec{y}=A \vec{x}$ definiert durch

$y_{i}=\sum_{j=1}^{n} a_{i, j} x_{j} \quad(i=1,2, \ldots, m)$

Somit ist $\vec{y}=A \vec{x}=\sum_{j=1}^{n} x_{j} \vec{a}_{j}$ eine Linearkombination der Spalten $\vec{a}_{j}$ von $A$:

$\left[\begin{array}{l} \vec{y} \end{array}\right]=\left[\begin{array}{llll} \vec{a}_{1} & \vec{a}_{2} & \ldots & \vec{a}_{n} \end{array}\right]\left[\begin{array}{c} x_{1} \\ x_{2} \\ \vdots \\ x_{n} \end{array}\right]=x_{1}\left[\begin{array}{l} \vec{a}_{1} \end{array}\right]+x_{2}\left[\begin{array}{l} \vec{a}_{2} \end{array}\right]+\ldots+x_{n}\left[\begin{array}{l} \vec{a}_{n} \end{array}\right]$