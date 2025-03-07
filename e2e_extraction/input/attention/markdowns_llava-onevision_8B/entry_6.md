# Entry 6

```markdown
# Self-Attention - Query, Key and Value

Let us assign new variables to represent each of these different roles:

- **Query:** q = Wq * x
- **Key:** k = Wk * x
- **Value:** v = Wv * x

In addition, we introduce learnable parameters Wq, Wk, and Wv to allow for projections of the data that can adapt to these distinct roles:

- **Query:** q = Wq * x
- **Key:** k = Wk * x
- **Value:** v = Wv * x

Resulting in:

- **Query:** q = Wq * x
- **Key:** k = Wk * x
- **Value:** v = Wv * x

With scaling factor √D to counteract large dot-product magnitudes that would result in small gradients in the subsequent softmax computation.

Intuition: Matching a query to a set of available keys using dot-products (e.g., in databases) which eventually returns a matched value.

[![TU Berlin Logo](https://i.imgur.com/1zZzZzZ.png)](https://i.imgur.com/1zZzZzZ.png)
```

The slide is numbered 13/28, indicating it is part of a larger presentation.