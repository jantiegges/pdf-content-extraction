# Entry 13

```markdown
# Linear Transformers

## Linear Attention
The softmax results in quadratic complexity (O=Q(T*K)). We can rewrite the self-attention using an arbitrary similarity score computed using kernel functions φ:

\[ y_i = softmax(\frac{Q_i^T \cdot K_i}{\sqrt{D}}) \cdot V_i \]

where \( Q_i \) and \( K_i \) are the query and key vectors, \( V_i \) is the value vector, and \( D \) is the dimensionality of the vectors. This allows autoregressive Transformer inference with linear complexity and constant memory.

## Transformers as RNNs
Autoregressive Transformers can be shown that they are in fact RNN models. Autoregressive refers to the assumption that only past values are used to predict future values, i.e., if the sum only goes until \( N = i \) in above summations.

## Random Feature Attention
We can further build on this idea to replace the softmax and use random feature methods to approximate the softmax function.
```

[Image: A colorful abstract image with circles and lines, possibly representing data visualization or a graph. The image is not described in detail as per the given instructions.]