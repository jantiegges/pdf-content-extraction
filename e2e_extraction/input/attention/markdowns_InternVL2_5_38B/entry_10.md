# Entry 10

```markdown
# Vanilla Transformer [10]

**Task**
Typical scenario for Transformers are sequence-to-sequence tasks, e.g. machine translation, which use an encoder-decoder structure to encode the input sentence and also the translated sentence during training time.

## Encoder
1. **embedding and positional encoding of input token**
2. **subsequently pass through all \( N = 6 \) Transformer blocks**
3. **route encoder output to the encoder**

## Decoder
1. **embedding and positional encoding of output token (partially masked)**
2. **subsequently pass through all \( N = 6 \) Transformer blocks**
3. **Transformer encoder blocks additionally received inputs from the encoder that inform the translation**
4. **final linear layer and softmax over all tokens**
5. **select most likely next translated token and feed back to the decoder**

[image: Diagram illustrating the structure of the Transformer model with encoder and decoder components.]
```

Note: The image description is based on the provided image content.