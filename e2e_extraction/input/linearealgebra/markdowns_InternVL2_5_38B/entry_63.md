# Entry 63

```markdown
# Lineare Gleichungssysteme
## Ermittlung der Lösung

Im Fall der Existenz einer Lösung steht am Ende des Gauß-Algorithmus ein äquivalentes System der Form

\[
\begin{bmatrix}
\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \cdots & \tilde{a}_{1,r} & \tilde{a}_{1,r+1} & \cdots & \tilde{a}_{1,n} \\
0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \cdots & \tilde{a}_{2,r} & \tilde{a}_{2,r+1} & \cdots & \tilde{a}_{2,n} \\
0 & 0 & \tilde{a}_{3,3} & \cdots & \tilde{a}_{3,r} & \tilde{a}_{3,r+1} & \cdots & \tilde{a}_{3,n} \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & \tilde{a}_{r,r} & \tilde{a}_{r,r+1} & \cdots & \tilde{a}_{r,n} \\
\end{bmatrix}
\begin{bmatrix}
x_1 \\
x_2 \\
x_3 \\
\vdots \\
x_n \\
\end{bmatrix}
=
\begin{bmatrix}
b_1 \\
b_2 \\
b_3 \\
\vdots \\
b_r \\
\end{bmatrix}
\]

Die Variablen \( x_{r+1}, \ldots, x_n \) können als Parameter frei gewählt werden (\( x_{r+1} = \lambda_{r+1}, \ldots, x_n = \lambda_n \)).

Die anderen Variablen \( x_r, x_{r-1}, \ldots, x_1 \) lassen sich dann bestimmen, indem man die Gleichungen von unten her sukzessive auflöst.

**Achtung:** Umnummierungen muss man natürlich berücksichtigen!

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
162 / 303
```