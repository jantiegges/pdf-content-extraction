```markdown
# Sequence Modeling

## Goal
Predicting or generating a sequence of data points. This sequence can be composed of any type of data, e.g., text, speech, images, or time series data.

The probability of the sequence is given by:

\[
\prod_{t=1}^{N} p(y_t \mid y_{1:t-1}, x_{1:T})
\]

where:
- $x_{1:T}$ is the input sequence,
- $y_{1:t-1}$ are the previous elements in the target sequence,
- $y_t$ is the current target at time step $t$.

## Optimization
Typically, log-likelihood is used as a loss function during model optimization:

\[
-\sum_{t=1}^{N} \log p(y_t \mid y_{1:t-1}, x_{1:T})
\]
```