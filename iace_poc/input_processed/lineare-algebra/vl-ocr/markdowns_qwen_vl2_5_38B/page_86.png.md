## Determinanten
### Geometrische Interpretation

Sei $A \in \mathbb{R}^{n \times n}$ und $\text{vol}(S)$ das $n$-dimensionale Volumen* einer geeigneten** Punktmenge $S$. Dann ist das Volumen des Bildes $f(S)$ unter $f(\vec{x}) = A\vec{x}$ gegeben durch

$$
\text{vol}(f(S)) = |\det(A)| \cdot \text{vol}(S).
$$

Determinanten können also als Flächen- oder Volumenverzerrungsfaktor interpretiert werden:

[Image-1: Eine Darstellung der Transformation eines Rechtecks durch eine lineare Abbildung $A$. Links ist ein Rechteck mit den Basisvektoren $\vec{e}_1$ und $\vec{e}_2$, das durch die Abbildung $A$ in ein Parallelogramm transformiert wird. Die Fläche des Parallelogramms ist das Originalvolumen multipliziert mit $|\det(A)|$.]

* in 2D ist das eine Fläche, in 3D das gewohnte Volumen
** "Geeignet" lässt sich im Rahmen der Maßtheorie sauber definieren. Gängige geometrische Objekte machen i. d. R. kein Problem.