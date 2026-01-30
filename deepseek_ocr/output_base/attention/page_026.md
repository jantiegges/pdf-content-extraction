<|ref|>sub_title<|/ref|><|det|>[[21, 26, 447, 71]]<|/det|>
## Discussion on Transformers  

<|ref|>text<|/ref|><|det|>[[73, 165, 923, 319]]<|/det|>
In general: Trade- off between the number of sequential operations and decoding complexity: In Transformers, number of sequential computations are independent of sequence length during encoding, but decoding complexity grows with the sequence length!  

<|ref|>text<|/ref|><|det|>[[74, 336, 992, 416]]<|/det|>
Computational limitations Performant modern language models are typically trained for several weeks by big corporations or institutions. (→ carbon footprint [6])  

<|ref|>text<|/ref|><|det|>[[99, 425, 923, 590]]<|/det|>
Reproducibility and transparency are often not granted, while application have seen vastly growing distribution. This may have effects on innovation and progress in the field, which has previously been driven by open source and open data.  

<|ref|>text<|/ref|><|det|>[[88, 614, 860, 652]]<|/det|>
Parallelization Can positions of the sequence be processed in parallel?  

<|ref|>text<|/ref|><|det|>[[100, 662, 923, 840]]<|/det|>
RNNs can memorize but operations can not be parallelized. CNNs can be parallelized but are not designed to store information. Transformers can be parallelized in parts (the encoder and self- attention, the decoder only during training) and are able to memorize.