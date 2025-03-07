# Entry 63

```markdown
# Lineare Gleichungssysteme

## Ermittlung der Lösung

Im Falle der Existenz einer Lösung steht am Ende des Gauss-Algorithmus ein aqui- valentes System der Form

\[
\begin{bmatrix}
a_{1,1} & a_{1,2} & \cdots & a_{1,n} & b_1 \\
a_{2,1} & a_{2,2} & \cdots & a_{2,n} & b_2 \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
a_{n,1} & a_{n,2} & \cdots & a_{n,n} & b_n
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
b_n
\end{bmatrix}
\]

Die Variablen \( x_1, x_2, \ldots, x_n \) können als Parameter frei gewählt werden, wobei \( x_r = x_r \).

Die andern Variablen \( x_{r+1}, \ldots, x_n \) lassen sich dann bestimmen, indem man die Gleichungen von unten nach oben durch addieren und Subtraktion von Vielfachen der Gleichungen durchführt.

Achtung: Unmöglicher Fall muss man natürlicher berücksichtigen!

Oliver Ernst (Numerische Mathematik)
Mathematik I
Wintersemester 2015/16
162 / 303
```

The slide contains a mathematical explanation of how to solve a system of linear equations using the Gauss algorithm. It describes the final form of the system after applying the algorithm and explains how to determine the values of the variables \( x_1, x_2, \ldots, x_n \) as free parameters. It also mentions that the other variables \( x_{r+1}, \ldots, x_n \) can be determined by adding and subtracting multiples of the equations. The slide concludes with a warning about an impossible case that should be considered naturally.