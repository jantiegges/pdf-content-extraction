```markdown
# Linear Transformers

## Linear Attention
The softmax results in quadratic complexity (\(\rightarrow Q^T K\)). We can rewrite the self-attention using an arbitrary similarity score computed using kernel functions \(\phi\):

\[
y_i = \text{softmax}\left(\frac{q_i^T k_i}{\sqrt{D}}\right)v_i
\]

\[
= \frac{\phi(q_i)^T \sum_j^N \phi(k_j) v_j^T}{\phi(q_i)^T \sum_j^N \phi(k_j)}
\]

This allows autoregressive Transformer inference with linear complexity and constant memory [3].

## Transformers as RNNs
For autoregressive Transformers it can be shown that they are in fact RNN models. Autoregressive refers to the assumption that only past values are used to predict future values, i.e. if the sum only goes until \(N = i\) in above summations) [3]. Still,

## Random Feature Attention
We can further build on this idea to replace the softmax and use random feature methods to approximate the softmax function. [7]

[image-1: Logo of TU Berlin]
```