# From RNNs to Attention-models

[image-0: Diagram illustrating the seq2seq model with RNNs, showing the encoder and decoder structure using GRUs.]

## Sequential processing
All information for the decoder has to be represented into the **encoder state** or **context vector**. The hidden state changes as each new input is processed.

→ This is a problem for generating really long sequences!