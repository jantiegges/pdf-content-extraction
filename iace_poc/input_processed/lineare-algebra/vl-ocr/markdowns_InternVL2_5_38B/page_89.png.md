```markdown
# Invertierbare Matrizen
## Berechnung der Inversen

Die Inverse einer invertierbaren \(2 \times 2\)-Matrix

\[ A = \begin{bmatrix} a_{1,1} & a_{1,2} \\ a_{2,1} & a_{2,2} \end{bmatrix} \]

kann man explizit angeben:

\[ A^{-1} = \frac{1}{\det(A)} \begin{bmatrix} a_{2,2} & -a_{1,2} \\ -a_{2,1} & a_{1,1} \end{bmatrix} = \frac{1}{a_{1,1}a_{2,2} - a_{1,2}a_{2,1}} \begin{bmatrix} a_{2,2} & -a_{1,2} \\ -a_{2,1} & a_{1,1} \end{bmatrix}. \]

Für \( n \geq 3 \) existieren zwar auch Formeln, diese sind jedoch sperrig und kaum in Gebrauch.

Bestätigen Sie obige Formel durch Nachrechnen.
```

[image-1:Slide on Invertible Matrices and Calculation of the Inverse]
```markdown
Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
185 / 303
```