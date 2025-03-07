# Entry 41

# Matrizen und lineare Abbildungen

## Lineare Abbildungen von $\mathbb{K}^n$ nach $\mathbb{K}^m$

Auf Seite 140 haben wir bereits bestätigt, dass Abbildungen der Form
$$A : \mathbb{K}^n \rightarrow \mathbb{K}^m, \quad \vec{x} \mapsto A\vec{x}$$
linear sind.

Es stellt sich nun heraus, dass jede lineare Abbildung von $\mathbb{K}^n$ nach $\mathbb{K}^m$ in dieser Form geschrieben lassen.

## Satz 3.15

Sei $f : \mathbb{K}^n \rightarrow \mathbb{K}^m$ eine lineare Abbildung. Dann existiert eine eindeutig bestimmte Matrix $A \in \mathbb{K}^{m \times n}$, so dass
$$f(\vec{x}) = A\vec{x} \quad \text{für alle} \quad \vec{x} \in \mathbb{K}^n$$
In den Spalten $\vec{a}_j$ von $A$ stehen dabei die Bilder der Einheitsvektoren $\vec{e}_j$, d. h.
$$\vec{a}_j = A\vec{e}_j \quad (j = 1, \ldots, n)$$

[Image: A matrix representation of a linear transformation from $\mathbb{K}^n$ to $\mathbb{K}^m$]