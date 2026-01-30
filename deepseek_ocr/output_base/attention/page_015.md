<|ref|>sub_title<|/ref|><|det|>[[74, 117, 370, 152]]<|/det|>
## Multi-head self-attention  

<|ref|>text<|/ref|><|det|>[[73, 155, 921, 272]]<|/det|>
We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \(r = 1\dots R\) allow to extract different data features:  

<|ref|>equation<|/ref|><|det|>[[135, 290, 921, 339]]<|/det|>
\[q y i:q_{i}^{r} = W_{q}^{r}x_{i}\qquad k e y: k_{i}^{r} = W_{k}^{r}x_{i}\qquad \mathrm{value:} v_{i}^{r} = W_{v}^{r}x_{i}\]  

<|ref|>text<|/ref|><|det|>[[74, 353, 921, 432]]<|/det|>
The outputs \(y_{i}^{r}\) of different heads are then concatenated and projected to lower dimensionality using matrix \(W_{y}\) :  

<|ref|>equation<|/ref|><|det|>[[352, 453, 643, 500]]<|/det|>
\[y_{i} = W_{y}\mathrm{concat}\left[y_{i}^{1},\dots,y_{i}^{R}\right]\]