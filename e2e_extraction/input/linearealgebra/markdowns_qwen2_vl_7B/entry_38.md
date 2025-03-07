# Entry 38

Matrizen und lineare Abbildungen

Matrix-Vektor-Multiplikation

Ein Spezialfall der Matrizenmultiplikation ist die Multiplikation von Matrix und Vektor.

Für \( A = [a_{i,j}] \in \mathbb{K}^{m \times n} \) und \( \vec{x} \in \mathbb{K}^n \) ist \( \vec{y} = A \vec{x} \) definiert durch

\[ y_i = \sum_{j=1}^{n} a_{i,j} x_j \quad \quad (i = 1, 2, \ldots, m). \]

Somit ist \( \vec{y} = A \vec{x} = \sum_{j=1}^{n} x_j \vec{a}_j \) eine Linearkombination der Spalten \( \vec{a}_j \) von \( A \):

\[ \left[ \begin{array}{c} \vec{y} \end{array} \right] = \left[ \begin{array}{c|c|c|c} \vec{a}_1 & \vec{a}_2 & \ldots & \vec{a}_n \end{array} \right] \left[ \begin{array}{c} x_1 \\ x_2 \\ \vdots \\ x_n \end{array} \right] = x_1 \left[ \begin{array}{c} \vec{a}_1 \end{array} \right] + x_2 \left[ \begin{array}{c} \vec{a}_2 \end{array} \right] + \ldots + x_n \left[ \begin{array}{c} \vec{a}_n \end{array} \right]. \]

Oliver Ernst (Numerische Mathematik) Mathematik I Wintersemester 2015/16 139 / 303