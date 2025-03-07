# Entry 13

# Linear Transformers

## Linear Attention
The softmax results in quadratic complexity (→ Q^T K). We can rewrite the self-attention using an arbitrary similarity score computed using kernel functions φ:
$$
y_i = \text{softmax}\left(\frac{q_i^T k_j}{\sqrt{D}}\right) v_j = \frac{\phi(q_i)^T \sum_{j=1}^N \phi(k_j) v_j}{\phi(q_i)^T \sum_{j=1}^N \phi(k_j)}
$$
This allows autoregressive Transformer inference with linear complexity and constant memory.

## Transformers as RNNs
For autoregressive Transformers, it can be shown that they are in fact RNN models. Autoregressive refers to the assumption that only past values are used to predict future values, i.e. if the sum only goes until N = i in above summations.

## Random Feature Attention
We can further build on this idea to replace the softmax and use random feature methods to approximate the softmax function.

[Image: A diagram showing the structure of a Transformer model]

19/28