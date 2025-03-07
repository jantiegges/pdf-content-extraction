# Entry 7

```markdown
# Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \( r = 1 \ldots R \) allow to extract different data features:

- query: \( q_i^r = W_q^r x_i \)
- key: \( k_i^r = W_k^r x_i \)
- value: \( v_i^r = W_v^r x_i \)

The outputs \( y_i^r \) of different heads are then concatenated and projected to lower dimensionality using matrix \( W_y \):

\[ y_i = W_y \text{concat} [y_i^1, \ldots, y_i^R] \]

[image: Slide 14/28 from a presentation on building transformers, focusing on multi-head self-attention.]
```