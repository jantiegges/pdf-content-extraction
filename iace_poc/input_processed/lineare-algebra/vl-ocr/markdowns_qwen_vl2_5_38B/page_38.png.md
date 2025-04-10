### Matrizen und lineare Abbildungen
#### Falk-Schema für Matrizenmultiplikation

Die Matrizenmultiplikation kann mit dem Falk-Schema visuell dargestellt werden. Gegeben seien zwei Matrizen $ A $ und $ B $, wobei $ A $ eine $ m \times n $-Matrix und $ B $ eine $ n \times p $-Matrix ist. Das Ergebnis der Multiplikation $ C = A \cdot B $ ist eine $ m \times p $-Matrix, wobei jedes Element $ c_{i,j} $ von $ C $ durch die folgende Formel berechnet wird:

$$
c_{i,j} = \sum_{k=1}^{n} a_{i,k} \cdot b_{k,j}
$$

Das Falk-Schema zeigt die Multiplikation visuell:

$$
\begin{array}{c|cccc|cccc}
 & b_{1,1} & \cdots & b_{1,j} & \cdots & b_{1,p} \\
 & b_{2,1} & \cdots & b_{2,j} & \cdots & b_{2,p} \\
 & \vdots & & \vdots & & \vdots \\
 & b_{n,1} & \cdots & b_{n,j} & \cdots & b_{n,p} \\
\hline
a_{1,1} & a_{1,2} & \cdots & \cdots & a_{1,n} & c_{1,1} & \cdots & c_{1,j} & \cdots & c_{1,p} \\
\vdots & & & & & \vdots & & \vdots & & \vdots \\
\boxed{a_{i,1}} & \boxed{a_{i,2}} & \cdots & \cdots & \boxed{a_{i,n}} & \boxed{c_{i,1}} & \cdots & \boxed{c_{i,j}} & \cdots & \boxed{c_{i,p}} \\
\vdots & & & & & \vdots & & \vdots & & \vdots \\
a_{m,1} & a_{m,2} & \cdots & \cdots & a_{m,n} & c_{m,1} & \cdots & c_{m,j} & \cdots & c_{m,p} \\
\end{array}
$$

In diesem Schema:

- Die Matrix $ A $ ist links positioniert.
- Die Matrix $ B $ ist oben positioniert.
- Die resultierende Matrix $ C $ ist rechts unten positioniert.
- Jedes Element $ c_{i,j} $ von $ C $ wird durch die Multiplikation der $ i $-ten Zeile von $ A $ mit der $ j $-ten Spalte von $ B $ berechnet.

Das Falk-Schema hilft, die Struktur und den Prozess der Matrizenmultiplikation zu visualisieren.