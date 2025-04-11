Attention in Sequence Translation [1]
====================================

Attention Instead of allowing the decoder to directly look at input features from the encoder and let the model decide what to focus on for the current decoding step using an attention mechanisms that filters the input features:

$\text { context }_{i}=\text { attention }_{i} \times \text { features }$

This does not enforce a temporal structure of the sequence but it naturally emerges during training! Note flexibility in grouping and reordering tokens across languages:

- 'a été' $\rightarrow$ 'was'
- 'zone économique européenne' $\rightarrow$ 'European Economic Area'

Attention Interpretability "As side benefit, self-attention could yield more interpretable models." [10]

$\rightarrow$ growing evidence that "attention is not explanation" [11]

![image-0](../image_crops/page_12.png/image_0.png)
[image-0:Attention heatmap showing alignment between French and English sentences]