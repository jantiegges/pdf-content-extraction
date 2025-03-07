# Entry 19

```markdown
# Discussion on Transformers

## In general:
Trade-off between the number of sequential operations and decoding complexity: In Transformers, number of sequential computations are independent of sequence length during encoding, but decoding complexity grows with the sequence length!

## Computational limitations
Performance modern language models are typically trained for several weeks by big corporations or institutions. (→ carbon footprint [6])
- Reproducibility and transparency are often not granted, while application have seen vastly growing distribution.
- This may have effects on innovation and progress in the field, which has previously been driven by open source and open data.

## Parallelization
Can positions of the sequence be processed in parallel?
- RNNs can memorize but operations can not be parallelized.
- CNNs can be parallelized but are not designed to store information.
- Transformers can be parallelized in parts (the encoder and self-attention, the decoder only during training) and are able to memorize.
```

![image:Slide 25/28 of a presentation on Transformers](image:Slide 25/28 of a presentation on Transformers)
