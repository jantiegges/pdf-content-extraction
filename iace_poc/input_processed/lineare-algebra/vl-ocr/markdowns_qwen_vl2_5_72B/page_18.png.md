# Vektorräume

## Linearkombinationen, lineare Hülle

### Definition 3.4 (und Satz)

Sei $V$ ein Vektorraum. Ein Vektor $\boldsymbol{y}$ der Form

$\boldsymbol{y}=\sum_{j=1}^{k} \lambda_{j} \boldsymbol{x}_{j} \quad\left(\lambda_{j} \in \mathbb{K}, \boldsymbol{x}_{j} \in V, k \in \mathbb{N}\right)$

heißt **Linearkombination** der Vektoren $\boldsymbol{x}_{1}, \ldots, \boldsymbol{x}_{k}$.

Ist $\emptyset \neq X \subseteq V$, so ist

$\operatorname{span}(X):=\left\{\sum_{j=1}^{k} \lambda_{j} \boldsymbol{x}_{j}: \lambda_{j} \in \mathbb{K}, \boldsymbol{x}_{j} \in X, k \in \mathbb{N}\right\}$

ein Unterraum von $V$, genauer: der kleinste Unterraum von $V$, der $X$ enthält. Man nennt $\operatorname{span}(X)$ die **lineare Hülle** von $X$ oder den von $X$ erzeugten **Unterraum** von $V$.