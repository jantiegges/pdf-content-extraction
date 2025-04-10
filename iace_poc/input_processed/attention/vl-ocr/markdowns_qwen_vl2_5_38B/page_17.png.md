## Transformer block

Transformers consist of several processing blocks, i.e.

1. **self-attention block** (multi-head self-attention, residual connections and layer normalization)
2. **a subsequent projection block** (Linear MLP layer(s) and again layer normalization).

![image-0: Diagram of a Transformer block showing the sequence of operations including tokenization, embedding, positional encoding, multi-head attention, linear layers, and layer normalization.](image-0.png)