# Entry 18

# Discussion on Transformers

## Complexity

| Layer | Complexity per Layer | (b) Sequential Op. | (c) Max. Path Length |
|-------|----------------------|--------------------|----------------------|
| Self-Attention | O(N^2D) | O(1) | O(1) |
| Recurrent | O(N^2D^2) | O(N) | O(log_k N) |

Where:
- N: Sequence length
- D: Hidden dimension
- K: Kernel size

Max. Path Length: shortest path between first encoder input and last decoder output

(a) Self-Attention layers are more computationally efficient than recurrent and convolutional layers when the sequence length is smaller than the size of the hidden dimension (when is this realistic?).

(b) Self-attention and convolutional are feed-forward using a fixed number of serial computations. In RNNs the number of recurrent layers grows with sequence length.

(c) Self-attention reduces maximal path length between long range dependencies of input and output (attending all elements at the same time).

[Image: A diagram illustrating the difference in computational complexity between self-attention and recurrent layers in transformers.]

24/28