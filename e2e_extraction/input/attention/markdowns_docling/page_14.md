```
Self-Attention - Query, Key and Value

Let us assign new variables to represent each of these different roles:

    -> query: q$_{i}$ = x$_{i}$      |   -> key: k$_{i}$ = x$_{i}$      |   -> value: v$_{i}$ = x$_{i}$
    In addition, we introduce learnable parameters W_{k,q,v} to allow for projections
    of the data that can adapt to these distinct roles:

        query: q$_{i}$ = W$_{q}$x$_{i}$      |   key: k$_{i}$ = W$_{k}$x$_{i}$      |   value: v$_{i}$ = W$_{v}$x$_{i}$
    Resulting in
        w$_{ij}$ = q$_{i}$ k$_{j}$ / √ D     and     y$_{i}$ = ∑ j W$_{ij}$ v$_{j}$  with     W$_{ij}$ = softmax w$_{ij}$,
    with scaling factor √ D to counteract large dot-product magnitudes that would
    result in small gradients in the subsequent softmax computation.

    Intuition  Matching a query to a set of available keys using dot-products (e.g.
    in databases) which eventually returns a matched value.
```