<|ref|>sub_title<|/ref|><|det|>[[20, 28, 241, 74]]<|/det|>
## Self-Attention  

<|ref|>text<|/ref|><|det|>[[73, 100, 920, 184]]<|/det|>
Assume inputs \(\pmb {x} = \{x_{i},\dots,x_{N}\}\) with \(\pmb {x}\in \mathbb{R}^{N\times D}\) and outputs \(\pmb {y} = \{y_{i},\dots,y_{n}\}\) with \(\pmb {y}\in \mathbb{R}^{N\times D}\) that are computed as a linear combination of all inputs:  

<|ref|>equation<|/ref|><|det|>[[190, 206, 771, 258]]<|/det|>
\[y_{i} = \sum_{j}^{N}W_{ij}x_{j}\mathrm{~with~row - normalization~}\sum_{j}^{N}W_{ij} = 1\]  

<|ref|>text<|/ref|><|det|>[[73, 291, 921, 369]]<|/det|>
Attention weights \(W_{ij}\) are computed directly from the inputs ( \(\rightarrow\) self- attention), e.g. using a dot- product:  

<|ref|>equation<|/ref|><|det|>[[181, 401, 815, 479]]<|/det|>
\[w_{ij} = x_{i}^{T}x_{j}\mathrm{~with~softmax~normalization~}W_{ij} = \frac{\exp w_{ij}}{\sum_{j}\exp w_{ij}}\]  

<|ref|>text<|/ref|><|det|>[[74, 502, 923, 579]]<|/det|>
So far we have not introduced any learnable parameters. Further, note that every \(x_{i}\) fulfills three different roles in this, every \(x_{i}\) is...  

<|ref|>text<|/ref|><|det|>[[90, 605, 360, 884]]<|/det|>
compared to all other data features to compute its own weights to later compute output \(y_{i}\) , e.g. in the above dot- product \(w_{i1} = x_{i}^{T}x_{1}\) . \(\rightarrow\) query  

<|ref|>text<|/ref|><|det|>[[380, 605, 651, 799]]<|/det|>
compared to all other data feature to compute weights to compute their output, e.g. \(w_{1i} = x_{1}^{T}x_{i}\) .  

<|ref|>text<|/ref|><|det|>[[393, 838, 472, 872]]<|/det|>
\(\rightarrow\) key  

<|ref|>text<|/ref|><|det|>[[680, 605, 944, 760]]<|/det|>
used as a feature to compute the actual output \(y_{i}\) , e.g. via the contribution of \(W_{1i}x_{i}\) for \(y_{1}\) .  

<|ref|>text<|/ref|><|det|>[[692, 840, 784, 872]]<|/det|>
\(\rightarrow\) value