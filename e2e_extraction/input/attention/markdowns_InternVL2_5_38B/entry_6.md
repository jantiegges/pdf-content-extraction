# Entry 6

```markdown
# Self-Attention - Query, Key and Value

Let us assign new variables to represent each of these different roles:

- query: \( q_i = x_i \)
- key: \( k_i = x_i \)
- value: \( v_i = x_i \)

In addition, we introduce learnable parameters \( W_{\{k, q, v\}} \) to allow for projections of the data that can adapt to these distinct roles:

- query: \( q_i = W_q x_i \)
- key: \( k_i = W_k x_i \)
- value: \( v_i = W_v x_i \)

Resulting in

\[ w_{ij} = \frac{q_i^T k_j}{\sqrt{D}} \quad \text{and} \quad y_i = \sum_j w_{ij} v_j \quad \text{with} \quad w_{ij} = \text{softmax} \, w_{ij} \]

with scaling factor \( \sqrt{D} \) to counteract large dot-product magnitudes that would result in small gradients in the subsequent softmax computation.

**Intuition** Matching a query to a set of available keys using dot-products (e.g. in databases) which eventually returns a matched value.

[image:Slide showing the concept of self-attention with query, key, and value representations and their mathematical formulations.]
```