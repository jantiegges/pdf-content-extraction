# Entry 13

```markdown
# Vektorraum

## Lineare Unabhängigkeit

### Definition 3.5 (Lineare Unabhängigkeit)

Seien \( V \) ein \( \mathbb{K} \)-Vektorraum und \( X \subseteq V \) eine Teilmenge von \( V \). Die Vektoren aus \( X \) heißen linear unabhängig, wenn der Nullvektor nur als Linear kombination von Vektoren aus \( X \) dargestellt werden kann; d.h., wenn \( \sum_{j=1}^{k} \alpha_j x_j = 0 \) mit \( \alpha_j \in \mathbb{K} \) und \( x_j \in X \) für \( j = 1, \ldots, k \) nur für \( \alpha_j = 0 \) gilt.

### Beispiele

- \( X = \{ (1, 0), (0, 1) \} \) ist linear unabhängig, da nur \( \alpha_1 = 0 \) und \( \alpha_2 = 0 \) die Gleichung \( \alpha_1 (1, 0) + \alpha_2 (0, 1) = 0 \) erfüllen lassen.
- \( X = \{ (1, 0), (2, 0), (3, 0) \} \) ist linear abhängig, da \( (1, 0) = \frac{1}{2} (2, 0) \) gilt.

### Definition 3.6 (Lineare Abhängigkeit)

Seien \( X \) und \( Y \) zwei Mengen von Vektoren in einem \( \mathbb{K} \)-Vektorraum. Die Mengen \( X \) und \( Y \) heißen linear abhängig, wenn es eine endliche Teilmenge \( Z \) von \( Y \) gibt, sodass \( X \) als lineare kombination von \( Z \) dargestellt werden kann.

### Beispiele

- \( X = \{ (1, 0), (0, 1) \} \) und \( Y = \{ (1, 0), (2, 0), (3, 0) \} \) sind linear abhängig, da \( Y \) als lineare kombination von \( X \) dargestellt werden kann.
- \( X = \{ (1, 0), (0, 1) \} \) und \( Y = \{ (1, 0), (2, 0), (3, 0), (4, 0) \} \) sind linear unabhängig, da nur \( X \) als lineare kombination von \( Y \) dargestellt werden kann.
```

Note: The content is extracted from a presentation slide, and the formulas are represented in LaTeX format. The text is in German, and the definitions are related to linear algebra concepts.