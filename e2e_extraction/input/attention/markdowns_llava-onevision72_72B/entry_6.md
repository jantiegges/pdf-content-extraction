# Entry 6

# Self-Attention - Query, Key and Value

Let us assign new variables to represent each of these different roles:
- query: \( q_i = x_i \)
- key: \( k_i = x_i \)
- value: \( v_i = x_i \)

In addition, we introduce learnable parameters \( W^k \), \( W^q \), \( W^v \) to allow for projections of the data that can adapt to these distinct roles:
- query: \( q_i = W^q x_i \)
- key: \( k_i = W^k x_i \)
- value: \( v_i = W^v x_i \)

Resulting in:
\[ w_{ij} = \frac{q_i^T k_j}{\sqrt{D}} \]
\[ y_i = \sum_j w_{ij} v_j \]
with \( W_{ij} = \text{softmax } w_{ij} \), with scaling factor \( \sqrt{D} \) to counteract large dot-product magnitudes that would result in small gradients in the subsequent softmax computation.

Intuition: Matching a query to a set of available keys using dot-products (e.g. in databases) which eventually returns a matched value.

[Image: A diagram illustrating the self-attention mechanism with query, key, and value vectors and their interactions]

13/28