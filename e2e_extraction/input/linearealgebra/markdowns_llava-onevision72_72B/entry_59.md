# Entry 59

# Lineare Gleichungssysteme
## Gauß-Algorithmus

Beim Gauß-Algorithmus wird das LGS \( A\tilde{x} = \tilde{b} \) in ein äquivalentes System \( \tilde{A}x = \tilde{b} \) mit einer Matrix \(\tilde{A}\) in Trapezform überführt:

\[
\begin{bmatrix}
\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \cdots & \tilde{a}_{1,r} & \tilde{a}_{1,r+1} & \cdots & \tilde{a}_{1,n} & \tilde{b}_1 \\
0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \cdots & \tilde{a}_{2,r} & \tilde{a}_{2,r+1} & \cdots & \tilde{a}_{2,n} & \tilde{b}_2 \\
0 & 0 & \tilde{a}_{3,3} & \cdots & \tilde{a}_{3,r} & \tilde{a}_{3,r+1} & \cdots & \tilde{a}_{3,n} & \tilde{b}_3 \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & \tilde{a}_{r,r} & \tilde{a}_{r,r+1} & \cdots & \tilde{a}_{r,n} & \tilde{b}_r
\end{bmatrix}
\]

mit \(\tilde{a}_{j,j} \neq 0\) für \(j = 1, \ldots, r\).

Die Lösung solcher "gestaffelter" Gleichungssysteme ist durch Rückwärtsauflösung leicht zu bestimmen.

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
158 / 303