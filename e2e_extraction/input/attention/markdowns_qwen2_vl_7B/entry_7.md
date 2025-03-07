# Entry 7

## Building Transformers

### Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \( r = 1...R \) allow to extract different data features:

\[
\text{query: } q_i^r = W_q^r x_i \quad \mid \quad \text{key: } k_i^r = W_k^r x_i \quad \mid \quad \text{value: } v_i^r = W_v^r x_i
\]

The outputs \( y_i^r \) of different heads are then concatenated and projected to lower dimensionality using matrix \( W_y \):

\[
y_i = W_y \text{concat} \left[ y_i^1, ..., y_i^R \right]
\]

[14/28]