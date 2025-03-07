# Entry 38

# Matrizen und lineare Abbildungen
## Matrix-Vektor-Multiplikation

Ein Spezialfall der Matrizenmultiplikation ist die Multiplikation von Matrix und Vektor.

Für \( A = [a_{i,j}] \in \mathbb{K}^{m \times n} \) und \( x \in \mathbb{K}^n \) ist \( y = Ax \) definiert durch

\[
y_i = \sum_{j=1}^n a_{i,j} x_j \quad (i = 1,2,\ldots,m)
\]

Somit ist \( y = Ax = \sum_{j=1}^n x_j a_j \) eine Linearkombination der Spalten \( a_j \) von \( A \):

\[
y = \begin{bmatrix}
a_1 & a_2 & \cdots & a_n
\end{bmatrix}
\begin{bmatrix}
x_1 \\
x_2 \\
\vdots \\
x_n
\end{bmatrix}
= x_1 a_1 + x_2 a_2 + \cdots + x_n a_n
\]

[Image: A matrix \( A \) with columns \( a_1, a_2, \ldots, a_n \) and a vector \( x \) with components \( x_1, x_2, \ldots, x_n \). The product \( y = Ax \) is shown as a linear combination of the columns of \( A \) weighted by the components of \( x \).]