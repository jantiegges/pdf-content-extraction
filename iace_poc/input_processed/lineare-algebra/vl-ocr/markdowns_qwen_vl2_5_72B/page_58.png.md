# Lineare Gleichungssysteme

Lösbarkeit linearer Gleichungssysteme

Wir halten somit fest:

## Satz 3.19 (Lösbarkeit linearer Gleichungssysteme)

Es seien $A \in \mathbb{K}^{m \times n}$ mit den Spalten $\vec{a}_{1}, \vec{a}_{2}, \ldots, \vec{a}_{n}$ und $\vec{b} \in \mathbb{K}^{m}$.

Das lineare Gleichungssystem $A \vec{x} = \vec{b}$ ist genau dann lösbar, wenn

$\vec{b} \in \mathcal{R}(A) = \operatorname{span}\{\vec{a}_{1}, \vec{a}_{2}, \ldots, \vec{a}_{n}\}.$

Das lineare Gleichungssystem $A \vec{x} = \vec{b}$ ist genau dann eindeutig lösbar, wenn $\vec{b} \in \mathcal{R}(A)$ gilt, und die Spalten $\vec{a}_{1}, \vec{a}_{2}, \ldots, \vec{a}_{n}$ linear unabhängig sind:

$A \vec{x} = \vec{b} \text{ ist eindeutig lösbar} \iff \vec{b} \in \mathcal{R}(A) \text{ und } \operatorname{rang}(A) = n.$