```markdown
# Transformers in Practice

## Tokenization
As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

![image-0](../image_crops/page_19.png/image_0.png)
[image-0: Tokenization process using DistilBertTokenizer, showing the input sentence "a visually stunning rumination on love" being broken into tokens, with [CLS] and [SEP] tokens added, and tokens substituted with their ids.]

Note: A [CLS] token is added at the beginning of each sentence and a [SEP] token is added at the end respectively. The output representation of the [CLS] token is typically used as the input to the readout/classification layer.
```