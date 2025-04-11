```markdown
# Transformers in Practice

## Tokenization
As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

![image-0](../image_crops/page_19.png/image_0.png)
![image-0:Tokenization process showing the steps from input text to token IDs]

1. Break words into tokens
2. Add [CLS] and [SEP] tokens
3. Substitute tokens with their ids

**Input into the model:**
- [CLS] 101
- a 1037
- visually 17453
- stunning 14726
- rum 19379
- #ination 12758
- on 2006
- love 2293
- [SEP] 102

Note: A [CLS] token is added at the beginning of each sentence and a [SEP] token is added at the end respectively. The output representation of the [CLS] token is typically used as the input to the readout/classification layer.
```

![image-0](../image_crops/page_19.png/image_0.png)
[image-0:Tokenization process showing the steps from input text to token IDs]