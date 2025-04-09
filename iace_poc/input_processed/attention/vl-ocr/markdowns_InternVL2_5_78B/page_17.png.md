```markdown
# Building Transformers

## Transformer block
Transformers consist of several processing blocks, i.e.

1. self-attention block (multi-head self-attention, residual connections and layer normalization)
2. a subsequent projection block (Linear MLP layer(s) and again layer normalization).

[image-0: Diagram of a transformer block showing the flow from tokenization and embedding, through multi-head attention, add & layer norm, linear layer, and another add & layer norm.]
```