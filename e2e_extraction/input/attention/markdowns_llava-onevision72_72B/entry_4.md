# Entry 4

# Attention in Sequence Translation [1]

Attention
- Instead of allowing the decoder to directly look at input features from the encoder and let the model decide what to focus on for the current decoding step using an attention mechanism that filters the input features:
  \[
  \text{context} = \text{attention} \times \text{features}
  \]

This does not enforce a temporal structure of the sequence but it naturally emerges during training! Note flexibility in grouping and reordering tokens across languages:
- "a été" → "was"
- "zone économique européenne" → "European Economic Area"

Attention Interpretability
"As side ben- efit, self-attention could yield more interpretable models." [10]
→ growing evidence that "attention is not explanation" [11]

[Image: A heatmap showing attention weights in a sequence translation model]

---

**References:**
[1] Bahdanau et al., 2014
[10] Vaswani et al., 2017
[11] Linzen et al., 2019