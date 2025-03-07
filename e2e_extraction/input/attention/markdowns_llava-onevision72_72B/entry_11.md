# Entry 11

# Transformers in Practice

## Tokenization
As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

### Tokenization Process
1. **Break words into tokens**
2. **Add [CLS] and [SEP] tokens**
3. **Substitute tokens with their id**
4. **Input into the model**

[Image: A diagram showing the tokenization process with an example sentence "a visually stunning rumination on love". The sentence is broken down into tokens, special tokens [CLS] and [SEP] are added, and each token is replaced with its corresponding ID.]

**Note:** A [CLS] token is added at the beginning of each sentence and a [SEP] token is added at the end respectively. The output representation of the [CLS] token is typically used as the input to the readout/classification layer.

---

**Page 18/28**