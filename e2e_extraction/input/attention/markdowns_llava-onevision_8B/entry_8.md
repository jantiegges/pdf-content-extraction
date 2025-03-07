# Entry 8

```markdown
# Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \( r = 1, ..., R \) allow to extract different data features:

- query: \( q_i = W^Q x_i \)
- key: \( k_i = W^K x_i \)
- value: \( v_i = W^V x_i \)

The outputs \( y_i \) of different heads are then concatenated and projected to lower dimensionality using matrix \( W^C \):

\[ y_i = W^C [y_1, ..., y_R] \]

## Positional encoding

So far, we have looked at sets of sequences, thus changing the order of \( x_i \) in \( x \) does not change the extracted features after the self-attention layers (permutation-invariance). To overcome this, positional encodings \( p_t \) are added to the initial token embeddings. A common choice are sinusoidal encodings:

\[ p_t = [sin(w_it), sin(w_{2t}), ..., sin(w_{dt})] \text{ with } w_i = 2\pi f_i, \]

where one frequency corresponds to one embedding dimension \( D \).

[1] [image:Positional encoding diagram]
```

The image is not provided in the markdown format, but it is referenced as [image:Positional encoding diagram].