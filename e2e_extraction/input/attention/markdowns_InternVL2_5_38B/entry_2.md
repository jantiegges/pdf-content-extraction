# Entry 2

```markdown
# Sequence Modeling

**Goal:** Predicting or generating a sequence of data points. This sequence can be composed of any type of data, e.g. text, speech, images, or time series data.

\[ \prod_{t=1}^{N} p(y_t | y_{1:t-1}, X_{1:T}) \]

with input sequence \( X_{1:T} \), previous elements in the target sequence \( y_{1:t-1} \) and current target \( y_t \) and time step \( t \).

**Optimization:** Typically, log-likelihood is used as a loss function during model optimization:

\[ -\sum_{t=1}^{N} \log p(y_t | y_{1:t-1}, X_{1:T}) \]

[image:Berlin University Logo]
```

The slide is from a presentation, as indicated by the slide number 9/28 in the bottom right corner.