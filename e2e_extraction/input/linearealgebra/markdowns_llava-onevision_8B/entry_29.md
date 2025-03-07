# Entry 29

```markdown
# Matrizen und lineare Abbildungen

## Transposition

### Definition
- Ist $A \in \mathbb{K}^{m \times n}$, dann heißt $A^T \in \mathbb{K}^{n \times m}$.

### Transponierte Matrix
- $A^T := [a_{ji}] \in \mathbb{K}^{n \times m}$.

### Eigenschaften der Transponierten Matrix
- Die Transponierte von $A$ ist die Matrix, die sich aus $A$ ergibt, indem man die Zeilen von $A$ zu Spalten von $A^T$ und die Spalten von $A$ zu Zeilen von $A^T$ umkehrt.

### Beispiel
- Sei $A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{pmatrix}$.
- Dann gilt $A^T = \begin{pmatrix} a_{11} & a_{21} & \cdots & a_{m1} \\ a_{12} & a_{22} & \cdots & a_{m2} \\ \vdots & \vdots & \ddots & \vdots \\ a_{1n} & a_{2n} & \cdots & a_{mn} \end{pmatrix}$.

### Komplexität
- Für eine komplexe Matrix $A = [a_{ij}] \in \mathbb{C}^{m \times n}$ definiert man die Konjugierte Transponierte von $A$ als $A^H := A^T = [a_{ji}^*] \in \mathbb{C}^{n \times m}$.

### Identität
- Hat $A$ reelle Einträge, so gilt $A^T = A^H$.

### Quelle
- Oliver Ernst (Numerische Mathematik)
- Mathematik I
- Wintersemester 2015/16
- 131 / 303
```

[Image: The slide is a presentation slide with a dark green header and a white background. The text is in German, and there are mathematical equations and examples presented in a clear, educational format. The slide is part of a lecture on linear algebra, specifically focusing on matrix transposition and its properties. The slide is numbered 131 out of 303 in a series. The source of the content is cited as "Oliver Ernst (Numerische Mathematik) Mathematik I Wintersemester 2015/16".]