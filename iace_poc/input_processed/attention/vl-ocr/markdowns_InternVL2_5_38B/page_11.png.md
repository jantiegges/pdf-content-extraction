```markdown
# From RNNs to Attention-models

![image-1:Diagram showing the structure of RNNs seq2seq with GRUs, an encoder, and a decoder. The encoder processes historical data through GRUs and passes the encoder state to the decoder, which generates predictions.]

- **RNNs seq2seq**
  - **Encoder**: Processes historical data through GRUs.
  - **Decoder**: Uses the encoder state to generate predictions \( Y_1, Y_2, \ldots, Y_n \).

**Sequential processing**
All information for the decoder has to be represented into the *encoder state* or *context vector*. The hidden state changes as each new input is processed.

→ This is a problem for generating really long sequences!
```

image-1:Diagram showing the structure of RNNs seq2seq with GRUs, an encoder, and a decoder. The encoder processes historical data through GRUs and passes the encoder state to the decoder, which generates predictions.