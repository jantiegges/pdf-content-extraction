# Entry 39

# Matrizen und lineare Abbildungen

## Lineare Abbildungen zwischen Vektorräumen

Jede Matrix \( A \in \mathbb{K}^{m \times n} \) induziert durch die Matrix-Vektor-Multiplikation eine lineare Abbildung (die wir wieder mit \( A \) bezeichnen):
\[ A : \mathbb{K}^n \to \mathbb{K}^m, \, \vec{x} \mapsto \vec{y} = A\vec{x} \]

Der Definitionsbereich von \( A \) ist \(\mathbb{K}^n\) und der Wertebereich von \( A \) ist in \(\mathbb{K}^m\) enthalten. Es werden Vektoren auf Vektoren abgebildet.

Die Abbildung \( A \) besitzt zwei bemerkenswerte Eigenschaften:
- \( A(\vec{x}_1 + \vec{x}_2) = A\vec{x}_1 + A\vec{x}_2 \) für alle \(\vec{x}_1, \vec{x}_2 \in \mathbb{K}^n\)
- \( A(\lambda \vec{x}) = \lambda (A\vec{x}) \) für alle \(\lambda \in \mathbb{K}, \vec{x} \in \mathbb{K}^n\)

Diese beiden Eigenschaften fassen man unter dem Begriff der Linearität zusammen.