```markdown
# Vektorräume

## Vektorraumaxiome

### Definition 3.1 (Vektorraum)

Ein **K**-Vektorraum \(\mathcal{V} := (V; +, \cdot)\) besteht aus einer Menge \(V \neq \emptyset\), deren Elemente **Vektoren** genannt werden, sowie zwei Operationen: einer **(Vektor)addition** \(+ : V \times V \rightarrow V\) und einer **Skalar multiplikation** \(\cdot : \mathbb{K} \times V \rightarrow V\).

Dabei müssen folgende Regeln gelten:

1. \(\mathbf{a} + (\mathbf{b} + \mathbf{c}) = (\mathbf{a} + \mathbf{b}) + \mathbf{c}\) für alle \(\mathbf{a}, \mathbf{b}, \mathbf{c} \in V\),

2. es gibt einen Vektor \(\mathbf{0}\) mit \(\mathbf{a} + \mathbf{0} = \mathbf{a}\) für alle \(\mathbf{a} \in V\),

3. zu jedem \(\mathbf{a} \in V\) gibt es ein \(-\mathbf{a} \in V\) mit \(\mathbf{a} + (-\mathbf{a}) = \mathbf{0}\),

4. \(\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}\) für alle \(\mathbf{a}, \mathbf{b} \in V\),

5. \((\lambda \mu) \cdot \mathbf{a} = \lambda \cdot (\mu \cdot \mathbf{a})\) für alle \(\lambda, \mu \in \mathbb{K}\) und alle \(\mathbf{a} \in V\),

6. \((\lambda + \mu) \cdot \mathbf{a} = \lambda \cdot \mathbf{a} + \mu \cdot \mathbf{a}\) für alle \(\lambda, \mu \in \mathbb{K}\) und alle \(\mathbf{a} \in V\),

7. \(\lambda \cdot (\mathbf{a} + \mathbf{b}) = \lambda \cdot \mathbf{a} + \lambda \cdot \mathbf{b}\) für alle \(\lambda \in \mathbb{K}\) und alle \(\mathbf{a}, \mathbf{b} \in V\),

8. \(1 \cdot \mathbf{a}