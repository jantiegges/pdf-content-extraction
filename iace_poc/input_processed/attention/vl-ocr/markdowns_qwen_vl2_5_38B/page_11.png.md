```markdown
# From RNNs to Attention-models

## [image-0:RNNs seq2seq architecture]

- **Encoder**: Processes historical data sequentially using GRUs.
  - Inputs: $X_1, X_2, \ldots, X_n$
  - Outputs: Encoder state
- **Decoder**: Generates predictions sequentially using GRUs.
  - Inputs: Encoder state and previous predictions
  - Outputs: $Y_1, Y_2, \ldots, Y_n$

### Sequential processing
- All information for the decoder has to be represented into the **encoder state** or **context vector**.
- The hidden state changes as each new input is processed.
- → This is a problem for generating really long sequences!
```