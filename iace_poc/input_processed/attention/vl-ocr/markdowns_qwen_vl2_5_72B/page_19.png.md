# Transformers in Practice

## Tokenization

As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

[image-1: Tokenization process showing the conversion of a sentence into tokens, including the addition of [CLS] and [SEP] tokens, and the substitution of tokens with their respective IDs.]

Note: A [CLS] token is added at the beginning of each sentence and a [SEP] token is added at the end respectively. The output representation of the [CLS] token is typically used as the input to the readout/classification layer.