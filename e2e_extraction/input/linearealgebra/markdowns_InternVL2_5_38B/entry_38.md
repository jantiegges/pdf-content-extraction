# Entry 38

```markdown
# Matrizen und lineare Abbildungen
## Matrix-Vektor-Multiplikation

Ein Spezialfall der Matrizenmultiplikation ist die Multiplikation von Matrix und Vektor.

Für \( A = [a_{i,j}] \in \mathbb{K}^{m \times n} \) und \( \vec{x} \in \mathbb{K}^n \) ist \( \vec{y} = A \vec{x} \) definiert durch

\[ y_i = \sum_{j=1}^n a_{i,j} x_j \quad (i = 1, 2, \ldots, m). \]

Somit ist \( \vec{y} = A \vec{x} = \sum_{j=1}^n x_j \vec{a}_j \) eine Linearkombination der Spalten \( \vec{a}_j \) von \( A \):

\[ \begin{bmatrix} \vec{y} \end{bmatrix} = \begin{bmatrix} \vec{a}_1 & \vec{a}_2 & \cdots & \vec{a}_n \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix} = x_1 \begin{bmatrix} \vec{a}_1 \end{bmatrix} + x_2 \begin{bmatrix} \vec{a}_2 \end{bmatrix} + \cdots + x_n \begin{bmatrix} \vec{a}_n \end{bmatrix}. \]

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
139 / 303
```