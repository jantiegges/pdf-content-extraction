# Entry 54

```markdown
# Lineare Gleichungssysteme
## Lösbarkeit linearer Gleichungssysteme

Wir halten somit fest:

### Satz 3.19 (Lösbarkeit linearer Gleichungssysteme)

Es seien \( A \in \mathbb{K}^{m \times n} \) mit den Spalten \( \vec{a}_1, \vec{a}_2, \ldots, \vec{a}_n \) und \( \vec{b} \in \mathbb{K}^m \).

Das lineare Gleichungssystem \( A \vec{x} = \vec{b} \) ist genau dann lösbar, wenn

\[
\vec{b} \in \mathcal{R}(A) = \text{span}\{\vec{a}_1, \vec{a}_2, \ldots, \vec{a}_n\}.
\]

Das lineare Gleichungssystem \( A \vec{x} = \vec{b} \) ist genau dann eindeutig lösbar, wenn \( \vec{b} \in \mathcal{R}(A) \) gilt, und die Spalten \( \vec{a}_1, \vec{a}_2, \ldots, \vec{a}_n \) linear unabhängig sind:

\[
A \vec{x} = \vec{b} \text{ ist eindeutig lösbar} \iff \vec{b} \in \mathcal{R}(A) \text{ und } \text{rank}(A) = n.
\]

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
154 / 303
```