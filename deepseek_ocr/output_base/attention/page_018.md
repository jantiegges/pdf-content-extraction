<|ref|>sub_title<|/ref|><|det|>[[22, 25, 407, 74]]<|/det|>
## Vanilla Transformer [10]  

<|ref|>text<|/ref|><|det|>[[74, 109, 921, 225]]<|/det|>
Task Typical scenario for Transformers are sequence- to- sequence tasks, e.g. machine translation, which use an encoder- decode structure to encode the input sentence and also the translated sentence during training time.  

<|ref|>sub_title<|/ref|><|det|>[[80, 259, 178, 292]]<|/det|>
## Encoder  

<|ref|>text<|/ref|><|det|>[[93, 302, 312, 430]]<|/det|>
(i) embedding and positional encoding of input token  

<|ref|>text<|/ref|><|det|>[[93, 443, 314, 570]]<|/det|>
(ii) subsequently pass through all \(N = 6\) Transformer blocks  

<|ref|>text<|/ref|><|det|>[[83, 584, 272, 678]]<|/det|>
(iii) route encoder output to the encoder  

![](images/page_018_img_0.jpg)
  

<|ref|>sub_title<|/ref|><|det|>[[651, 260, 750, 292]]<|/det|>
## Decoder  

<|ref|>text<|/ref|><|det|>[[663, 303, 930, 428]]<|/det|>
(i) embedding and positional encoding of output token (partially masked)  

<|ref|>text<|/ref|><|det|>[[663, 442, 888, 532]]<|/det|>
(ii) subsequently pass through all \(N = 6\) Transformer blocks  

<|ref|>text<|/ref|><|det|>[[657, 548, 950, 707]]<|/det|>
(iii) Transformer encoder blocks additionally received inputs from the encoder that inform the translation  

<|ref|>text<|/ref|><|det|>[[657, 722, 950, 789]]<|/det|>
(iv) final linear layer and softmax over all tokens  

<|ref|>text<|/ref|><|det|>[[657, 802, 954, 895]]<|/det|>
(v) select most likely next translated token and feed back to the decoder