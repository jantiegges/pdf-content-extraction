```markdown
# Self-Attention

Assume inputs **x** = {x₁, ..., xₙ} with **x** ∈ ℝᴺˣᴰ and outputs **y** = {y₁, ..., yₙ} with **y** ∈ ℝᴺˣᴰ that are computed as a linear combination of all inputs:

\[ y_i = \sum_{j}^N W_{ij} x_j \]

with row-normalization \(\sum_{j}^N W_{ij} = 1\)

Attention weights \(W_{ij}\) are computed directly from the inputs (→ self-attention), e.g. using a dot-product:

\[ w_{ij} = x_i^T x_j \]

with softmax normalization \( W_{ij} = \frac{\exp w_{ij}}{\sum_j \exp w_{ij}} \)

So far we have not introduced any learnable parameters. Further, note that every xᵢ fulfills three different roles in this, every xᵢ is...

| compared to all other data features to compute its own weights to later compute output yᵢ, e.g. in the above dot-product \( w_{1i} = x_i^T x_1 \). | compared to all other data features to compute weights to compute their output, e.g. \( w_{1i} = x_1^T x_i \). | used as a feature to compute the actual output yᵢ, e.g. via the contribution of \( W_{1i} x_i \) for y₁. |
|---|---|---|
| → **query** | → **key** | → **value** |

![image-1](../image_crops/page_13.png/image_1.png)
[image-1:Berlin logo]
```