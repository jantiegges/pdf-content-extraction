# Entry 7

# Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by $r=1 \ldots R$ allow to extract different data features:

$\begin{array}{lll}\text { query: } q_{i}^{r}=W_{q}^{r} x_{i} & \text { key: } k_{i}^{r}=W_{k}^{r} x_{i} & \text { value: } v_{i}^{r}=W_{v}^{r} x_{i}\end{array}$

The outputs $y_{i}^{r}$ of different heads are then concatenated and projected to lower dimensionality using matrix $W_{y}$:

$y_{i}=W_{y} \operatorname{concat}\left[y_{i}^{1}, \ldots, y_{i}^{R}\right]$
