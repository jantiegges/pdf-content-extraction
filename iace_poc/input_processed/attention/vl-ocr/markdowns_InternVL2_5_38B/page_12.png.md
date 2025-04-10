```markdown
# Attention in Sequence Translation

**Attention**

Instead of allowing the decoder to directly look at input features from the encoder and let the model decide what to focus on for the current decoding step using an attention mechanism that filters the input features:

\[ \text{context}_i = \text{attention}_i \times \text{features} \]

This does not enforce a temporal structure of the sequence but it naturally emerges during training! Note flexibility in grouping and reordering tokens across languages:

- ‘a été’ → ‘was’
- ‘zone économique européenne’ → ‘European Economic Area’

**Attention Interpretability**

“As side benefit, self-attention could yield more interpretable models.” [10]

→ growing evidence that “attention is not explanation” [11]

[image-0:Attention heatmap showing translation focus between French and English tokens]
```

image-0:Attention heatmap showing translation focus between French and English tokens