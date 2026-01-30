<|ref|>sub_title<|/ref|><|det|>[[21, 29, 565, 85]]<|/det|>
# Matrizen und lineare Abbildungen 

<|ref|>text<|/ref|><|det|>[[21, 93, 317, 127]]<|/det|>
## Matrix-Vektor-Multiplikation 

<|ref|>text<|/ref|><|det|>[[25, 179, 981, 261]]<|/det|>
Ein Spezialfall der Matrizenmultiplikation ist die Multiplikation von Matrix und Vektor. 

<|ref|>text<|/ref|><|det|>[[25, 283, 760, 328]]<|/det|>
Für \(A = [a_{i,j}] \in \mathbb{K}^{m \times n}\) und \(\vec{x} \in \mathbb{K}^n\) ist \(\vec{y} = A\vec{x}\) definiert durch 

<|ref|>equation<|/ref|><|det|>[[284, 366, 720, 479]]<|/det|>
\[y_i = \sum_{j=1}^{n} a_{i,j} x_j \quad (i = 1, 2, \dots, m).\]

<|ref|>text<|/ref|><|det|>[[25, 515, 931, 565]]<|/det|>
Somit ist \(\vec{y} = A\vec{x} = \sum_{j=1}^{n} x_j \vec{a}_j\) eine Linearkombination der Spalten \(\vec{a}_j\) von \(A\): 

<|ref|>equation<|/ref|><|det|>[[67, 594, 944, 831]]<|/det|>
\[
\begin{bmatrix}
\vec{y} \\
\vec{a}_1 \\
\vec{a}_2 \\
\vdots \\
\vec{a}_n
\end{bmatrix}
=
\begin{bmatrix}
\vec{a}_1 \\
\vec{a}_2 \\
\vdots \\
\vec{a}_n
\end{bmatrix}
\begin{bmatrix}
x_1 \\
x_2 \\
\vdots \\
x_n
\end{bmatrix}
=
x_1
\begin{bmatrix}
\vec{a}_1 \\
\vec{a}_2 \\
\vdots \\
\vec{a}_n
\end{bmatrix}
+ x_2
\begin{bmatrix}
\vec{a}_2 \\
\vdots \\
\vec{a}_n
\end{bmatrix}
+ \dots + x_n
\begin{bmatrix}
\vec{a}_n \\
\vdots \\
\vec{a}_n
\end{bmatrix}.
\]