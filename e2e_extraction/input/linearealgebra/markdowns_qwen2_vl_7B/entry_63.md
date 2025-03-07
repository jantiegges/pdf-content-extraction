# Entry 63

The slide discusses the solution of linear equation systems using the Gaussian algorithm. It states that if a solution exists, at the end of the Gaussian algorithm, an equivalent system of the form:

\[
\begin{bmatrix}
\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \ldots & \tilde{a}_{1,r} & \tilde{a}_{1,r+1} & \ldots & \tilde{a}_{1,n} \\
0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \ldots & \tilde{a}_{2,r} & \tilde{a}_{2,r+1} & \ldots & \tilde{a}_{2,n} \\
0 & 0 & \tilde{a}_{3,3} & \ldots & \tilde{a}_{3,r} & \tilde{a}_{3,r+1} & \ldots & \tilde{a}_{3,n} \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \ldots & \tilde{a}_{r,r} & \tilde{a}_{r,r+1} & \ldots & \tilde{a}_{r,n}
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

is obtained. The variables \(x_{r+1}, \ldots, x_n\) can be chosen as parameters freely (\(x_{r+1} = \lambda_{r+1}, \ldots, x_n = \lambda_n\)). The other variables \(x_r, x_{r-1}, \ldots, x_1\) can then be determined by solving the equations from the bottom up. It is important to note that renumbering must be taken into account.

The slide is from a course on Numerical Mathematics by Oliver Ernst, part of the Mathematics I course, Winter semester 2015/16, slide 162 out of 303.