# Entry 31

```markdown
# Matrizen und lineare Abbildungen
## Matrizenmultiplikation

### Definition 3.11
Für \( A = [a_{i,j}] \in \mathbb{K}^{m \times n} \) und \( B = [b_{i,j}] \in \mathbb{K}^{n \times p} \) ist das Produkt \( C = A \cdot B = [c_{i,j}] \in \mathbb{K}^{m \times p} \) definiert durch
\[ c_{i,j} = \sum_{k=1}^{n} a_{i,k} b_{k,j} \quad (i = 1, 2, \ldots, m \text{ und } j = 1, 2, \ldots, p). \]

**Anmerkung:** Das Produkt \( C = AB \) ist nur dann erklärt, wenn \( A \) viele Spalten wie \( B \) Zeilen hat. In diesem Fall übernimmt das Ergebnis \( C \) die Zeilenzahl von \( A \) und die Spaltenzahl von \( B \), symbolisch:
\[ A \cdot B = C \]

[image:Matrix_multiplication_diagram]
```