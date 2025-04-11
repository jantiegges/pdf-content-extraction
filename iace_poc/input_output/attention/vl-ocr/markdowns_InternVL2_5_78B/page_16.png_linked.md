```markdown
# Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \( r = 1 \ldots R \) allow to extract different data features:

- **query:** \( q_i^r = W_q^r x_i \)
- **key:** \( k_i^r = W_k^r x_i \)
- **value:** \( v_i^r = W_v^r x_i \)

The outputs \( y_i^r \) of different heads are then concatenated and projected to lower dimensionality using matrix \( W_y \):

\[ y_i = W_y \text{concat} \left[ y_i^1, \ldots, y_i^R \right] \]

## Positional encoding

So far, we have looked at sets of sequences, thus changing the order of \( x_i \) in \( x \) does not change the extracted features after the self-attention layers (→ *permutation-equivariance*). To overcome this, positional embeddings \( p_t \) are added to the initial token embeddings. A common choice are sinusoidal encodings. The index of the token \( t = 1 \ldots T \) is positionally embedded using sine functions of different frequencies:

\[ p_t = \left[ \sin \omega_1 t, \sin \omega_2 t, \ldots, \sin \omega_D t \right] \text{ with } \omega = 2\pi f, \]

where one frequency corresponds to one embedding dimension \( D \).

![image-1](../image_crops/page_16.png/image_1.png)
[image-1:Logo of TU Berlin]
```