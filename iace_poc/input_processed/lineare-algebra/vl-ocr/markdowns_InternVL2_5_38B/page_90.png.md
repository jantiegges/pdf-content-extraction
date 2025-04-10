```markdown
# Invertierbare Matrizen
## Berechnung der Inversen

Im allgemeinen Fall muss man die Matrixgleichung \( AX = I_n \) lösen, oder eben sämtliche LGS

\[ A\vec{x} = \vec{e}_i \quad (i = 1, \ldots, n). \]

Für diese Aufgabe bietet sich der auf Folie 165 ff behandelte Gauß-Jordan-Algorithmus an.

\[
\begin{array}{c|c}
A & I_n \\
\hline
\vdots & \vdots \\
I_n & A^{-1}
\end{array}
\]

Man berechne die Inversen von

\[ A = \begin{bmatrix} 1 & 23 \\ 0 & 42 \end{bmatrix} \quad \text{und} \quad B = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 3 & 0 \\ 3 & 4 & 1 \end{bmatrix}. \]
```

[image-1:Slide showing the calculation of the inverse of matrices using the Gauß-Jordan algorithm]
``` ```