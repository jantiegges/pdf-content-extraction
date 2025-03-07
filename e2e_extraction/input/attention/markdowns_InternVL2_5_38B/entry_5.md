# Entry 5

```markdown
# Self-Attention

Assume inputs **x** = {x₁, ..., xₙ} with **x** ∈ ℝⁿˣᵈ and outputs **y** = {y₁, ..., yₙ} with **y** ∈ ℝⁿˣᵈ that are computed as a linear combination of all inputs:

\[ y_i = \sum_{j=1}^N W_{ij} x_j \]

with row-normalization:

\[ \sum_{j=1}^N W_{ij} = 1 \]

Attention weights **W**ᵢⱼ are computed directly from the inputs (→ self-attention), e.g. using a dot-product:

\[ W_{ij} = x_i^T x_j \]

with softmax normalization:

\[ W_{ij} = \frac{\exp(w_{ij})}{\sum_j \exp(w_{ij})} \]

So far we have not introduced any learnable parameters. Further, note that every **x**ᵢ fulfills three different roles in this, every **x**ᵢ is...

| compared to all other data features to compute its own weights to later compute output yᵢ, e.g. in the above dot-product w₁ᵢ = xᵢᵀ x₁. | compared to all other data features to compute weights to compute their output, e.g. w₁ᵢ = x₁ᵀ xᵢ. | used as a feature to compute the actual output yᵢ, e.g. via the contribution of W₁ᵢ xᵢ for y₁. |
|---|---|---|
| → query | → key | → value |

[image:Slide 12/28 on Self-Attention]
```