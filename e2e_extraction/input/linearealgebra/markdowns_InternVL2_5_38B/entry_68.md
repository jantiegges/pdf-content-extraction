# Entry 68

```markdown
# Lineare Gleichungssysteme
## Symbolischer Fortgang des Gauß-Jordan-Algorithmus

### (A quadratisch mit vollem Rang)

\[
\begin{bmatrix}
1 & * & * & \cdots & * & * \\
0 & * & * & \cdots & * & * \\
0 & * & * & \cdots & * & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & * & * & \cdots & * & * \\
0 & * & * & \cdots & * & * \\
\end{bmatrix}
\rightarrow
\begin{bmatrix}
1 & 0 & * & \cdots & * & * \\
0 & 1 & * & \cdots & * & * \\
0 & 0 & * & \cdots & * & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & * & \cdots & * & * \\
0 & 0 & * & \cdots & * & * \\
\end{bmatrix}
\rightarrow
\begin{bmatrix}
1 & 0 & 0 & \cdots & 0 & * \\
0 & 1 & 0 & \cdots & 0 & * \\
0 & 0 & 1 & \cdots & 0 & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 1 & * \\
0 & 0 & 0 & \cdots & 0 & * \\
\end{bmatrix}
\]

Bei Bedarf können auch mehrere rechte Seiten parallel mitgeführt werden.

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
166 / 303
```