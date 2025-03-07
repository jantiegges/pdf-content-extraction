# Entry 2

```markdown
# Sequence Modeling

## Goal
Predicting or generating a sequence of data points. This sequence can be composed of any type of data, e.g. text, speech, images, or time series data.

## Notation
- N: Number of elements in the sequence
- x_t: Input sequence at time step t
- y_t: Target sequence at time step t
- p(y_t | y_{t-1}, x_t): Probability of the target sequence at time step t given the previous elements in the target sequence and the current input sequence

## Optimization
Typically, log-likelihood is used as a loss function during model optimization.

## Loss Function
- \(- \sum_{t=1}^{N} \log p(y_t | y_{t-1}, x_t)\)

[![Logo](https://i.imgur.com/1234567.png)] [image:Logo description]
```