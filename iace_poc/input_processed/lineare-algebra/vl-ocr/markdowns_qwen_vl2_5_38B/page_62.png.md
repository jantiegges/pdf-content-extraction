## Lineare Gleichungssysteme
### Gauß-Algorithmus

Beim Gauß-Algorithmus wird das LGS $ A \vec{x} = \vec{b} $ in ein äquivalentes System $ \tilde{A} \vec{x} = \tilde{\vec{b}} $ mit einer Matrix $ [\tilde{A} \mid \tilde{\vec{b}}] $ in Trapezform überführt:

$$
\left[
\begin{array}{ccccccc|c}
\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \dots & \tilde{a}_{1,r} & \tilde{a}_{1,r+1} & \dots & \tilde{a}_{1,n} \\
0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \dots & \tilde{a}_{2,r} & \tilde{a}_{2,r+1} & \dots & \tilde{a}_{2,n} \\
0 & 0 & \tilde{a}_{3,3} & \dots & \tilde{a}_{3,r} & \tilde{a}_{3,r+1} & \dots & \tilde{a}_{3,n} \\
\vdots & \vdots & \ddots & \ddots & \vdots & \vdots & & \vdots \\
0 & 0 & 0 & \dots & \tilde{a}_{r,r} & \tilde{a}_{r,r+1} & \dots & \tilde{a}_{r,n}
\end{array}
\right|
\left[
\begin{array}{c}
\tilde{b}_1 \\
\tilde{b}_2 \\
\tilde{b}_3 \\
\vdots \\
\tilde{b}_r
\end{array}
\right]
$$

mit $ \tilde{a}_{j,j} \neq 0 \, (j = 1, \dots, r) $.

Die Lösung solcher „gestaffelter“ Gleichungssysteme ist durch Rückwärtsauflösen leicht zu bestimmen.