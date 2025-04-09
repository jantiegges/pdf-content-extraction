# Invertierbare Matrizen

Berechnung der Inversen

Im allgemeinen Fall muss man die Matrixgleichung $A X=I_{n}$ lösen, oder eben sämtliche LGSe

$A \vec{x}=\vec{e}_{i} \quad(i=1, \ldots, n)$

Für diese Aufgabe bietet sich der auf Folie 165 ff behandelte Gauß-Jordan-Algorithmus an.

$\begin{array}{c|c}A & I_{n} \\\hline\vdots & \vdots \\\hline I_{n} & A^{-1}\end{array}$

Man berechne die Inversen von

$A=\left[\begin{array}{ll}1 & 23 \\ 0 & 42\end{array}\right] \quad \text { und } \quad B=\left[\begin{array}{lll}1 & 2 & 0 \\ 2 & 3 & 0 \\ 3 & 4 & 1\end{array}\right] .$