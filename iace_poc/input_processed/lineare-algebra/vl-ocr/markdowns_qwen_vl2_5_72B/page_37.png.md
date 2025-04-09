# Matrizen und lineare Abbildungen

## Matrizenmultiplikation

### Definition 3.11

Für $A=\left[a_{i, j}\right] \in \mathbb{K}^{m \times n}$ und $B=\left[b_{i, j}\right] \in \mathbb{K}^{n \times p}$ ist das Produkt $C=A \cdot B=\left[c_{i, j}\right] \in \mathbb{K}^{m \times p}$ definiert durch

$c_{i, j}=\sum_{k=1}^{n} a_{i, k} b_{k, j} \quad(i=1,2, \ldots, m \text { und } j=1,2, \ldots, p)$

Anmerkung: Das Produkt $C=A B$ ist nur dann erklärt, wenn $A$ so viele Spalten wie $B$ Zeilen hat. In diesem Fall übernimmt das Ergebnis $C$ die Zeilenanzahl von $A$ und die Spaltenanzahl von $B$, symbolisch:

[image-1: A matrix multiplication diagram showing the dimensions of matrices A, B, and C]