<|ref|>sub_title<|/ref|><|det|>[[21, 31, 448, 87]]<|/det|>
# Lineare Gleichungssysteme 

<|ref|>text<|/ref|><|det|>[[21, 93, 212, 125]]<|/det|>
Gauß-Algorithmus 

<|ref|>text<|/ref|><|det|>[[25, 170, 981, 280]]<|/det|>
Beim Gauß-Algorithmus wird das LGS \(\vec{A}\vec{x} = \vec{b}\) in ein äquivalentes System \(\tilde{A}\tilde{x} = \tilde{\vec{b}}\) mit einer Matrix \([\tilde{A} | \tilde{\vec{b}}]\) in Trapezform überführt: 

<|ref|>equation<|/ref|><|det|>[[169, 315, 833, 576]]<|/det|>
\[
\begin{bmatrix}
\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \cdots & \tilde{a}_{1,r} & \tilde{a}_{1,r+1} & \cdots & \tilde{a}_{1,n} \\
0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \cdots & \tilde{a}_{2,r} & \tilde{a}_{2,r+1} & \cdots & \tilde{a}_{2,n} \\
0 & 0 & \tilde{a}_{3,3} & \cdots & \tilde{a}_{3,r} & \tilde{a}_{3,r+1} & \cdots & \tilde{a}_{3,n} \\
\vdots & \vdots & \ddots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & \tilde{a}_{r,r} & \tilde{a}_{r,r+1} & \cdots & \tilde{a}_{r,n}
\end{bmatrix}
\begin{bmatrix}
\tilde{b}_{1} \\
\tilde{b}_{2} \\
\tilde{b}_{3} \\
\vdots \\
\tilde{b}_{r}
\end{bmatrix}
\]

<|ref|>text<|/ref|><|det|>[[25, 610, 343, 653]]<|/det|>
mit \(\tilde{a}_{j,j} \neq 0\) (\(j = 1, \ldots, r\)). 

<|ref|>text<|/ref|><|det|>[[25, 671, 978, 753]]<|/det|>
Die Lösung solcher „gestaffelter“ Gleichungssysteme ist durch Rückwärtsauflösen leicht zu bestimmen.