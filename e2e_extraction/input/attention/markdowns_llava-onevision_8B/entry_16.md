# Entry 16

```markdown
# Discussion on Transformers

## Inductive Biases

In comparison, Transformers have less strong inductive biases as compared to CNNs or RNNs. Thus, their solution space is less constrained but as a result large amounts of training data are typically required. The design of Transformers still implements assumptions about the structure of the problem via:

- **Structure of Self-Attention**: Assign specific roles to different representations (e.g., k controls what information is selected from v, while v is responsible for the value of this information).
- **Bi-directional training**: Allows to attend to future and past tokens.
- **Positional Encoding**: Allows Transformers to encode absolute and relative information about token position.

These underline again that instead of making strong assumptions, the typical approach in Transformers is to give the model the flexibility to learn from the data.

## References

- [image:Figure 1: Illustration of Transformer architecture] (Figure 1: Illustration of Transformer architecture)
- [image:Figure 2: Example of positional encoding] (Figure 2: Example of positional encoding)
```

Note: The images and figures are not provided in the markdown format, so they are represented with placeholders.