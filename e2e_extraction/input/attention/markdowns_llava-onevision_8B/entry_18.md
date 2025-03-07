# Entry 18

```markdown
# Discussion on Transformers

## Complexity

| Layer | Complexity per Layer | Sequential Operations | Max. Path Length | Path |
|-------|----------------------|------------------------|-----------------|------|
| Self-Attention | O(N^2)D | O(N) | O(N) | O(N) |
| Recurrent | O(N^2)D | O(N) | O(N) | O(N) |
| Convolutional | O(N^2K) | O(N) | O(N) | O(N) |

N: sequence length, D: hidden dimension, K: kernel size

Max. Path Length: shortest path between first encoder input and last decoder output

## Notes

(a) Self-Attention layers are more computationally efficient than recurrent and convolutional layers when the sequence length is smaller than the size of the hidden dimension (when is this realistic?).

(b) Self-attention and convolutional are feed-forward using a fixed number of serial computations. In RNNs the number of recurrent layers grow with sequence length.

(c) Self-attention reduces maximal path length between long range dependencies of input and output (attending all elements at the same time).

[Image: A colorful abstract image with circles and lines, representing some form of data visualization or a graphical representation of the discussed concepts.]
```

The image is a colorful abstract graphic with circles and lines, possibly representing data visualization or a graphical representation of the discussed concepts in the slide.