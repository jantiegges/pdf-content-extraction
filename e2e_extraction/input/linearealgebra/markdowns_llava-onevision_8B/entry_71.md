# Entry 71

```markdown
# Lineare Gleichungssysteme

## Gauß- vs. Gauß-Jordan-Verfahren

Ob man ein LGS mittels Gauß- oder Gauß-Jordan-Verfahren löst, ist letzlich Ge- schmakssache.

Beim Gauß-Jordan-Verfahren spart man das Rückwärtsersetzen, muss aber eine hohere Anzahl elementare Umformungen in Kaufnehmen.

Begonnen wird mit Gauß-Jordan, wenn es um die Lösung mehrerer LGS mit gleicher Koeffizientenmatrix \( A \in \mathbb{R}^{n \times n} \), rang(A) = n, und verschobenen rechten Seiten geht.

\[
A = \begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{n1} & a_{n2} & \cdots & a_{nn}
\end{bmatrix}
\]

\[
A = \begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} & b_1 \\
a_{21} & a_{22} & \cdots & a_{2n} & b_2 \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
a_{n1} & a_{n2} & \cdots & a_{nn} & b_n
\end{bmatrix}
\]

Dieser Aufgabe ist gleichbedeutend mit der Lösung der Matrixgleichung

\[
AX = B,
\]

wobei X ∈ \(\mathbb{R}^{n \times 1}\) gesucht ist, und B ∈ \(\mathbb{R}^{n \times 1}\) als Spaltenvektoren der rechten Seiten enthalten.

---

## Quelle: 

Oliver Ernst (Numerische Mathematik)
Mathematik I
Wintersemester 2015/16
169 / 303
```

Please note that the LaTeX code is provided for the mathematical expressions, but the actual slide content is in German and includes text and bullet points. The Markdown format is used here to represent the structure of the slide.