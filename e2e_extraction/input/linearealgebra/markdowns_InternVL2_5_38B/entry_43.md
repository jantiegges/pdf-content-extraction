# Entry 43

```markdown
# Matrizen und lineare Abbildungen

## Kern und Bild einer Matrix

Zu einer gegebenen Matrix \( A \in \mathbb{K}^{m \times n} \) (bzw. der zugeordneten linearen Abbildung) heißt

- \(\mathcal{N}(A) := \{ \vec{x} \in \mathbb{K}^n : A\vec{x} = \vec{0} \} \subseteq \mathbb{K}^n\) **Nullraum** oder **Kern** von \( A \).

- \(\mathcal{R}(A) := \{ \vec{y} = A\vec{x} \in \mathbb{K}^m : \vec{x} \in \mathbb{K}^n \} \subseteq \mathbb{K}^m\) das **Bild** von \( A \) (entspricht dem Wertebereich im bei uns gebrauchten Sinne).

Aufgrund der Linearität besitzen sowohl \(\mathcal{N}(A)\) als auch \(\mathcal{R}(A)\) eine spezielle Struktur:

### Satz 3.16

Sei \( A \in \mathbb{K}^{m \times n} \). \(\mathcal{N}(A)\) ist ein **Unterraum** von \(\mathbb{K}^n\). \(\mathcal{R}(A)\) ist ein **Unterraum** von \(\mathbb{K}^m\). Es gilt

\[ \dim \mathcal{N}(A) + \dim \mathcal{R}(A) = n. \]

\(\dim \mathcal{N}(A)\) heißt **Defekt** von \( A \) und \(\operatorname{rang}(A) := \dim \mathcal{R}(A)\) **Rang** von \( A \).

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
144 / 303
```