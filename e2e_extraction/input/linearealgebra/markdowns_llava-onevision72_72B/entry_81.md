# Entry 81

# Determinanten
## Rechenregeln

### Satz 3.21
Für \( A = [a_{ij}] \in \mathbb{K}^{n \times n} \) und \(\lambda \in \mathbb{K}\) gelten:

- Multipliziert man eine Spalte von \( A \) mit \(\lambda\), so multipliziert sich auch die Determinante mit \(\lambda\).

\[
\begin{vmatrix}
a_{1,1} & \cdots & a_{1,j} & \cdots & a_{1,n} \\
\vdots & \ddots & \vdots & \ddots & \vdots \\
a_{i,1} & \cdots & a_{i,j} & \cdots & a_{i,n} \\
\vdots & \ddots & \vdots & \ddots & \vdots \\
a_{n,1} & \cdots & a_{n,j} & \cdots & a_{n,n}
\end{vmatrix}
= \lambda \begin{vmatrix}
a_{1,1} & \cdots & a_{1,j} & \cdots & a_{1,n} \\
\vdots & \ddots & \vdots & \ddots & \vdots \\
a_{i,1} & \cdots & \lambda a_{i,j} & \cdots & a_{i,n} \\
\vdots & \ddots & \vdots & \ddots & \vdots \\
a_{n,1} & \cdots & a_{n,j} & \cdots & a_{n,n}
\end{vmatrix}
\]

- Die Determinante einer Matrix \( A \) ändert sich nicht, wenn man zu einer Spalte das Vielfache einer anderen Spalte addiert.

- Vorteil: Man kann in einer quadratischen Matrix zwei Spalten austauschen, so multipliziert sich die Determinante mit \(-1\).

---

**Oliver Ernst (Numerische Mathematik)**
**Mathematik I**
**Wintersemester 2015/16**
**178 / 303**