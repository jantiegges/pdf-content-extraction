```markdown
# Self-Attention

Assume inputs **x** = {x₁, ..., xₙ} with **x** ∈ ℝ^(N×D) and outputs **y** = {y₁, ..., yₙ} with **y** ∈ ℝ^(N×D) that are computed as a linear combination of all inputs:

\[ y_i = \sum_{j}^{N} W_{ij} x_j \]

with row-normalization \(\sum_{j}^{N} W_{ij} = 1\)

Attention weights \(W_{ij}\) are computed directly from the inputs (→ self-attention), e.g. using a dot-product:

\[ W_{ij} = x_i^T x_j \]

with softmax normalization

\[ W_{ij} = \frac{\exp w_{ij}}{\sum_{j} \exp w_{ij}} \]

So far we have not introduced any learnable parameters. Further, note that every \(x_i\) fulfills three different roles in this, every \(x_i\) is...

| compared to all other data features to compute its own weights to later compute output \(y_i\), e.g. in the above dot-product \(w_{1i} = x_1^T x_i\). → **query** | compared to all other data features to compute weights to compute their output, e.g. \(w_{1i} = x_1^T x_i\). → **key** | used as a feature to compute the actual output, e.g. via the contribution of \(W_{1i} x_i\) for \(y_1\). → **value** |

![image-1](../image_crops/page_13.png/image_1.png)
[image-1: Query example in dot-product]
![image-2](../image_crops/page_13.png/image_2.png)
[image-2: Key example in dot-product]
```