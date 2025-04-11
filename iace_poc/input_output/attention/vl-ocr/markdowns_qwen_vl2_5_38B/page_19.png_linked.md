```markdown
## Transformers in Practice

### Tokenization

As a first step, input sequences are tokenized into a set of basic elements that are part of the vocabulary and for which an embedding is computed.

#### Tokenization Process

1. **Break words into tokens**:
   - Input: `"a visually stunning rumination on love"`
   - Tokens: `[CLS] a visually stunning rumination on love [SEP]`

2. **Add [CLS] and [SEP] tokens**:
   - Tokens: `[CLS] a visually stunning rumination on love [SEP]`

3. **Substitute tokens with their IDs**:
   - Token IDs: `[101, 1037, 17453, 14726, 19379, 12758, 2006, 2293, 102]`

#### Input into the Model

- Token IDs: `[101, 1037, 17453, 14726, 19379, 12758, 2006, 2293, 102]`

#### Note

- A `[CLS]` token is added at the beginning of each sentence.
- A `[SEP]` token is added at the end of the sentence.
- The output representation of the `[CLS]` token is typically used as the input to the readout/classification layer.
```