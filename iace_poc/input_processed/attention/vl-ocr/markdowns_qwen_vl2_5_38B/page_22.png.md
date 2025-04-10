```markdown
## Vision Transformers [2]

### Convolution-free
Instead of using convolutional layers, represent an image as a sequence of image patches (tokens).

![image-1: Diagram of Vision Transformer architecture, showing the process from patch embedding to classification.](image-1: Diagram of Vision Transformer architecture, showing the process from patch embedding to classification.)

### Insights into Differences
Vision Transformers achieve comparable or higher classification performance than best-performing CNNs. Some insights into the differences include [8, 5]:

- **ViT can aggregate global information early due to self-attention** (instead of only building them in later layers as CNNs).
- **Using shape information much more than texture information** (unlike CNNs that heavily rely on texture information).
- **Skip connections propagate representations from lower to higher layers** and have been found to play an important role in ViT.
```