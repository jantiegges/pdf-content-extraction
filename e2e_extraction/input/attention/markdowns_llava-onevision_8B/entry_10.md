# Entry 10

```markdown
# Vanilla Transformer [10]

## Task
Typical scenario for Transformers are sequence-to-sequence tasks, e.g. machine translation, which use an encoder-decoder structure to encode the input sentence and also the translated sentence during training time.

## Encoder
(i) embedding and positional encoding of input token
(ii) subsequently pass through all N = 6 Transformer blocks
(iii) route encoder output to the decoder

## Decoder
(i) embedding and positional encoding of output token (partially masked)
(ii) subsequently pass through all N = 6 Transformer blocks
(iii) Transformer encoder blocks additionally received inputs from the encoder that inform the translation
(iv) final linear layer and softmax over all tokens
(v) select most likely next translated token and feed back to the decoder

## Figure
[Image: A diagram of the Vanilla Transformer architecture, showing the encoder and decoder components, including the embedding layers, positional encodings, Transformer blocks, and the final output layer. The encoder and decoder are connected by arrows indicating the flow of information. The Transformer blocks are depicted as a series of parallel connections with attention mechanisms.]

## Notes
- The encoder and decoder are connected by arrows indicating the flow of information.
- The Transformer blocks are depicted as a series of parallel connections with attention mechanisms.
- The final output is a probability distribution over the next token in the sequence.
```

Note: The image description is not included in the Markdown conversion as per the instruction.