## Vektorräume
### Linearkombinationen, lineare Hülle

Die lineare Hülle $\operatorname{span}(X)$ ist also gerade die Menge aller Linearkombinationen von Vektoren aus $X$.

- $\operatorname{span}\{v\} = \{\lambda v : \lambda \in \mathbb{K}\}$,
- $\operatorname{span}\{v, w\} = \{\lambda v + \mu w : \lambda, \mu \in \mathbb{K}\}$
- Für $V = \mathbb{R}^3$ gilt

  $$
  \operatorname{span}\left(\left\{\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}\right\}\right) = \{x \in \mathbb{R}^3 : x_3 = 0\},
  $$

  aber auch

  $$
  \operatorname{span}\left(\left\{\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}\right\}\right) = \{x \in \mathbb{R}^3 : x_3 = 0\}.
  $$