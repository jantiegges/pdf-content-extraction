### Lineare Gleichungssysteme
#### Symbolischer Fortgang des Gauß-Jordan-Algorithmus

$(A$ quadratisch mit vollem Rang)

$$
\begin{bmatrix}
1 & * & * & \dots & * & * & | & * \\
0 & * & * & \dots & * & * & | & * \\
0 & * & * & \dots & * & * & | & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & | & \vdots \\
0 & * & * & \dots & * & * & | & * \\
0 & * & * & \dots & * & * & | & *
\end{bmatrix}
\rightarrow
\begin{bmatrix}
1 & 0 & * & \dots & * & * & | & * \\
0 & 1 & * & \dots & * & * & | & * \\
0 & 0 & * & \dots & * & * & | & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & | & \vdots \\
0 & 0 & * & \dots & * & * & | & * \\
0 & 0 & * & \dots & * & * & | & *
\end{bmatrix}
\rightarrow \dots \rightarrow
\begin{bmatrix}
1 & 0 & 0 & \dots & 0 & 0 & | & * \\
0 & 1 & 0 & \dots & 0 & 0 & | & * \\
0 & 0 & 1 & \dots & 0 & 0 & | & * \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & | & \vdots \\
0 & 0 & 0 & \dots & 1 & 0 & | & * \\
0 & 0 & 0 & \dots & 0 & 1 & | & *
\end{bmatrix}
$$

Bei Bedarf können auch mehrere rechte Seiten parallel mitgeführt werden.