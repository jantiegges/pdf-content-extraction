Task Typical scenario for Transformers are sequence-to-sequence tasks, e.g. machine translation, which use an encoder-decode structure to encode the input sentence and also the translated sentence during training time.

## Encoder

## Decoder

(i) embedding and positional encoding of input token

(i)

embedding and positional encoding of output token (partially masked)

(ii)

subsequently pass

through all N = 6

Transformer blocks

Multi-Head

Forward

Nx

Add &amp; Norm

Masked

Multi-Head

Attention

encoder

translation

Encoding

Input

Embedding

Outputs

(v)

Transformer encoder blocks additionally received inputs from the encoder that inform the translation

final linear layer and softmax over all tokens

select most likely next translated token and feed back to the decoder

17/28

<!-- image -->