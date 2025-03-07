# Entry 3

```markdown
# From RNNs to Attention-models

![image: Diagram illustrating the transition from RNNs to Attention-models]

## RNNs
- **seq2sec**
  - **Encoder**
    - GRU
    - GRU
    - GRU
    - GRU
  - **Decoder**
    - GRU
    - GRU
    - GRU
    - GRU

### Historical data
- \( x_1 \)
- \( x_2 \)
- \( x_{n-1} \)
- \( x_n \)

### Predictions
- \( y_1 \)
- \( y_2 \)
- \( y_{n-1} \)
- \( y_n \)

## Sequential processing
All information for the decoder has to be represented into the **encoder state** or **context vector**. The hidden state changes as each new input is processed.

\[
\Rightarrow \text{This is a problem for generating really long sequences!}
\]

---

[Image: Diagram illustrating the transition from RNNs to Attention-models]
```