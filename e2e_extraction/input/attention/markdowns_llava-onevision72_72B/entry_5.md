# Entry 5

# Self-Attention

Assume inputs \( x = \{x_1, \ldots, x_n\} \) with \( x \in \mathbb{R}^{N \times D} \) and outputs \( y = \{y_1, \ldots, y_n\} \) with \( y \in \mathbb{R}^{N \times D} \) that are computed as a linear combination of all inputs:
\[ y_i = \sum_{j=1}^N W_{ij} x_j \]
with row-normalization \(\sum_{j=1}^N W_{ij} = 1\)

Attention weights \( W_{ij} \) are computed directly from the inputs (\(\rightarrow\) self-attention), e.g., using a dot-product:
\[ W_{ij} = \frac{x_i^T x_j}{\sqrt{D}} \]
with softmax normalization
\[ W_{ij} = \frac{\exp W_{ij}}{\sum_{j=1}^N \exp W_{ij}} \]

So far we have not introduced any learnable parameters. Further, note that every \( x_i \) fulfills three different roles in this, every \( x_i \) is:
- compared to all other data features to compute its own weights to later compute output \( y_i \), e.g., in the above dot-product \( W_{ij} = x_i^T x_j \)
- compared to all other data features to compute their output, e.g., \( W_{ij} = x_i^T x_j \)
- used as a feature to compute the actual output \( y_i \), e.g., via the contribution of \( W_{ij} x_i \) for \( y_i \).

\[
\begin{array}{c|c|c}
\rightarrow \text{query} & \rightarrow \text{key} & \rightarrow \text{value}
\end{array}
\]

[Image: A diagram illustrating the self-attention mechanism in neural networks, showing how each input \( x_i \) interacts with every other input to compute attention weights and outputs.]

12/28