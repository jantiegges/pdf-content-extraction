```markdown
# Determinanten

Determinanten für \( n \leq 3 \)

Wir werden den axiomatischen Aufbau hier umgehen und für die Fälle mit \( n \leq 3 \) explizite Formeln angeben. Für \( n > 3 \) definieren wir die Determinante induktiv.

- \( n = 1 \):
  \[
  A = \begin{bmatrix} a_{1,1} \end{bmatrix}, \quad \text{det}(A) := a_{1,1}.
  \]

- \( n = 2 \):
  \[
  A = \begin{bmatrix} a_{1,1} & a_{1,2} \\ a_{2,1} & a_{2,2} \end{bmatrix}, \quad \text{det}(A) := a_{1,1}a_{2,2} - a_{1,2}a_{2,1}.
  \]

- \( n = 3 \):
  \[
  A = \begin{bmatrix} a_{1,1} & a_{1,2} & a_{1,3} \\ a_{2,1} & a_{2,2} & a_{2,3} \\ a_{3,1} & a_{3,2} & a_{3,3} \end{bmatrix},
  \]
  \[
  \text{det}(A) := a_{1,1}a_{2,2}a_{3,3} + a_{1,2}a_{2,3}a_{3,1} + a_{1,3}a_{2,1}a_{3,2} - a_{1,3}a_{2,2}a_{3,1} - a_{1,1}a_{2,3}a_{3,2} - a_{1,2}a_{2,1}a_{3,3}.
  \]

[image-1:Slide on determinants for matrices with n ≤ 3]
```

image-1