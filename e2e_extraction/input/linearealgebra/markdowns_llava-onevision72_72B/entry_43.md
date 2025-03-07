# Entry 43

# Matrizen und lineare Abbildungen

## Kern und Bild einer Matrix

Zu einer gegebenen Matrix \( A \in \mathbb{K}^{m \times n} \) (bzw. der zugeordneten linearen Abbildung) heißt:

- \( N(A) := \{ \vec{x} \in \mathbb{K}^n : A\vec{x} = \vec{0} \} \subseteq \mathbb{K}^n \) Nullraum oder Kern von \( A \).
- \( R(A) := \{ \vec{y} \in \mathbb{K}^m : \vec{y} = A\vec{x}, \vec{x} \in \mathbb{K}^n \} \subseteq \mathbb{K}^m \) das Bild von \( A \) (entspricht dem Wertebereich im beschränkten Sinne).

Aufgrund der Linearität bestehen sowohl \( N(A) \) als auch \( R(A) \) eine spezielle Struktur.

### Satz 3.16

Sei \( A \in \mathbb{K}^{m \times n} \). Dann gilt:
- \( N(A) \) ist ein Unterraum von \( \mathbb{K}^n \).
- \( R(A) \) ist ein Unterraum von \( \mathbb{K}^m \).
- Es gilt \( \dim N(A) + \dim R(A) = n \).
- \( \dim N(A) \) heißt Defekt von \( A \) und \( \dim R(A) \) heißt Rang von \( A \).

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
144 / 303