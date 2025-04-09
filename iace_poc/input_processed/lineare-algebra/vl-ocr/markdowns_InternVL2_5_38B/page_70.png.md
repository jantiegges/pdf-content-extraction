```markdown
![image-1:Illustration of the symbolic progression of the Gauss-Jordan algorithm for a quadratic matrix with full rank. The matrix is shown transforming into a row echelon form and then into a reduced row echelon form.](image-url)
```

```markdown
# Lineare Gleichungssysteme
## Symbolischer Fortgang des Gauß-Jordan-Algorithmus

(A quadratisch mit volem Rang)

\[ 
\begin{bmatrix}
1 & * & * & \cdots & * & * & | & 1 & 0 & * & \cdots & * & * \\
0 & * & * & \cdots & * & * & | & 0 & 1 & * & \cdots & * & * \\
0 & * & * & \cdots & * & * & | & 0 & 0 & * & \cdots & * & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & | & \vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & * & * & \cdots & * & * & | & 0 & 0 & * & \cdots & * & * \\
0 & * & * & \cdots & * & * & | & 0 & 0 & * & \cdots & * & *
\end{bmatrix}
\rightarrow
\begin{bmatrix}
1 & 0 & 0 & \cdots & 0 & 0 & | & * \\
0 & 1 & 0 & \cdots & 0 & 0 & | & * \\
0 & 0 & 1 & \cdots & 0 & 0 & | & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & | & \vdots \\
0 & 0 & 0 & \cdots & 1 & 0 & | & * \\
0 & 0 & 0 & \cdots & 0 & 1 & | & *
\end{bmatrix}
\]

Bei Bedarf können auch mehrere rechte Seiten parallel mitgeführt werden.
```