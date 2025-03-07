# Entry 13

```markdown
# Linear Transformers

## Linear Attention
The softmax results in quadratic complexity (→ Q^T K). We can rewrite the self-attention using an arbitrary similarity score computed using kernel functions ϕ:

\[ y_i = \text{softmax} \left( \frac{\phi(q_i)^T \sum_{j=1}^N \phi(k_j) v_j^T}{\phi(q_i)^T \sum_{j=1}^N \phi(k_j)} \right) \]

This allows autoregressive Transformer inference with linear complexity and constant memory [3].

## Transformers as RNNs
For autoregressive Transformers it can be shown that they are in fact RNN models. Autoregressive refers to the assumption that only past values are used to predict future values, i.e. if the sum only goes until \( N = i \) in a random feature method [3]. Still, we can further build on this idea to replace the softmax function with random feature methods to approximate the softmax function [7].
```