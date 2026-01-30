<|ref|>sub_title<|/ref|><|det|>[[20, 25, 325, 74]]<|/det|>
## Sequence Modeling  

<|ref|>text<|/ref|><|det|>[[73, 190, 923, 305]]<|/det|>
Goal: Predicting or generating a sequence of data points. This sequence can be composed of any type of data, e.g. text, speech, images, or time series data.  

<|ref|>equation<|/ref|><|det|>[[380, 334, 615, 440]]<|/det|>
\[\prod_{t = 1}^{N}p(y_{t}\mid y_{1:t - 1},x_{1:T})\]  

<|ref|>text<|/ref|><|det|>[[73, 444, 923, 548]]<|/det|>
with input sequence \(x_{1:T}\) , previous elements in the target sequence \(y_{1:t - 1}\) and current target \(y_{t}\) and time step \(t\) .  

<|ref|>text<|/ref|><|det|>[[73, 581, 923, 659]]<|/det|>
Optimization: Typically, log- likelihood is used as a loss function during model optimization:  

<|ref|>equation<|/ref|><|det|>[[348, 689, 648, 795]]<|/det|>
\[-\sum_{t = 1}^{N}\log p(y_{t}\mid y_{1:t - 1},x_{1:T})\]