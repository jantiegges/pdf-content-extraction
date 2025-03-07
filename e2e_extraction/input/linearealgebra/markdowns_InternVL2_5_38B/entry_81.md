# Entry 81

```markdown
# Determinanten
## Rechenregeln

### Satz 3.21

Für \( A = [a_{i,j}] \in \mathbb{K}^{n \times n} \) und \( \lambda \in \mathbb{K} \) gelten:

- Multipliziert man eine Spalte von \( A \) mit \( \lambda \), so multipliziert sich auch die Determinante mit \( \lambda \):

  \[
  \begin{vmatrix}
  a_{1,1} & \cdots & \lambda a_{1,j} & \cdots & a_{1,n} \\
  a_{2,1} & \cdots & \lambda a_{2,j} & \cdots & a_{2,n} \\
  \vdots & \ddots & \vdots & \ddots & \vdots \\
  a_{n,1} & \cdots & \lambda a_{n,j} & \cdots & a_{n,n}
  \end{vmatrix}
  = \lambda \cdot
  \begin{vmatrix}
  a_{1,1} & \cdots & a_{1,j} & \cdots & a_{1,n} \\
  a_{2,1} & \cdots & a_{2,j} & \cdots & a_{2,n} \\
  \vdots & \ddots & \vdots & \ddots & \vdots \\
  a_{n,1} & \cdots & a_{n,j} & \cdots & a_{n,n}
  \end{vmatrix}
  \]

- Die Determinante einer Matrix \( A \) ändert sich nicht, wenn man zu einer Spalte das Vielfache einer anderen Spalte addiert.

- Vertauscht man in einer quadratischen Matrix zwei verschiedene Spalten, so multipliziert sich die Determinante mit \( -1 \).

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
178 / 303
```