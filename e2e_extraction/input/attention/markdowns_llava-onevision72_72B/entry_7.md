# Entry 7

# Building Transformers

## Multi-head self-attention
We can further introduce multiple attention heads that each use different projection matrices. Similarly to different convolutional kernels in CNNs, different attention heads indexed by \( r = 1, \ldots, R \) allow to extract different data features:
- query: \( q^r_i = W^r_q x_i \)
- key: \( k^r_i = W^r_k x_i \)
- value: \( v^r_i = W^r_v x_i \)

The outputs \( y^r_i \) of different heads are then concatenated and projected to lower dimensionality using matrix \( W^y \):
\[ y_i = W^y \text{concat} [y^1_i, \ldots, y^R_i] \]

[Image: A diagram showing the multi-head self-attention mechanism in transformers, with different heads processing the input and then being concatenated and projected.]

---

14/28