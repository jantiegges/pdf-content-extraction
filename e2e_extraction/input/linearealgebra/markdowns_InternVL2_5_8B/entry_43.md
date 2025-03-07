# Entry 43

```markdown
# Matrizen und lineare Abbildungen

## Kern und Bild einer Matrix

Zu einer gegebenen Matrix \( A \in \mathbb{K}^{m \times n} \) (bzw. der zugeordneten linearen Abbildung) heißt:

- \( \mathcal{N}(A) := \{ \vec{x} \in \mathbb{K}^n : A \vec{x} = \vec{0} \} \subseteq \mathbb{K}^n \) das **Nullraum oder Kern von \( A \)**.
- \( \mathcal{R}(A) := \{ \vec{y} \in \mathbb{K}^m : \exists \vec{x} \in \mathbb{K}^n \text{ mit } A \vec{x} = \vec{y} \} \) das Bild von \( A \) (entspricht dem Wertebereich).

Aufgrund der Linearity besitzen sowohl \( \mathcal{N}(A) \) als auch \( \mathcal{R}(A) \) eine spezielle Struktur:

---

### Satz 3.16

Sei \( A \in \mathbb{K}^{m \times n} \). \( \mathcal{N}(A) \) ist ein Unterraum von \( \mathbb{K}^n \). \( \mathcal{R}(A) \) ist ein Unterraum von \( \mathbb{K}^m \). Es gilt

\[ \dim \mathcal{N}(A) + \dim \mathcal{R}(A) = n. \]

dim \( \mathcal{N}(A) \) heißt **Defekt von \( A \)** und rang \( \mathcal{R}(A) \) := dim \( \mathcal{R}(A) \) **Rang von \( A \)**.
```

![Oliver Ernst (Numerische Mathematik)](https://example.com/oliver_ernst.jpg)