### Matrizen und lineare Abbildungen
#### Matrizenmultiplikation

**Definition 3.11**

Für $ A = [a_{i,j}] \in \mathbb{K}^{m \times n} $ und $ B = [b_{i,j}] \in \mathbb{K}^{n \times p} $ ist das Produkt $ C = A \cdot B = [c_{i,j}] \in \mathbb{K}^{m \times p} $ definiert durch

$$
c_{i,j} = \sum_{k=1}^{n} a_{i,k} b_{k,j} \quad (i = 1, 2, \ldots, m \quad \text{und} \quad j = 1, 2, \ldots, p).
$$

**Anmerkung:** Das Produkt $ C = AB $ ist nur dann erklärt, wenn $ A $ so viele Spalten wie $ B $ Zeilen hat. In diesem Fall übernimmt das Ergebnis $ C $ die Zeilenanzahl von $ A $ und die Spaltenanzahl von $ B $, symbolisch:

$$
\begin{bmatrix}
A
\end{bmatrix}
\cdot
\begin{bmatrix}
B
\end{bmatrix}
=
\begin{bmatrix}
C
\end{bmatrix}
$$

![image-0](../image_crops/page_37.png/image_0.png)
[image-0: Matrixmultiplikationsschema mit Beschriftungen für $ A $, $ B $ und $ C $]