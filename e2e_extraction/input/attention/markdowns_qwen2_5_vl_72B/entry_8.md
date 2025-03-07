# Entry 8

# Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by $r=1 \ldots R$ allow to extract different data features:

$\text { query: } q_{i}^{r}=W_{q}^{r} x_{i} \quad \mid \quad \text { key: } k_{i}^{r}=W_{k}^{r} x_{i} \quad \mid \quad \text { value: } v_{i}^{r}=W_{v}^{r} x_{i}$

The outputs $y_{i}^{r}$ of different heads are then concatenated and projected to lower dimensionality using matrix $W_{y}$:

$y_{i}=W_{y} \operatorname{concat}\left[y_{i}^{1}, \ldots, y_{i}^{R}\right]$

## Positional encoding

So far, we have looked at sets of sequences, thus changing the order of $x_{i}$ in $x$ does not change the extracted features after the self-attention layers ($\rightarrow$ permutation-equivariance). To overcome this, positional embeddings $p_{t}$ are added to the initial token embeddings. A common choice are sinusoidal encodings. The index of the token $t=1 \ldots T$ is positionally embedded using sine functions of different frequencies:

$p_{t}=\left[\sin \omega_{1} t, \sin \omega_{2} t, \ldots, \sin \omega_{D} t\right] \text { with } \omega=2 \pi f,$

where one frequency corresponds to one embedding dimension $D$.

[image: Slide footer with page number and logo]