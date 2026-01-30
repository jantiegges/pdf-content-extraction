<|ref|>sub_title<|/ref|><|det|>[[74, 117, 370, 153]]<|/det|>
## Multi-head self-attention  

<|ref|>text<|/ref|><|det|>[[73, 155, 921, 273]]<|/det|>
We can further introduce multiple attention heads that each use different projection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by \(r = 1\dots R\) allow to extract different data features:  

<|ref|>equation<|/ref|><|det|>[[135, 290, 920, 340]]<|/det|>
\[q_{i}^{r} = W_{q}^{r}x_{i}\qquad \mathrm{key:}k_{i}^{r} = W_{k}^{r}x_{i}\qquad \mathrm{value:}v_{i}^{r} = W_{v}^{r}x_{i}\]  

<|ref|>text<|/ref|><|det|>[[73, 353, 921, 430]]<|/det|>
The outputs \(y_{i}^{r}\) of different heads are then concatenated and projected to lower dimensionality using matrix \(W_{y}\) :  

<|ref|>equation<|/ref|><|det|>[[351, 450, 644, 499]]<|/det|>
\[y_{i} = W_{y}\mathrm{concat}\left[y_{i}^{1},\dots,y_{i}^{R}\right]\]  

<|ref|>sub_title<|/ref|><|det|>[[74, 521, 307, 559]]<|/det|>
## Positional encoding  

<|ref|>text<|/ref|><|det|>[[72, 560, 921, 790]]<|/det|>
So far, we have looked at sets of sequences, thus changing the order of \(x_{i}\) in \(x\) does not change the extracted features after the self- attention layers \((\rightarrow\) permutation- equivariance). To overcome this, positional embeddings \(p_{t}\) are added to the initial token embeddings. A common choice are sinusoidal encodings. The index of the token \(t = 1\dots T\) is positionally embedded using sine functions of different frequencies:  

<|ref|>equation<|/ref|><|det|>[[230, 816, 918, 861]]<|/det|>
\[p_{t} = [\sin \omega_{1}t,\sin \omega_{2}t,\dots,\sin \omega_{D}t]\mathrm{with}\omega = 2\pi f, \quad (1)\]  

<|ref|>text<|/ref|><|det|>[[73, 885, 792, 922]]<|/det|>
where one frequency corresponds to one embedding dimension \(D\) .