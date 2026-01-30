<|ref|>sub_title<|/ref|><|det|>[[21, 31, 449, 87]]<|/det|>
# Lineare Gleichungssysteme 

<|ref|>text<|/ref|><|det|>[[21, 93, 254, 129]]<|/det|>
Ermittlung der Lösung 

<|ref|>text<|/ref|><|det|>[[21, 179, 978, 262]]<|/det|>
Im Falle der Existenz einer Lösung steht am Ende des Gauß-Algorithmus ein äquivalentes System der Form 

<|ref|>equation<|/ref|><|det|>[[79, 296, 928, 550]]<|/det|>
\[
\begin{bmatrix}
\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \cdots & \tilde{a}_{1,r} & \tilde{a}_{1,r+1} & \cdots & \tilde{a}_{1,n} \\
0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \cdots & \tilde{a}_{2,r} & \tilde{a}_{2,r+1} & \cdots & \tilde{a}_{2,n} \\
0 & 0 & \tilde{a}_{3,3} & \cdots & \tilde{a}_{3,r} & \tilde{a}_{3,r+1} & \cdots & \tilde{a}_{3,n} \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & \tilde{a}_{r,r} & \tilde{a}_{r,r+1} & \cdots & \tilde{a}_{r,n}
\end{bmatrix}
\begin{bmatrix}
x_1 \\
x_2 \\
\vdots \\
x_n
\end{bmatrix}
=
\begin{bmatrix}
b_1 \\
b_2 \\
b_3 \\
\vdots \\
b_r
\end{bmatrix}
.\]

<|ref|>text<|/ref|><|det|>[[21, 579, 978, 671]]<|/det|>
Die Variablen \(x_{r+1}, \ldots, x_n\) können als Parameter frei gewählt werden (\(x_{r+1} = \lambda_{r+1}, \ldots, x_n = \lambda_n\)). 

<|ref|>text<|/ref|><|det|>[[21, 689, 978, 773]]<|/det|>
Die anderen Variablen \(x_r, x_{r-1}, \ldots, x_1\) lassen sich dann bestimmen, indem man die Gleichungen von unten her sukzessive auflöst. 

<|ref|>text<|/ref|><|det|>[[21, 794, 814, 837]]<|/det|>
**Achtung:** Ummumerierungen muss man natürlich berücksichtigen!