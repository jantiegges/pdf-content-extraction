```
Self-Attention

Assume inputs x = { x$_{i}$, ..., x$_{N}$ } with x ∈ R ^ N × D and outputs y = { y$_{i}$, ..., y$_{n}$ }
with y ∈ R ^ N × D that are computed as a linear combination of all inputs:

          y$_{i}$ = \sum _ { j } W$_{ij}$ x$_{j}$ with row-normalization \sum _ { j } W$_{ij}$ = 1

Attention weights W$_{ij}$ are computed directly from the inputs ( → self-attention),
e.g. using a dot-product:

          w$_{ij}$ = x$_{i}$ x$_{j}$ with softmax normalization W$_{ij}$ = \sum _ { j } exp w$_{ij}$

So far we have not introduced any learnable parameters. Further, note that
every x$_{i}$ fulfills three different roles in this, every x$_{i}$ is...

compared to all other compared to all other compared to all other compared to data feature to compute the actual out-
put its own weights to compute the output, e.g.
later compute output y$_{i}$,
e.g. in the above dot-
product w$_{i}$$_{1}$ = x$_{i}$ x$_{1}$.

→ query
```