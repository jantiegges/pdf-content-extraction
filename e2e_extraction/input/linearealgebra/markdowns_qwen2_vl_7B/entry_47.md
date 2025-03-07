# Entry 47

Matrizen und lineare Abbildungen

Matrizen in Trapezform

Es gibt aber Matrizen, bei denen man den Rang sofort ablesen kann. Ein Beispiel sind Matrizen in Trapezform

\[
A = \left[\begin{array}{cccc|cccc|cccc}
a_{1,1} & a_{1,2} & a_{1,3} & \ldots & a_{1,r} & a_{1,r+1} & \ldots & a_{1,n} \\
0 & a_{2,2} & a_{2,3} & \ldots & a_{2,r} & a_{2,r+1} & \ldots & a_{2,n} \\
0 & 0 & a_{3,3} & \ldots & a_{3,r} & a_{3,r+1} & \ldots & a_{3,n} \\
\vdots & \vdots & \ddots & \ddots & \vdots & \vdots & & \vdots \\
0 & 0 & 0 & \ldots & a_{r,r} & a_{r,r+1} & \ldots & a_{r,n} \\
\hline
0 & 0 & 0 & \ldots & 0 & 0 & \ldots & 0 \\
\vdots & \vdots & \vdots & & \vdots & \vdots & & \vdots \\
0 & 0 & 0 & \ldots & 0 & 0 & \ldots & 0
\end{array}\right] \in \mathbb{K}^{m \times n},
\]

mit \(a_{j,j} \neq 0 (j=1,\ldots,r)\), wobei der untere, der rechte oder beide Teile entfallen können. Der Rang solcher Matrizen ist stets gleich \(r\).

Machen Sie sich klar, warum das so ist.

Oliver Ernst (Numerische Mathematik) Mathematik I Wintersemester 2015/16 147 / 303