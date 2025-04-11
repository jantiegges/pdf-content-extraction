# Linear Transformers

## Linear Attention

The softmax results in quadratic complexity ($\rightarrow \mathbf{Q}^T \mathbf{K}$). We can rewrite the self-attention using an arbitrary similarity score computed using kernel functions $\phi$:

\[
\begin{aligned}
y_i &= \text{softmax}\left(\frac{q_i^T k_j}{\sqrt{D}}\right) v_i \\
&= \frac{\phi(q_i)^T \sum_{j}^{N} \phi(k_j) v_j^T}{\phi(q_i)^T \sum_{j}^{N} \phi(k_j)}
\end{aligned}
\]

This allows autoregressive Transformer inference with linear complexity and constant memory.

## Transformers as RNNs

For autoregressive Transformers it can be shown that they are in fact RNN models. Autoregressive refers to the assumption that only past values are used to predict future values, i.e. if the sum only goes until $N = i$ in above summations. Still,

## Random Feature Attention

We can further build on this idea to replace the softmax and use random feature methods to approximate the softmax function.

![image-1](../image_crops/page_20.png/image_1.png)
[image-1:Logo of the organization]

![image-2](../image_crops/page_20.png/image_2.png)
[image-2:Colorful square image]