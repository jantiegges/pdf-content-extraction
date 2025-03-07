# Entry 7

```markdown
# Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \( r = 1, ..., R \) allow to extract different data features:

- query: \( q_i = W^Q x_i \)
- key: \( k_i = W^K x_i \)
- value: \( v_i = W^V x_i \)

The outputs \( y_i \) of different heads are then concatenated and projected to lower dimensionality using matrix \( W^{cat} \):

\[ y_i = W^{cat} [q_i, ..., q_i] \]
```

[Image: A small, colorful abstract image is present in the bottom left corner of the slide. It appears to be a square with a gradient of colors and a small, multicolored symbol in the center. The image is too small to provide a detailed description.]

[14/28]