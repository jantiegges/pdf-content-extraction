```markdown
# Vision Transformers [2]

## Convolution-free
Instead of using convolutional layers represent an image as a sequence of image patches (tokens).

![image-0: Diagram of Vision Transformer architecture showing Patch + Position Embedding, Transformer Encoder, and MLP Head.]

Vision Transformers achieve comparable or higher classification performance than best-performing CNNs, some insights into the differences include [8, 5]:

- ViT can aggregate global information early due to self-attention (instead of only building them in later layers as CNNs)
- Using shape information much more than texture information (unlike CNNs that heavily rely on texture information).
- Skip connections propagate representations from lower to higher layers and have been found to play an important role in ViT.
```

image-0: Diagram of Vision Transformer architecture showing Patch + Position Embedding, Transformer Encoder, and MLP Head.