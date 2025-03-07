# Entry 18

```markdown
# Discussion on Transformers

## Complexity

| Layer              | (a) Complexity per Layer | (b) Sequential Operations | (c) Max. Path Length | Path |
|--------------------|---------------------------|---------------------------|---------------------|------|
| Self-Attention      | \(O(N^2 \cdot D)\)         | \(O(1)\)                  | \(O(1)\)             |      |
| Recurrent          | \(O(N \cdot D^2)\)         | \(O(N)\)                  | \(O(N)\)             |      |
| Convolutional       | \(O(K \cdot N \cdot D^2)\)  | \(O(1)\)                  | \(O(\log_K N)\)       |      |

- \(N\): sequence length, \(D\): hidden dimension, \(K\): kernel size
- Max. Path Length: shortest path between first encoder input and last decoder output

### Notes

(a) Self-Attention layers are more computationally efficient than recurrent and convolutional layers when the sequence length is smaller than the size of the hidden dimension (when is this realistic?).

(b) Self-attention and convolutional are feed-forward using a fixed number of serial computations, in RNNs the number of recurrent layers grow with sequence length.

(c) Self-attention reduces maximal path length between long range dependencies of input and output (attending all elements at the same time).
```

[image: Slide 24/28 discussing the complexity of different layers in Transformers, including Self-Attention, Recurrent, and Convolutional layers, and their computational efficiency.]