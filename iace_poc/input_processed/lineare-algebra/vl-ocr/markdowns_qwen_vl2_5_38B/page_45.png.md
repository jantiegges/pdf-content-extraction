```markdown
# Matrizen und lineare Abbildungen
## Lineare Abbildungen zwischen Vektorräumen

Die Definition der Linearität für allgemeine Vektorräume lautet wie folgt:

### Definition 3.14 (Lineare Abbildung)

Seien $V$ und $W$ Vektorräume über $\mathbb{K}$. Eine Abbildung $f: V \to W$ heißt **linear**, wenn

- $f(\boldsymbol{x} + \boldsymbol{y}) = f(\boldsymbol{x}) + f(\boldsymbol{y}) \quad \text{für alle } \boldsymbol{x}, \boldsymbol{y} \in V$,
- $f(\lambda \boldsymbol{x}) = \lambda f(\boldsymbol{x}) \quad \text{für alle } \lambda \in \mathbb{K}, \ \boldsymbol{x} \in V$.

---

Sind folgende Abbildungen linear im Sinne von Definition 3.14:

- $f: \mathbb{R} \to \mathbb{R}, \quad f(x) = 3x$,
- $g: \mathbb{R} \to \mathbb{R}, \quad g(x) = 3x + 42$,
- $h: \mathbb{R}^2 \to \mathbb{R}, \quad h(\vec{x}) = [1, 0] \cdot \vec{x}$?
```