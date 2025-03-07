# Entry 8

```markdown
# Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \( r = 1 \ldots R \) allow to extract different data features:

\[
\text{query: } q^i_r = W^r_q x_i \quad \text{key: } k^i_r = W^r_k x_i \quad \text{value: } v^i_r = W^r_v x_i
\]

The outputs \( y^i_r \) of different heads are then concatenated and projected to lower dimensionality using matrix \( W_y \):

\[
y_i = W_y \text{concat} \left[ y^i_1, \ldots, y^i_R \right]
\]

## Positional encoding

So far, we have looked at sets of sequences, thus changing the order of \( x_i \) does not change the extracted features after the self-attention layers (→ permutation-equivalence). To overcome this, positional embeddings \( p_t \) are added to the initial token embeddings. A common choice are sinusoidal embeddings. The index of the token \( t = 1 \ldots T \) is positionally embedded using sine functions of different frequencies:

\[
p_t = \left[ \sin \omega_1 t, \sin \omega_2 t, \ldots, \sin \omega_D t \right] \text{ with } \omega = 2\pi t
\]

where one frequency corresponds to one embedding dimension \( D \).

![Transformer logo](image:Transformer_logo.png)
```