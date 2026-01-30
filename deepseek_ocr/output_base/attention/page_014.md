<|ref|>sub_title<|/ref|><|det|>[[21, 25, 619, 76]]<|/det|>
## Self-Attention - Query, Key and Value  

<|ref|>text<|/ref|><|det|>[[75, 163, 827, 202]]<|/det|>
Let us assign new variables to represent each of these different roles:  

<|ref|>equation<|/ref|><|det|>[[100, 259, 880, 306]]<|/det|>
\[\rightarrow q u e r y: q_{i} = x_{i}\qquad \rightarrow k e y: k_{i} = x_{i}\qquad \rightarrow v a l u e: v_{i} = x_{i}\]  

<|ref|>text<|/ref|><|det|>[[75, 322, 921, 399]]<|/det|>
In addition, we introduce learnable parameters \(W_{\{k,q,v\}}\) to allow for projections of the data that can adapt to these distinct roles:  

<|ref|>equation<|/ref|><|det|>[[133, 454, 915, 503]]<|/det|>
\[q u e r y: q_{i} = W_{q}x_{i}\qquad \quad k e y: k_{i} = W_{k}x_{i}\qquad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \mathrm{~\quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad\]  

<|ref|>text<|/ref|><|det|>[[75, 519, 210, 555]]<|/det|>
Resulting in  

<|ref|>equation<|/ref|><|det|>[[131, 578, 863, 631]]<|/det|>
\[w_{ij} = q_i^T k_j / \sqrt{D}\quad \mathrm{and}\quad y_i = \sum_j W_{ij}v_j\quad \mathrm{with}\quad W_{ij} = \mathrm{softmax}w_{ij},\]  

<|ref|>text<|/ref|><|det|>[[75, 656, 920, 736]]<|/det|>
with scaling factor \(\sqrt{D}\) to counteract large dot- product magnitudes that would result in small gradients in the subsequent softmax computation.  

<|ref|>text<|/ref|><|det|>[[75, 770, 920, 848]]<|/det|>
Intuition Matching a query to a set of available keys using dot- products (e.g. in databases) which eventually returns a matched value.