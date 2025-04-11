```markdown
# Determinanten
## Geometrische Interpretation

Sei \( A \in \mathbb{R}^{n \times n} \) und \(\text{vol}(S)\) das \(n\)-dimensionale Volumen* einer geeigneten** Punktmenge \(S\). Dann ist das Volumen des Bildes \(f(S)\) unter \(f(\vec{x}) = A\vec{x}\) gegeben durch

\[
\text{vol}(f(S)) = |\det(A)| \cdot \text{vol}(S).
\]

Determinanten können also als Flächen- oder Volumenverzerrungsfaktor interpretiert werden:

![image-0](../image_crops/page_86.png/image_0.png)
[image-0: Illustration of a unit square being transformed by a matrix \(A\) into a parallelogram, showing vectors \(\vec{e}_1\), \(\vec{e}_2\), \(A\vec{e}_1\), and \(A\vec{e}_2\), with the area of the parallelogram labeled \(|\det A|\).]

\* in 2D ist das eine Fläche, in 3D das gewohnte Volumen  
\** "Geeignet" lässt sich im Rahmen der Mathematheorie sauber definieren. Gängige geometrische Objekte machen i.d.R. kein Probleme.
```