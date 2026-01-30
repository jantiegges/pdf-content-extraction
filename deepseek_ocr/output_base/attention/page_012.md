<|ref|>sub_title<|/ref|><|det|>[[21, 25, 605, 75]]<|/det|>
## Attention in Sequence Translation [1]  

<|ref|>text<|/ref|><|det|>[[74, 152, 921, 267]]<|/det|>
Attention Instead of allowing the decoder to directly look at input features from the encoder and let the model decide what to focus on for the current decoding step using an attention mechanisms that filters the input features:  

<|ref|>text<|/ref|><|det|>[[323, 298, 672, 333]]<|/det|>
context \(_t =\) attention \(_t\times\) features  

<|ref|>text<|/ref|><|det|>[[74, 413, 546, 567]]<|/det|>
This does not enforce a temporal structure of the sequence but it naturally emerges during training! Note flexibility in grouping and reordering tokens across languages:  

<|ref|>text<|/ref|><|det|>[[100, 578, 499, 697]]<|/det|>
'a été' \(\rightarrow\) 'was' 'zone économique européenne' \(\rightarrow\) 'European Economic Area'  

<|ref|>text<|/ref|><|det|>[[74, 730, 543, 910]]<|/det|>
Attention Interpretability "As side benefit, self- attention could yield more interpretable models." [10] \(\rightarrow\) growing evidence that "attention is not explanation" [11]  

![](images/page_012_img_0.jpg)
