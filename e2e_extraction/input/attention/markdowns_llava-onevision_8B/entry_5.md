# Entry 5

```markdown
# Self-Attention

Assume inputs x = (x_1, ..., x_n) with x ∈ ℝⁿ and outputs y = (y_1, ..., y_n) with y ∈ ℝⁿ that are computed as a linear combination of all inputs: 
\[ y_i = \sum_{j=1}^{n} W_{ij} x_j \]
with row-normalization \[ \sum_{j=1}^{n} W_{ij} = 1 \]

Attention weights W_{ij} are computed directly from the inputs (→ self-attention), e.g., using a dot-product:
\[ W_{ij} = \frac{x_i^T x_j}{\sqrt{d}} \]
with softmax normalization \[ W_{ij} = \frac{exp(W_{ij})}{\sum_{k=1}^{n} exp(W_{ik})} \]

So far we have not introduced any learnable parameters. Further, note that every x_i fulfills three different roles in this, every x_i is:
- compared to all other data features to compute weights to compute output y_i,
- compared to all other data features to compute weights to compute the actual output y_i,
- used as a feature to compute the actual output y_i, e.g., via the computation of W_i x_i for y_i.

→ query
→ key
→ value
```

[Image: A colorful abstract image with circles and lines, likely representing data visualization or a concept related to the topic of self-attention in machine learning. The image is used to visually represent the complexity and interconnectedness of the data being processed by the self-attention mechanism.]
