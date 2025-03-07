# Entry 10

# Vanilla Transformer [10]

## Task

Typical scenario for Transformers are sequence-to-sequence tasks, e.g. machine translation, which use an encoder-decoder structure to encode the input sentence and also the translated sentence during training time.

## Encoder

- (i) embedding and positional encoding of input token
- (ii) subsequently pass through all $N=6$ Transformer blocks
- (iii) route encoder output to the encoder

## Decoder

- (i) embedding and positional encoding of output token (partially masked)
- (ii) subsequently pass through all $N=6$ Transformer blocks
- (iii) Transformer encoder blocks additionally received inputs from the encoder that inform the translation
- (iv) final linear layer and softmax over all tokens
- (v) select most likely next translated token and feed back to the decoder

[image: Diagram of the encoder and decoder structure of a Vanilla Transformer model, showing the flow of data through the layers and the interactions between the encoder and decoder.]

17/28
