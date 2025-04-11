```markdown
# From RNNs to Attention-models

![image-0](../image_crops/page_11.png/image_0.png)
![image-0:Diagram showing the structure of RNNs with seq2set, including an encoder and decoder with GRU units.](image-placeholder)

- **RNNs seq2set**
  - **Encoder**
    - GRU units process historical data: \( x_1, x_2, x_{n-1}, x_n \)
    - Encoder state is passed to the decoder.
  - **Decoder**
    - GRU units generate predictions: \( y_1, y_2, y_{n-1}, y_n \)

**Sequential processing**
All information for the decoder has to be represented into the *encoder state* or *context vector*. The hidden state changes as each new input is processed.

→ This is a problem for generating really long sequences!
```