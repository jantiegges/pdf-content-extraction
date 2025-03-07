# Entry 5

```markdown
# Self-Attention

Assume inputs \( \mathbf{x} = \{x_i, ..., x_N\} \) with \( \mathbf{x} \in \mathbb{R}^{N \times D} \) and outputs \( \mathbf{y} = \{y_i, ..., y_n\} \) with \( \mathbf{y} \in \mathbb{R}^{N \times D} \) that are computed as a linear combination of all inputs:

\[ y_i = \sum_j^N W_{ij} x_j \quad \text{with row-normalization} \quad \sum_j^N W_{ij} = 1 \]

Attention weights \( W_{ij} \) are computed directly from the inputs (\(\rightarrow\) self-attention), e.g. using a dot-product:

\[ w_{ij} = x_i^T x_j \quad \text{with softmax normalization} \quad W_{ij} = \frac{\exp w_{ij}}{\sum_j \exp w_{ij}} \]

So far we have not introduced any learnable parameters. Further, note that every \( x_i \) fulfills three different roles in this, every \( x_i \) is...

- compared to all other data features to compute its own weights to later compute output \( y_i \), e.g. in the above dot-product \( w_{i1} = x_i^T x_1 \). \(\rightarrow\) query
- compared to all other data features to compute weights to compute their output, e.g. \( w_{1i} = x_1^T x_i \). \(\rightarrow\) key
- used as a feature to compute the actual output \( y_i \), e.g. via the contribution of \( W_{1i} x_i \) for \( y_1 \). \(\rightarrow\) value
```