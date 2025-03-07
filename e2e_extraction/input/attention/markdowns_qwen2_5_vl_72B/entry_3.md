# Entry 3

# From RNNs to Attention-models

## RNNs seq2seq

![image: RNNs seq2seq architecture]

\[
\text{Encoder}
\]

\[
\begin{aligned}
& \text{GRU} \quad \text{GRU} \quad \text{GRU} \quad \text{GRU} \\
& x_{1} \quad x_{2} \quad x_{n-1} \quad x_{n} \\
& \text{Historical data}
\end{aligned}
\]

\[
\text{Encoder state}
\]

\[
\begin{aligned}
& \text{GRU} \quad \text{GRU} \quad \text{GRU} \quad \text{GRU} \\
& Y_{1} \quad Y_{2} \quad Y_{n-1} \quad Y_{n} \\
& \text{Predictions}
\end{aligned}
\]

\[
\text{Decoder}
\]

## Sequential processing

All information for the decoder has to be represented into the encoder state or context vector. The hidden state changes as each new input is processed.

\(\rightarrow\) This is a problem for generating really long sequences!

