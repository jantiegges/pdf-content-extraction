# Entry 63

```markdown
# Lineare Gleichungssysteme
## Ermittlung der Lösung

Im Falle der Existenz einer Lösung steht am Ende des Gauss-Algorithmus ein äquivalentes System der Form

\[
\begin{bmatrix}
a_{1,1} & a_{1,2} & \cdots & a_{1,n} \\
0 & a_{2,2} & \cdots & a_{2,n} \\
0 & 0 & \cdots & a_{3,n} \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & a_{r,n}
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
\vdots \\
b_r
\end{bmatrix}
\]

Die Variablen \( x_{r+1}, \ldots, x_n \) können als Parameter frei gewählt werden (\( x_{r+1} = \lambda_{r+1}, \ldots, x_n = \lambda_n \)).

Die anderen Variablen \( x_r, x_{r-1}, \ldots, x_1 \) lassen sich dann sukzessive auflosten.

**Achtung:** Umnummernierungen müssen natürlich berücksichtigt werden!

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
162 / 303
```