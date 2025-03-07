# Entry 10

# Vanilla Transformer [10]

## Task
Typical scenario for Transformers are sequence-to-sequence tasks, e.g. machine translation, which use an encoder-decoder structure to encode the input sentence and also the translated sentence during training time.

## Encoder
(i) embedding and positional encoding of input token
(ii) subsequently pass through all N = 6 Transformer blocks
(iii) route encoder output to the encoder

## Decoder
(i) embedding and positional encoding of output token (partially masked)
(ii) subsequently pass through all N = 6 Transformer blocks
(iii) Transformer encoder blocks additionally receive inputs from the encoder that inform the translation
(iv) final linear layer and softmax over all tokens
(v) select most likely next translated token and feed back to the decoder

[Image: A diagram showing the architecture of the Vanilla Transformer model, including the encoder and decoder components with multiple layers and attention mechanisms.]