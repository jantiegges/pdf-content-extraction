# Entry 59

```markdown
# Lineare Gleichungssysteme

## Gauß-Algorithmus

Beim Gauß-Algorithmus wird das LGS \( A\vec{x} = \vec{b} \) in ein äquivalentes System \( \tilde{A}\vec{x} = \tilde{b} \) mit einer Matrix \([\tilde{A}] \) in Trapezform überführt:

\[
\begin{bmatrix}
\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \cdots & \tilde{a}_{1,r} & \tilde{a}_{1,r+1} & \cdots & \tilde{a}_{1,n} \\
0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \cdots & \tilde{a}_{2,r} & \tilde{a}_{2,r+1} & \cdots & \tilde{a}_{2,n} \\
0 & 0 & \tilde{a}_{3,3} & \cdots & \tilde{a}_{3,r} & \tilde{a}_{3,r+1} & \cdots & \tilde{a}_{3,n} \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & \tilde{a}_{r,r} & \tilde{a}_{r,r+1} & \cdots & \tilde{a}_{r,n} \\
\end{bmatrix}
\begin{bmatrix}
\tilde{b}_{1} \\
\tilde{b}_{2} \\
\tilde{b}_{3} \\
\vdots \\
\tilde{b}_{r} \\
\end{bmatrix}
\]

mit \( \tilde{a}_{j,j} \neq 0 \) (j = 1,..., r).

Die Lösung solcher "gestaffelter" Gleichungssysteme ist durch Rückwärtsaufflösen leicht zu bestimmen.

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
158 / 303
```