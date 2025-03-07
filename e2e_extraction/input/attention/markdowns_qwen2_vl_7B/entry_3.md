# Entry 3

The slide is titled "From RNNs to Attention-models" and discusses the transition from Recurrent Neural Networks (RNNs) to attention models, specifically focusing on the seq2seq architecture. Here is the content in Markdown format:

```markdown
# From RNNs to Attention-models

## RNNs
seq2seq

\begin{figure}[h]
    \centering
    \includegraphics[width=0.8\textwidth]{rnn_seq2seq_diagram.png}
    \caption{Diagram of a seq2seq RNN architecture.}
\end{figure}

Sequential processing: All information for the decoder has to be represented into the encoder state or context vector. The hidden state changes as each new input is processed.

\(\rightarrow\) This is a problem for generating really long sequences!
```

In this slide, the seq2seq architecture is depicted with an encoder and a decoder. The encoder processes the input sequence \( x_1, x_2, \ldots, x_n \) and produces an encoder state or context vector. The decoder then uses this context vector to generate the output sequence \( y_1, y_2, \ldots, y_n \). The slide notes that this sequential processing can be problematic for generating very long sequences.