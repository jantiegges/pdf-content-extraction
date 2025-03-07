# Entry 11

```markdown
# Transformers in Practice

## Tokenization
As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

### Input into the model
[181, 1037, 17453, 14726, 19379, 12758, 2086, 2293, 102]

### Tokenization
[CLS] [SEP] a visually stunning rumination on love

### Note
A [CLS] token is added at the beginning of each sentence and a [SEP] token is added at the end respectively. The output representation of the [CLS] token is typically used as the input to the readout/classification layer.

[18/28]
```