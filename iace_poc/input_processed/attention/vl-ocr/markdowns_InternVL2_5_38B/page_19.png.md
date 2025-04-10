```markdown
# Transformers in Practice

## Tokenization
As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

[image-0:Diagram showing the tokenization process with steps: 1) Break words into tokens, 2) Add [CLS] and [SEP] tokens, 3) Substitute tokens with their IDs. The input sentence is "a visually stunning rumination on love".]

Note: A [CLS] token is added at the beginning of each sentence and a [SEP] token is added at the end respectively. The output representation of the [CLS] token is typically used as the input to the readout/classification layer.
```

image-0