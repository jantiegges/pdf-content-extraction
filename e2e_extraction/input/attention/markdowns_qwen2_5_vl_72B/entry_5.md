# Entry 5

# Self-Attention

Assume inputs $\mathbf{x}=\left\{\mathbf{x}_{i}, \ldots, \mathbf{x}_{N}\right\}$ with $\mathbf{x} \in \mathbb{R}^{N \times D}$ and outputs $\mathbf{y}=\left\{\mathbf{y}_{i}, \ldots, \mathbf{y}_{n}\right\}$ with $\mathbf{y} \in \mathbb{R}^{N \times D}$ that are computed as a linear combination of all inputs:

$y_{i}=\sum_{j}^{N} W_{i j} x_{j} \text { with row-normalization } \sum_{j}^{N} W_{i j}=1$

Attention weights $W_{i j}$ are computed directly from the inputs ($\rightarrow$ self-attention), e.g. using a dot-product:

$w_{i j}=x_{i}^{T} x_{j} \text { with softmax normalization } W_{i j}=\frac{\exp w_{i j}}{\sum_{j} \exp w_{i j}}$

So far we have not introduced any learnable parameters. Further, note that every $x_{i}$ fulfills three different roles in this, every $x_{i}$ is...

| compared to all other | compared to all other | used as a feature to |
| --- | --- | --- |
| data features to com- | data feature to com- | compute the actual out- |
| pute its own weights to | pute weights to com- | put $y_{i}$, e.g. via the con- |
| later compute output $y_{i}$, | pute their output, e.g. | tribution of $W_{1 i} x_{i}$ for $y_{1}$. |
| e.g. in the above dot- | $w_{1 i}=x_{1}^{T} x_{i}$. |  |
| product $w_{i 1}=x_{i}^{T} x_{1}$. | $\rightarrow$ key | $\rightarrow$ value |
| $\rightarrow$ query |  |  |

[image: Slide footer with logos and slide number 12/28]
