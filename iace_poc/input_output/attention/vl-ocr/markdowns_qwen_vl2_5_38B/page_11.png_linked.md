```markdown
# From RNNs to Attention-models

## RNNs seq2seq

![image-0](../image_crops/page_11.png/image_0.png)
![image-0: Diagram illustrating the seq2seq model with an encoder and decoder using GRUs. The encoder processes historical data (X1, X2, ..., Xn) and passes the encoder state to the decoder, which generates predictions (Y1, Y2, ..., Yn).](image-0)

### Sequential processing
All information for the decoder has to be represented into the **encoder state** or **context vector**. The hidden state changes as each new input is processed.

→ This is a problem for generating really long sequences!
```