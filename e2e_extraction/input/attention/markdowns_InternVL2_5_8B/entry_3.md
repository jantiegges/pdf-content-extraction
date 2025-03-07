# Entry 3

```markdown
# From RNNs to Attention-models

## RNNs seq2seq
- **Encoder**
  - GRU
  - GRU
  - GRU
  - GRU
  - GRU
- **Historical data**
  - X1
  - X2
  - Xn-1
  - Xn

- **Decoder**
  - GRU
  - GRU
  - GRU
  - GRU
  - GRU
- **Predictions**
  - Y1
  - Y2
  - Yn-1
  - Yn

## Sequential processing
- All information for the decoder has to be represented into the encoder state or context vector. The hidden state changes as each new input is processed.
- This is a problem for generating really long sequences!

![image:Diagram of RNNs seq2seq model](diagram.png)
```