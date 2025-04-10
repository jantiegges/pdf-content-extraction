# Transformers in Practice

## Tokenization

As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

![image-0:Tokenization process showing the steps of breaking words into tokens, adding [CLS] and [SEP] tokens, substituting tokens with their ids, and inputting into the model](image-0)

Note: A [CLS] token is added at the beginning of each sentence and a [SEP] token is added at the end respectively. The output representation of the [CLS] token is typically used as the input to the readout/classification layer.