# Entry 5

```markdown
# Self-Attention

Assume inputs \( x = \{x_i, \ldots, x_N\} \) with \( x \in \mathbb{R}^{N \times D} \) and outputs \( y = \{y_i, \ldots, y_n\} \) with \( y \in \mathbb{R}^{N \times D} \) that are computed as a linear combination of all inputs:
\[ y = \sum_{j=1}^{N} W_{ij} x_j \]
with row-normalization \( \sum_{j=1}^{N} W_{ij} = 1 \)

Attention weights \( W_{ij} \) are computed directly from the inputs (self-attention), e.g., using a dot-product:
\[ w_{ij} = x_i^T x_j \]
with softmax normalization
\[ W_{ij} = \frac{\exp w_{ij}}{\sum_{j=1}^{N} \exp w_{ij}} \]

So far we have not introduced any learnable parameters. Further, note that every \( x_i \) fulfills three different roles in this, every \( x_i \) is:

- compared to all other data features to compute the actual output, e.g., in the above dot-product \( w_{ij} = x_i^T x_j \) → **query**
- compared to all other data features to compute weights to compute the actual output, e.g., \( w_{ij} = x_i^T x_j \) → **key**
- used as a feature to compute the actual output, e.g., via the contribution of \( W_{ij} x_i \) for \( y_i \) → **value**

[image: The slide number 12/28 is shown at the bottom right corner.]
```