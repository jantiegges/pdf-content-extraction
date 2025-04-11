```markdown
## Vanilla Transformer [10]

### Task
Typical scenario for Transformers are sequence-to-sequence tasks, e.g., machine translation, which use an encoder-decoder structure to encode the input sentence and also the translated sentence during training time.

### Encoder
1. **embedding and positional encoding of input token**
2. **subsequently pass through all \( N = 6 \) Transformer blocks**
3. **route encoder output to the encoder**

### Decoder
1. **embedding and positional encoding of output token (partially masked)**
2. **subsequently pass through all \( N = 6 \) Transformer blocks**
3. **Transformer encoder blocks additionally received inputs from the encoder that inform the translation**
4. **final linear layer and softmax over all tokens**
5. **select most likely next translated token and feed back to the decoder**

![image-0](../image_crops/page_18/image_0.png)
[Image-0: Diagram of the Vanilla Transformer architecture, showing the encoder and decoder blocks with their respective components such as multi-head attention, feed-forward layers, and positional encoding.]
```