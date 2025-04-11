## Determinanten
### Geometrische Interpretation

Sei $A \in \mathbb{R}^{n \times n}$ und $\text{vol}(S)$ das $n$-dimensionale Volumen* einer geeigneten** Punktmenge $S$. Dann ist das Volumen des Bildes $f(S)$ unter $f(\vec{x}) = A\vec{x}$ gegeben durch

$$
\text{vol}(f(S)) = |\det(A)| \cdot \text{vol}(S).
$$

Determinanten können also als Flächen- oder Volumenverzerrungsfaktor interpretiert werden:

![image-1](../image_crops/page_86.png/image_1.png)
[image-1: Ein Diagramm, das die Transformation eines Einheitsquadrats durch eine lineare Abbildung zeigt. Links ist das Einheitsquadrat mit den Basisvektoren $\vec{e}_1$ und $\vec{e}_2$, rechts ist das transformierte Parallelogramm mit den Vektoren $A\vec{e}_1$ und $A\vec{e}_2$. Die Fläche des Parallelogramms ist proportional zum Betrag der Determinante von $A$.]

* in 2D ist das eine Fläche, in 3D das gewohnte Volumen
** "Geeignet" lässt sich im Rahmen der Maßtheorie sauber definieren. Gängige geometrische Objekte machen i. d. R. kein Problem.