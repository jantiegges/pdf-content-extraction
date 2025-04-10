```markdown
# Matrizen und lineare Abbildungen
## Matrizenmultiplikation

**Definition 3.11**

Für \( A = [a_{i,j}] \in \mathbb{K}^{m \times n} \) und \( B = [b_{i,j}] \in \mathbb{K}^{n \times p} \) ist das Produkt

\[ C = A \cdot B = [c_{i,j}] \in \mathbb{K}^{m \times p} \]

definiert durch

\[ c_{i,j} = \sum_{k=1}^{n} a_{i,k} b_{k,j} \quad (i = 1, 2, \ldots, m \text{ und } j = 1, 2, \ldots, p). \]

**Anmerkung:** Das Produkt \( C = AB \) ist nur dann erklärt, wenn \( A \) so viele Spalten wie \( B \) Zeilen hat. In diesem Fall übernimmt das Ergebnis \( C \) die Zeilenanzahl von \( A \) und die Spaltenanzahl von \( B \), symbolisch:

\[ \begin{array}{c}
\underbrace{\left[ \begin{array}{c} A \end{array} \right]}_{0} \cdot \underbrace{\left[ \begin{array}{c} B \end{array} \right]}_{1} = \underbrace{\left[ \begin{array}{c} C \end{array} \right]}_{2}
\end{array} \]

[image-0:Matrix A with blue border]
[image-1:Matrix B with red border]
[image-2:Matrix C with green border]
```

image-0, image-1, image-2