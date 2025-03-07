# Entry 10

```markdown
# Vanilla Transformer [10]

## Task
Typical scenario for Transformers are sequence-to-sequence tasks, e.g. machine translation, which use an encoder-decoder structure to encode the input sentence and also the translated sentence during training time.

## Encoder
1. **embedding and positional encoding of input token**
2. **subsequently pass through all N = 6 Transformer blocks**
3. **route encoder output to the encoder**

## Decoder
1. **embedding encoding of output token (partially masked)**
2. **subsequently pass through all N = 6 Transformer blocks**
3. **Transformer encoder tasks additionally received inputs from the translation**
4. **final linear layer and softmax over all tokens**
5. **select most likely next translated token and feed back to the decoder**

[image:Diagram of the encoder and decoder structure with blocks labeled Add & Norm, Feed Forward, Multi-Head Attention, and Positional Encoding]
```