# Self-Attention - Query, Key and Value

Let us assign new variables to represent each of these different roles:

$\rightarrow \text { query: } q_{i}=x_{i} \quad \mid \rightarrow \text { key: } k_{i}=x_{i} \quad \mid \rightarrow \text { value: } v_{i}=x_{i}$

In addition, we introduce learnable parameters $W_{\{k, q, v\}}$ to allow for projections of the data that can adapt to these distinct roles:

$\text { query: } q_{i}=W_{q} x_{i} \quad \mid \quad \text { key: } k_{i}=W_{k} x_{i} \quad \mid \quad \text { value: } v_{i}=W_{v} x_{i}$

Resulting in

$w_{i j}=q_{i}^{T} k_{j} / \sqrt{D} \quad \text { and } \quad y_{i}=\sum_{j} W_{i j} v_{j} \quad \text { with } \quad W_{i j}=\operatorname{softmax} w_{i j},$

with scaling factor $\sqrt{D}$ to counteract large dot-product magnitudes that would result in small gradients in the subsequent softmax computation.

Intuition Matching a query to a set of available keys using dot-products (e.g. in databases) which eventually returns a matched value.

![image-1](../image_crops/page_14.png/image_1.png)
[image-1:Heatmap visualization of attention weights]