<|ref|>sub_title<|/ref|><|det|>[[22, 25, 330, 70]]<|/det|>
## Linear Transformers  

<|ref|>text<|/ref|><|det|>[[77, 130, 921, 247]]<|/det|>
Linear Attention The softmax results in quadratic complexity \((\rightarrow \mathrm{Q}^T K)\) . We can rewrite the self- attention using an arbitrary similarity score computed using kernel functions \(\phi\) :  

<|ref|>equation<|/ref|><|det|>[[356, 304, 636, 500]]<|/det|>
\[y_{i} = \mathrm{softmax}\big(\frac{\pmb{q}_{i}^{T}\pmb{k}_{j}}{\sqrt{D}}\big)\nu_{i\] \[\qquad = \frac{\phi(\pmb{q}_{i})^{T}\sum_{j}^{N}\phi(\pmb{k}_{j})\nu_{j}^{T}}{\phi(\pmb{q}_{i})^{T}\sum_{j}^{N}\phi(\pmb{k}_{j})}\]  

<|ref|>text<|/ref|><|det|>[[77, 519, 921, 599]]<|/det|>
This allows autoregressive Transformer inference with linear complexity and constant memory [3].  

<|ref|>text<|/ref|><|det|>[[77, 613, 921, 769]]<|/det|>
Transformers as RNNs For autoregressive Transformers it can be shown that they are in fact RNN models. Autoregressive refers to the assumption that only past values are used to predict future values, i.e. if the sum only goes until \(N = i\) in above summations) [3]. Still,  

<|ref|>text<|/ref|><|det|>[[77, 784, 921, 902]]<|/det|>
Random Feature Attention We can further build on this idea to replace the softmax and use random feature methods to approximate the softmax function. [7]