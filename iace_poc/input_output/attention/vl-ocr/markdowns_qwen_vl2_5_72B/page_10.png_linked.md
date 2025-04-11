# Sequence Modeling

**Goal:** Predicting or generating a sequence of data points. This sequence can be composed of any type of data, e.g. text, speech, images, or time series data.

$\prod_{t=1}^{N} p\left(y_{t} \mid y_{1:t-1}, x_{1:T}\right)$

with input sequence $x_{1:T}$, previous elements in the target sequence $y_{1:t-1}$ and current target $y_{t}$ and time step $t$.

**Optimization:** Typically, log-likelihood is used as a loss function during model optimization:

$-\sum_{t=1}^{N} \log p\left(y_{t} \mid y_{1:t-1}, x_{1:T}\right)$

![image-1](../image_crops/page_10.png/image_1.png)
[image-1:Logo of the institution]

![image-2](../image_crops/page_10.png/image_2.png)
[image-2:Heatmap visualization]