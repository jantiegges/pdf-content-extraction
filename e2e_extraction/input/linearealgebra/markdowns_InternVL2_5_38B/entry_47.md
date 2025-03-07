# Entry 47

```markdown
# Matrizen und lineare Abbildungen
## Matrizen in Trapezform

Es gibt aber Matrizen, bei denen man den Rang sofort ablesen kann. Ein Beispiel sind Matrizen in **Trapezform**

\[ 
A = \begin{bmatrix}
a_{1,1} & a_{1,2} & a_{1,3} & \cdots & a_{1,r} & a_{1,r+1} & \cdots & a_{1,n} \\
0 & a_{2,2} & a_{2,3} & \cdots & a_{2,r} & a_{2,r+1} & \cdots & a_{2,n} \\
0 & 0 & a_{3,3} & \cdots & a_{3,r} & a_{3,r+1} & \cdots & a_{3,n} \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & a_{r,r} & a_{r,r+1} & \cdots & a_{r,n} \\
\hline
0 & 0 & 0 & \cdots & 0 & 0 & \cdots & 0 \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & 0 & 0 & \cdots & 0 \\
\end{bmatrix} \in \mathbb{K}^{m \times n},
\]

mit \( a_{j,j} \neq 0 \, (j = 1, \ldots, r) \), wobei der untere, der rechte oder beide Teile entfallen können. Der Rang solcher Matrizen ist stets gleich \( r \).

Machen Sie sich klar, warum das so ist.

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
147 / 303
```