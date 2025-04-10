```markdown
# Determinanten
## Geometrische Interpretation

Sei \( A \in \mathbb{R}^{n \times n} \) und \(\text{vol}(S)\) das \(n\)-dimensionale Volumen* einer geeigneten** Punktmenge \(S\). Dann ist das Volumen des Bildes \(f(S)\) unter \(f(\vec{x}) = A\vec{x}\) gegeben durch

\[
\text{vol}(f(S)) = |\det(A)| \cdot \text{vol}(S).
\]

Determinanten können also als Flächen- oder Volumenverzerrungsfaktor interpretiert werden:

[image-1: Illustration of a 2D transformation showing a square being transformed into a parallelogram by a matrix \(A\), with vectors \(\vec{e}_1\) and \(\vec{e}_2\) transforming to \(A\vec{e}_1\) and \(A\vec{e}_2\), and the area being scaled by \(|\det A|\).]

* in 2D ist das eine Fläche, in 3D das gewöhnliche Volumen  
** "Geeignet" lässt sich im Rahmen der Mathematheorie sauber definieren. Gängige geometrische Objekte machen i.d.R. kein Probleme.
```