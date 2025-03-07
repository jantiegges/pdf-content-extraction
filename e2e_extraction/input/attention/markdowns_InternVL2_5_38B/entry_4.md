# Entry 4

```markdown
# Attention in Sequence Translation [1]

## Attention
Instead of allowing the decoder to directly look at input features from the encoder and let the model decide what to focus on for the current decoding step using an attention mechanism that filters the input features:

\[ \text{context}_i = \text{attention}_i \times \text{features} \]

This does not enforce a temporal structure of the sequence but it naturally emerges during training! Note flexibility in grouping and reordering tokens across languages:

- 'a été' → 'was'
- 'zone économique européenne' → 'European Economic Area'

## Attention Interpretability
"As side benefit, self-attention could yield more interpretable models." [10]

→ growing evidence that "attention is not explanation" [11]

[image:Attention Mechanism Heatmap]
```

The image shows a heatmap representing the attention mechanism, illustrating how different words in the input sequence are focused on during the translation process.